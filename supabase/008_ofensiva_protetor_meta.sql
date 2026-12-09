-- 008: protetor de ofensiva (🧊) e meta do dia (chama cheia)
-- Cada dia guardado tem um tipo: 'acesso' (só abriu o site), 'estudo' (concluiu aula ou teste) ou 'protegido' (um protetor cobriu a falta).
-- Protetor: ganha 1 a cada 7 dias seguidos (guarda no máximo 2). Se faltar, ao voltar o protetor cobre os dias perdidos.
-- Dia protegido mantém a sequência mas não soma.

alter table privado.ofensiva_dias add column if not exists tipo text not null default 'acesso';
do $$ begin
  alter table privado.ofensiva_dias add constraint ofensiva_dias_tipo check (tipo in ('acesso', 'estudo', 'protegido'));
exception when duplicate_object then null; end $$;
alter table privado.alunos add column if not exists protetores int not null default 0;

-- sequência que termina em p_fim: dias protegidos ligam a sequência mas não contam
create or replace function privado.ofensiva_ate(p_aluno bigint, p_fim date) returns int
language sql stable set search_path = '' as $$
  with d as (select dia, tipo, dia - (row_number() over (order by dia))::int as grupo from privado.ofensiva_dias where aluno_id = p_aluno and dia <= p_fim),
       g as (select grupo, max(dia) as fim, count(*) filter (where tipo <> 'protegido') as n from d group by grupo)
  select coalesce((select n::int from g where fim = p_fim), 0)
$$;

drop function if exists public.rota_ofensiva(text);
create or replace function public.rota_ofensiva(p_token text, p_estudo boolean default false)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare v_id bigint := privado.aluno_do_token(p_token); v_hoje date := privado.hoje_br(); v_novo boolean := false;
  v_antes int; v_atual int; v_melhor int; v_usados int := 0; v_ganhou boolean := false; v_prot int; v_falta int;
  a privado.alunos%rowtype;
begin
  if v_id is null then raise exception 'sessao_invalida'; end if;
  select * into a from privado.alunos where id = v_id for update;
  if not exists (select 1 from privado.ofensiva_dias where aluno_id = v_id) and a.dados is not null then
    insert into privado.ofensiva_dias (aluno_id, dia)
    select v_id, x::date from jsonb_array_elements_text(coalesce(a.dados->'aluno'->'dias', '[]'::jsonb)) x
    where x ~ '^\d{4}-\d{2}-\d{2}$' and x::date between v_hoje - 400 and v_hoje
    on conflict do nothing;
  end if;
  v_antes := privado.ofensiva_valendo(a.ofensiva_atual, a.ofensiva_ultimo);
  v_prot := a.protetores;
  -- faltou? usa protetores para cobrir os dias perdidos (só se tiver protetores para todos)
  if not exists (select 1 from privado.ofensiva_dias where aluno_id = v_id and dia = v_hoje)
     and a.ofensiva_ultimo is not null and a.ofensiva_atual > 0 then
    v_falta := v_hoje - a.ofensiva_ultimo - 1;
    if v_falta > 0 and v_falta <= v_prot then
      insert into privado.ofensiva_dias (aluno_id, dia, tipo)
      select v_id, g::date, 'protegido' from generate_series(a.ofensiva_ultimo + 1, v_hoje - 1, interval '1 day') g
      on conflict do nothing;
      v_usados := v_falta; v_prot := v_prot - v_falta;
      v_antes := a.ofensiva_atual;
    end if;
  end if;
  insert into privado.ofensiva_dias as o (aluno_id, dia, tipo) values (v_id, v_hoje, case when p_estudo then 'estudo' else 'acesso' end)
  on conflict (aluno_id, dia) do update set tipo = case when excluded.tipo = 'estudo' then 'estudo' else o.tipo end
  returning (xmax = 0) into v_novo;
  v_atual := privado.ofensiva_ate(v_id, v_hoje);
  v_melhor := greatest(a.ofensiva_melhor, v_atual);
  if v_novo and v_atual >= 7 and v_atual % 7 = 0 and v_prot < 2 then v_prot := v_prot + 1; v_ganhou := true; end if;
  update privado.alunos set ofensiva_atual = v_atual, ofensiva_melhor = v_melhor, ofensiva_ultimo = v_hoje, protetores = v_prot,
    dias_melhor = greatest(dias_melhor, v_melhor), ultimo_acesso = now()
  where id = v_id;
  return jsonb_build_object('atual', v_atual, 'melhor', v_melhor, 'novo_dia', v_novo, 'antes', v_antes, 'hoje', v_hoje,
    'protetores', v_prot, 'usados', v_usados, 'ganhou', v_ganhou,
    'dias', (select coalesce(jsonb_agg(dia order by dia), '[]'::jsonb) from privado.ofensiva_dias where aluno_id = v_id and dia > v_hoje - 400 and tipo <> 'protegido'),
    'estudo', (select coalesce(jsonb_agg(dia order by dia), '[]'::jsonb) from privado.ofensiva_dias where aluno_id = v_id and dia > v_hoje - 400 and tipo = 'estudo'),
    'protegidos', (select coalesce(jsonb_agg(dia order by dia), '[]'::jsonb) from privado.ofensiva_dias where aluno_id = v_id and dia > v_hoje - 400 and tipo = 'protegido'));
end $$;

revoke all on function public.rota_ofensiva(text, boolean) from public;
grant execute on function public.rota_ofensiva(text, boolean) to anon, authenticated;
