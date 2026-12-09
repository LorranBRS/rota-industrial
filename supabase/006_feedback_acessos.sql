-- Rota Industrial — feedback dos alunos (só o admin lê) e registro de acessos (páginas visitadas)

-- ---------------------------------------------------------------- tabelas
create table if not exists privado.feedback (
  id bigint generated always as identity primary key,
  aluno_id bigint references privado.alunos(id) on delete set null,
  tipo text not null check (tipo in ('sugestao', 'problema', 'elogio', 'conteudo', 'outro')),
  nota int check (nota between 1 and 5),
  texto text not null,
  curso text,
  aula text,
  pagina text,
  status text not null default 'novo' check (status in ('novo', 'lido', 'arquivado')),
  resposta text,
  respondido_em timestamptz,
  criado timestamptz not null default now()
);
create index if not exists feedback_status on privado.feedback (status, criado desc);
create index if not exists feedback_aluno on privado.feedback (aluno_id, criado desc);
alter table privado.feedback enable row level security;

create table if not exists privado.acessos (
  id bigint generated always as identity primary key,
  aluno_id bigint references privado.alunos(id) on delete cascade,
  visitante text,                 -- id aleatório guardado no navegador (conta visitantes únicos sem dado pessoal)
  pagina text not null,
  curso text,
  aula text,
  movel boolean,
  quando timestamptz not null default now()
);
create index if not exists acessos_quando on privado.acessos (quando desc);
create index if not exists acessos_aluno on privado.acessos (aluno_id, quando desc);
create index if not exists acessos_visitante on privado.acessos (visitante, quando desc);
alter table privado.acessos enable row level security;

-- ---------------------------------------------------------------- lado do aluno
create or replace function public.rota_enviar_feedback(p_token text, p_tipo text, p_nota int, p_texto text,
  p_curso text default null, p_aula text default null, p_pagina text default null)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare v_id bigint := privado.aluno_do_token(p_token); v_txt text := btrim(coalesce(p_texto, '')); v_novo bigint;
begin
  if v_id is null then raise exception 'sessao_invalida'; end if;
  if coalesce(p_tipo, '') not in ('sugestao', 'problema', 'elogio', 'conteudo', 'outro') then raise exception 'feedback_tipo'; end if;
  if p_nota is not null and (p_nota < 1 or p_nota > 5) then raise exception 'feedback_tipo'; end if;
  if length(v_txt) < 5 then raise exception 'feedback_curto'; end if;
  if length(v_txt) > 2000 then raise exception 'feedback_longo'; end if;
  if (select count(*) from privado.feedback where aluno_id = v_id and criado > now() - interval '24 hours') >= 10 then raise exception 'limite_diario'; end if;
  insert into privado.feedback (aluno_id, tipo, nota, texto, curso, aula, pagina)
  values (v_id, p_tipo, p_nota, v_txt,
    case when exists (select 1 from privado.cursos where id = p_curso) then p_curso end,
    case when coalesce(p_aula, '') ~ '^\d+-\d+$' then p_aula end,
    left(nullif(btrim(coalesce(p_pagina, '')), ''), 60))
  returning id into v_novo;
  return jsonb_build_object('ok', true, 'id', v_novo);
end $$;

create or replace function public.rota_meus_feedbacks(p_token text)
returns jsonb language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(jsonb_build_object('id', id, 'tipo', tipo, 'nota', nota, 'texto', texto, 'curso', curso, 'aula', aula,
      'criado', criado, 'lido', status <> 'novo', 'resposta', resposta, 'respondido_em', respondido_em) order by criado desc), '[]'::jsonb)
  from privado.feedback where aluno_id = privado.aluno_do_token(p_token)
$$;

-- registra a visita de uma página (aluno logado ou visitante); ignora repetição da mesma página em 5 minutos
create or replace function public.rota_acesso(p_token text, p_visitante text, p_pagina text,
  p_curso text default null, p_aula text default null, p_movel boolean default null)
returns void language plpgsql security definer set search_path = '' as $$
declare v_id bigint := privado.aluno_do_token(p_token);
        v_vis text := left(nullif(regexp_replace(coalesce(p_visitante, ''), '[^A-Za-z0-9-]', '', 'g'), ''), 40);
        v_pag text := left(nullif(regexp_replace(coalesce(p_pagina, ''), '[^a-z0-9_-]', '', 'g'), ''), 30);
        v_cur text := case when exists (select 1 from privado.cursos where id = p_curso) then p_curso end;
        v_aula text := case when coalesce(p_aula, '') ~ '^\d+-\d+$' then p_aula end;
