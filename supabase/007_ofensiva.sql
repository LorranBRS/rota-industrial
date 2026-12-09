-- 007: ofensiva (dias seguidos acessando o site, estilo Duolingo)
-- Cada dia (horário de Brasília) em que o aluno logado abre o site vira uma linha em privado.ofensiva_dias.
-- A sequência atual vale enquanto o último dia for hoje ou ontem.

create table if not exists privado.ofensiva_dias (
  aluno_id bigint not null references privado.alunos(id) on delete cascade,
  dia date not null,
  primary key (aluno_id, dia)
);
alter table privado.ofensiva_dias enable row level security;

alter table privado.alunos add column if not exists ofensiva_atual int not null default 0;
alter table privado.alunos add column if not exists ofensiva_melhor int not null default 0;
alter table privado.alunos add column if not exists ofensiva_ultimo date;

create or replace function privado.hoje_br() returns date
language sql stable set search_path = '' as $$ select (now() at time zone 'America/Sao_Paulo')::date $$;

-- sequência que termina em p_fim (conta para trás enquanto houver dias seguidos)
create or replace function privado.ofensiva_ate(p_aluno bigint, p_fim date) returns int
language sql stable set search_path = '' as $$
  with d as (select dia, dia - (row_number() over (order by dia))::int as grupo from privado.ofensiva_dias where aluno_id = p_aluno and dia <= p_fim),
       g as (select grupo, max(dia) as fim, count(*) as n from d group by grupo)
  select coalesce((select n::int from g where fim = p_fim), 0)
$$;

-- sequência "valendo" agora: só se o último dia for hoje ou ontem
create or replace function privado.ofensiva_valendo(p_atual int, p_ultimo date) returns int
language sql stable set search_path = '' as $$
  select case when p_ultimo >= privado.hoje_br() - 1 then p_atual else 0 end
$$;

-- registra o dia de hoje e devolve a ofensiva do aluno
create or replace function public.rota_ofensiva(p_token text)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare v_id bigint := privado.aluno_do_token(p_token); v_hoje date := privado.hoje_br(); v_novo boolean := false;
  v_antes int; v_atual int; v_melhor int; a privado.alunos%rowtype;
begin
  if v_id is null then raise exception 'sessao_invalida'; end if;
  select * into a from privado.alunos where id = v_id for update;
  -- primeira vez: aproveita os dias que o navegador já tinha guardado (dados sincronizados)
  if not exists (select 1 from privado.ofensiva_dias where aluno_id = v_id) and a.dados is not null then
    insert into privado.ofensiva_dias (aluno_id, dia)
    select v_id, x::date from jsonb_array_elements_text(coalesce(a.dados->'aluno'->'dias', '[]'::jsonb)) x
    where x ~ '^\d{4}-\d{2}-\d{2}$' and x::date between v_hoje - 400 and v_hoje
    on conflict do nothing;
  end if;
  v_antes := privado.ofensiva_valendo(a.ofensiva_atual, a.ofensiva_ultimo);
  insert into privado.ofensiva_dias (aluno_id, dia) values (v_id, v_hoje) on conflict do nothing;
  v_novo := found;
  v_atual := privado.ofensiva_ate(v_id, v_hoje);
  v_melhor := greatest(a.ofensiva_melhor, v_atual);
  update privado.alunos set ofensiva_atual = v_atual, ofensiva_melhor = v_melhor, ofensiva_ultimo = v_hoje,
    dias_melhor = greatest(dias_melhor, v_melhor), ultimo_acesso = now()
  where id = v_id;
  return jsonb_build_object('atual', v_atual, 'melhor', v_melhor, 'novo_dia', v_novo, 'antes', v_antes, 'hoje', v_hoje,
    'dias', (select coalesce(jsonb_agg(dia order by dia), '[]'::jsonb) from privado.ofensiva_dias where aluno_id = v_id and dia > v_hoje - 400));
end $$;

-- ranking: novo tipo 'ofensiva' (dias seguidos valendo agora)
create or replace function public.rota_ranking(p_tipo text default 'xp', p_limite int default 50)
returns table (pos bigint, apelido text, nivel int, valor int, xp int, seq_melhor int, media int, aulas int)
language sql stable security definer set search_path = '' as $$
  with base as (
    select a.apelido, a.nivel, a.xp, a.seq_melhor, a.media, a.aulas, a.testes, a.atualizado,
      case p_tipo
        when 'semana' then case when a.semana = privado.inicio_semana() then a.xp - a.xp_inicio_semana else 0 end
        when 'sequencia' then a.seq_melhor
        when 'ofensiva' then privado.ofensiva_valendo(a.ofensiva_atual, a.ofensiva_ultimo)
        when 'media' then a.media
        else a.xp end as valor
    from privado.alunos a
    where not a.bloqueado and not a.oculto_ranking
      and (p_tipo <> 'media' or (a.testes >= 5 and a.media is not null))
  )
  select rank() over (order by valor desc, xp desc), apelido, nivel, valor, xp, seq_melhor, media, aulas
  from base where valor > 0
  order by valor desc, xp desc, atualizado asc
  limit greatest(1, least(coalesce(p_limite, 50), 100))
$$;

