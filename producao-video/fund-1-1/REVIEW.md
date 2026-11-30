# REVIEW — Fundamentos 1-1 (piloto, estilo A "Prancheta técnica")

## Escolhas
- Estilo A escolhido pelo usuário. Não construídos: B "Dentro do fio" (zoom contínuo) e C "Pergunta de obra" (cortes por forma). Ver STORYLINES.md.
- Voz: Kokoro local, `pf_dora`, pt-BR, velocidade 0,85 (a 0,95 passava de 3,3 palavras/s, rápido demais para aula).
- Sem música: a biblioteca exige conta HeyGen. A narração é o relógio.
- 8 cenas visuais, 15 falas, ~105 s. Pistas de animação estimadas pela posição da palavra na fala (a voz local não dá tempo por palavra).
- O que se escreve "culomb" na fala aparece "COULOMB (C)" na tela, para a voz pronunciar certo.

## Medido
- `check`: 0 erros, 0 avisos (lint, runtime, layout, movimento, contraste, ritmo, áudio).
- Narração normalizada para −16 LUFS com pico máximo de −1,5 dBTP (filtro `loudnorm` do ffmpeg).
- Quadros conferidos no fim de cada fala (2 folhas de contato).

## Não verificado
- A voz foi **gerada, não ouvida**: pronúncia e entonação precisam do ouvido do usuário.
- As pistas por estimativa podem adiantar ou atrasar o desenho em cerca de 0,3 s em relação à palavra.

## Corrigido na revisão
- O CSS `.tr` anulava `stroke` e `stroke-width` dos elementos (fio branco e fino). Agora o CSS só preenche o que o elemento não define.
- Os sinais +/− das bolinhas ficavam brancos (o CSS anulava `fill`). O preenchimento padrão foi para o `<svg>`.
- Registro do cano: passou a ser vista frontal (volante gira), sem cobrir o texto.
- Setas de "se atraem" passavam por cima das cargas: foram redesenhadas com ponta e fora das bolinhas.
- O título "AULA 1" encostava no título grande.

## Cena mais fraca
- "Trabalho" (pulseira antiestática): a pulseira lê como elipse. Com mais tempo, desenharia o fecho e o cabo com garra.

## Modelo para as próximas aulas
- `build.py`: a parte de narração, tempos e estilo é reaproveitável; as cenas (svg + js) são escritas por aula.