begin
  if v_pag is null or (v_id is null and v_vis is null) then return; end if;
  if exists (select 1 from privado.acessos where quando > now() - interval '5 minutes'
             and coalesce(aluno_id, -1) = coalesce(v_id, -1) and coalesce(visitante, '') = coalesce(v_vis, '')
             and pagina = v_pag and curso is not distinct from v_cur and aula is not distinct from v_aula) then return; end if;
  -- trava simples contra abuso: no máximo 120 registros por visitante/aluno por hora
  if (select count(*) from privado.acessos where quando > now() - interval '1 hour'
      and ((v_id is not null and aluno_id = v_id) or (v_id is null and visitante = v_vis))) >= 120 then return; end if;
  insert into privado.acessos (aluno_id, visitante, pagina, curso, aula, movel) values (v_id, v_vis, v_pag, v_cur, v_aula, p_movel);
  if v_id is not null then update privado.alunos set ultimo_acesso = now() where id = v_id; end if;
  if random() < 0.01 then delete from privado.acessos where quando < now() - interval '365 days'; end if;
end $$;

-- ---------------------------------------------------------------- painel (só admin)
create or replace function public.adm_feedback(p_token text, p_status text default 'novo')
returns jsonb language plpgsql stable security definer set search_path = '' as $$
declare v_adm bigint := privado.admin_do_token(p_token);
begin
  return coalesce((select jsonb_agg(jsonb_build_object('id', f.id, 'tipo', f.tipo, 'nota', f.nota, 'texto', f.texto, 'curso', f.curso, 'aula', f.aula,
      'pagina', f.pagina, 'status', f.status, 'resposta', f.resposta, 'respondido_em', f.respondido_em, 'criado', f.criado,
      'aluno_id', a.id, 'nome', a.nome, 'apelido', a.apelido, 'telefone', a.telefone) order by f.criado desc)
    from privado.feedback f left join privado.alunos a on a.id = f.aluno_id
    where p_status = 'todos' or f.status = p_status), '[]'::jsonb);
end $$;

create or replace function public.adm_feedback_acao(p_token text, p_id bigint, p_acao text, p_resposta text default null)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare v_adm bigint := privado.admin_do_token(p_token);
begin
  if p_acao = 'responder' then
    if length(btrim(coalesce(p_resposta, ''))) < 2 then raise exception 'resposta_curta'; end if;
    update privado.feedback set resposta = btrim(p_resposta), respondido_em = now(), status = case when status = 'novo' then 'lido' else status end where id = p_id;
  elsif p_acao in ('novo', 'lido', 'arquivado') then
    update privado.feedback set status = p_acao where id = p_id;
  elsif p_acao = 'apagar' then
    delete from privado.feedback where id = p_id;
  else raise exception 'sem_permissao';
  end if;
  if not found then raise exception 'feedback_nao_encontrado'; end if;
  perform privado.registrar(v_adm, 'feedback_' || p_acao, p_id::text);
  return jsonb_build_object('ok', true);
end $$;

create or replace function public.adm_acessos(p_token text, p_dias int default 30)
returns jsonb language plpgsql stable security definer set search_path = '' as $$
declare v_adm bigint := privado.admin_do_token(p_token);
        v_dias int := greatest(1, least(coalesce(p_dias, 30), 365));
        v_ini timestamptz := now() - make_interval(days => v_dias);
        v_hoje date := (now() at time zone 'America/Sao_Paulo')::date;
