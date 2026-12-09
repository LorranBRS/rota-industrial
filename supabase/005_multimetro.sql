-- Aula especial: Multímetro na Prática (área "especiais" em data/cursos.js).
insert into privado.cursos (id, titulo, aulas, testes, carga) values
  ('multimetro', 'Multímetro na Prática', 3, 3, '1h30')
on conflict (id) do update set titulo = excluded.titulo, aulas = excluded.aulas, testes = excluded.testes, carga = excluded.carga;