create or replace function public.rota_minha_posicao(p_token text, p_tipo text default 'xp')
returns jsonb language sql stable security definer set search_path = '' as $$
  with base as (
    select id,
      case p_tipo
        when 'semana' then case when semana = privado.inicio_semana() then xp - xp_inicio_semana else 0 end
        when 'sequencia' then seq_melhor
        when 'ofensiva' then privado.ofensiva_valendo(ofensiva_atual, ofensiva_ultimo)
        when 'media' then case when testes >= 5 then media end
        else xp end as valor, xp
    from privado.alunos where not bloqueado and not oculto_ranking
  ), r as (
    select id, valor, rank() over (order by valor desc nulls last, xp desc) as pos from base where coalesce(valor, 0) > 0
  ), eu as (select privado.aluno_do_token(p_token) as id)
  select jsonb_build_object('pos', (select pos from r where id = (select id from eu)),
                            'valor', (select valor from r where id = (select id from eu)),
                            'total', (select count(*) from r),
                            'oculto', (select oculto_ranking from privado.alunos where id = (select id from eu)))
$$;

-- painel: lista de alunos com a ofensiva
create or replace function public.adm_alunos(p_token text, p_busca text default '', p_ordem text default 'recentes', p_limite int default 50, p_offset int default 0)
returns jsonb language plpgsql stable security definer set search_path = '' as $$
declare v_adm bigint := privado.admin_do_token(p_token); b text := '%' || lower(btrim(coalesce(p_busca, ''))) || '%'; r jsonb;
begin
  with f as (
    select a.*, (select count(*) from privado.certificados c where c.aluno_id = a.id and not c.revogado) as certs,
      privado.ofensiva_valendo(a.ofensiva_atual, a.ofensiva_ultimo) as ofensiva
    from privado.alunos a
    where lower(coalesce(a.nome, '') || ' ' || coalesce(a.apelido, '') || ' ' || coalesce(a.telefone, '')) like b
  )
  select jsonb_build_object('total', (select count(*) from f), 'itens', coalesce((
    select jsonb_agg(jsonb_build_object('id', id, 'nome', nome, 'apelido', apelido, 'telefone', telefone, 'xp', xp, 'nivel', nivel,
      'aulas', aulas, 'testes', testes, 'media', media, 'seq_melhor', seq_melhor, 'criado', criado, 'ultimo_acesso', ultimo_acesso,
      'bloqueado', bloqueado, 'oculto_ranking', oculto_ranking, 'admin', admin, 'certificados', certs,
      'ofensiva', ofensiva, 'ofensiva_melhor', ofensiva_melhor))
    from (select * from f order by
      case when p_ordem = 'xp' then xp end desc nulls last,
      case when p_ordem = 'acesso' then ultimo_acesso end desc nulls last,
      case when p_ordem = 'ofensiva' then ofensiva end desc nulls last,
      case when p_ordem = 'nome' then lower(coalesce(nome, apelido)) end asc,
      criado desc
      limit greatest(1, least(coalesce(p_limite, 50), 200)) offset greatest(0, coalesce(p_offset, 0))) x), '[]'::jsonb)) into r;
  return r;
end $$;

-- painel: ficha do aluno ganha a ofensiva e os dias dos últimos 60 dias
create or replace function public.adm_aluno_extra(p_token text, p_id bigint)
returns jsonb language plpgsql stable security definer set search_path = '' as $$
declare v_adm bigint := privado.admin_do_token(p_token);
begin
  return jsonb_build_object(
    'acessos', (select coalesce(jsonb_agg(jsonb_build_object('quando', quando, 'pagina', pagina, 'curso', curso, 'aula', aula, 'movel', movel) order by quando desc), '[]'::jsonb)
      from (select * from privado.acessos where aluno_id = p_id order by quando desc limit 60) x),
    'visitas', (select count(*) from privado.acessos where aluno_id = p_id),
    'dias_ativos', (select count(distinct (quando at time zone 'America/Sao_Paulo')::date) from privado.acessos where aluno_id = p_id),
    'primeiro', (select min(quando) from privado.acessos where aluno_id = p_id),
    'feedbacks', (select coalesce(jsonb_agg(jsonb_build_object('id', id, 'tipo', tipo, 'nota', nota, 'texto', texto, 'status', status, 'criado', criado) order by criado desc), '[]'::jsonb)
      from privado.feedback where aluno_id = p_id),
    'duvidas', (select count(*) from privado.duvidas where aluno_id = p_id),
    'ofensiva', (select privado.ofensiva_valendo(ofensiva_atual, ofensiva_ultimo) from privado.alunos where id = p_id),
    'ofensiva_melhor', (select ofensiva_melhor from privado.alunos where id = p_id),
    'ofensiva_dias', (select coalesce(jsonb_agg(dia order by dia), '[]'::jsonb) from privado.ofensiva_dias where aluno_id = p_id and dia > privado.hoje_br() - 60));
end $$;

do $$
declare f text;
begin
  foreach f in array array['rota_ofensiva(text)', 'rota_ranking(text,integer)', 'rota_minha_posicao(text,text)',
    'adm_alunos(text,text,text,integer,integer)', 'adm_aluno_extra(text,bigint)']
  loop
    execute format('revoke all on function public.%s from public', f);
    execute format('grant execute on function public.%s to anon, authenticated', f);
  end loop;
end $$;