begin
  return jsonb_build_object(
    'dias', v_dias,
    'totais', (select jsonb_build_object(
        'visitas', count(*) filter (where quando > v_ini),
        'hoje', count(*) filter (where (quando at time zone 'America/Sao_Paulo')::date = v_hoje),
        'visitantes', count(distinct coalesce('a' || aluno_id::text, visitante)) filter (where quando > v_ini),
        'visitantes_hoje', count(distinct coalesce('a' || aluno_id::text, visitante)) filter (where (quando at time zone 'America/Sao_Paulo')::date = v_hoje),
        'alunos', count(distinct aluno_id) filter (where quando > v_ini),
        'alunos_hoje', count(distinct aluno_id) filter (where (quando at time zone 'America/Sao_Paulo')::date = v_hoje),
        'movel', round(100.0 * count(*) filter (where quando > v_ini and movel) / nullif(count(*) filter (where quando > v_ini and movel is not null), 0)),
        'desde', min(quando))
      from privado.acessos),
    'por_dia', (select coalesce(jsonb_agg(jsonb_build_object('dia', to_char(d, 'YYYY-MM-DD'), 'n', coalesce(x.n, 0), 'u', coalesce(x.u, 0)) order by d), '[]'::jsonb)
      from generate_series(v_hoje - (least(v_dias, 90) - 1), v_hoje, interval '1 day') d
      left join (select (quando at time zone 'America/Sao_Paulo')::date as dia, count(*) as n, count(distinct coalesce('a' || aluno_id::text, visitante)) as u
                 from privado.acessos where quando > now() - interval '91 days' group by 1) x on x.dia = d::date),
    'horas', (select coalesce(jsonb_agg(jsonb_build_object('h', h, 'n', coalesce(x.n, 0)) order by h), '[]'::jsonb)
      from generate_series(0, 23) h
      left join (select extract(hour from quando at time zone 'America/Sao_Paulo')::int as hr, count(*) as n
                 from privado.acessos where quando > v_ini group by 1) x on x.hr = h),
    'paginas', (select coalesce(jsonb_agg(jsonb_build_object('pagina', pagina, 'n', n, 'u', u) order by n desc), '[]'::jsonb) from (
      select pagina, count(*) as n, count(distinct coalesce('a' || aluno_id::text, visitante)) as u
      from privado.acessos where quando > v_ini group by pagina order by n desc limit 15) p),
    'aulas', (select coalesce(jsonb_agg(jsonb_build_object('aula', curso || '/' || aula, 'n', n, 'u', u) order by n desc), '[]'::jsonb) from (
      select curso, aula, count(*) as n, count(distinct coalesce('a' || aluno_id::text, visitante)) as u
      from privado.acessos where quando > v_ini and aula is not null group by curso, aula order by n desc limit 15) p),
    'cursos', (select coalesce(jsonb_agg(jsonb_build_object('curso', curso, 'n', n, 'u', u) order by n desc), '[]'::jsonb) from (
      select curso, count(*) as n, count(distinct coalesce('a' || aluno_id::text, visitante)) as u
      from privado.acessos where quando > v_ini and curso is not null group by curso order by n desc) p),
    'recentes', (select coalesce(jsonb_agg(jsonb_build_object('quando', r.quando, 'pagina', r.pagina, 'curso', r.curso, 'aula', r.aula, 'movel', r.movel,
        'aluno_id', a.id, 'nome', a.nome, 'apelido', a.apelido, 'visitante', left(r.visitante, 6)) order by r.quando desc), '[]'::jsonb)
      from (select * from privado.acessos order by quando desc limit 150) r left join privado.alunos a on a.id = r.aluno_id),
    'online', (select coalesce(jsonb_agg(jsonb_build_object('aluno_id', a.id, 'nome', a.nome, 'apelido', a.apelido, 'quando', o.quando, 'pagina', o.pagina, 'curso', o.curso, 'aula', o.aula) order by o.quando desc), '[]'::jsonb)
      from (select distinct on (aluno_id) aluno_id, quando, pagina, curso, aula from privado.acessos
            where aluno_id is not null and quando > now() - interval '15 minutes' order by aluno_id, quando desc) o
      join privado.alunos a on a.id = o.aluno_id),
    'visitantes_online', (select count(distinct visitante) from privado.acessos where aluno_id is null and quando > now() - interval '15 minutes')
  );
end $$;

-- detalhes extras de um aluno no painel: acessos recentes, dias ativos e feedbacks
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
    'duvidas', (select count(*) from privado.duvidas where aluno_id = p_id));
end $$;

-- contadores do menu do painel: dúvidas pendentes + feedbacks novos + alunos online
create or replace function public.adm_contadores(p_token text)
returns jsonb language plpgsql stable security definer set search_path = '' as $$
declare v_adm bigint := privado.admin_do_token(p_token);
begin
  return jsonb_build_object(
    'duvidas_pendentes', (select count(*) from privado.duvidas where status = 'pendente'),
    'feedback_novos', (select count(*) from privado.feedback where status = 'novo'),
    'online', (select count(distinct coalesce('a' || aluno_id::text, visitante)) from privado.acessos where quando > now() - interval '15 minutes'));
end $$;

do $$
declare f text;
begin
  foreach f in array array[
    'rota_enviar_feedback(text,text,integer,text,text,text,text)', 'rota_meus_feedbacks(text)',
    'rota_acesso(text,text,text,text,text,boolean)',
    'adm_feedback(text,text)', 'adm_feedback_acao(text,bigint,text,text)', 'adm_acessos(text,integer)',
    'adm_aluno_extra(text,bigint)', 'adm_contadores(text)']
  loop
    execute format('revoke all on function public.%s from public', f);
    execute format('grant execute on function public.%s to anon, authenticated', f);
  end loop;
end $$;

-- (006b) visitas de administradores não entram na estatística: rota_acesso só atualiza ultimo_acesso deles
-- (aplicado como migração separada; ver a versão final de rota_acesso no banco)
