-- Aulas especiais: cursos avulsos fora da trilha de Elétrica (área "especiais" em data/cursos.js).
-- Cada curso novo precisa estar em privado.cursos para dúvidas, simulado e certificado funcionarem.
insert into privado.cursos (id, titulo, aulas, testes, carga) values
  ('ventilador-teto', 'Ventilador de Teto', 1, 1, '1h')
on conflict (id) do update set titulo = excluded.titulo, aulas = excluded.aulas, testes = excluded.testes, carga = excluded.carga;
