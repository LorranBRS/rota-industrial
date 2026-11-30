# SPEC — Fundamentos 1-1 "Átomo, elétrons e carga elétrica" (estilo A: Prancheta técnica)

GOAL:    o aluno sai sabendo que corrente elétrica é o movimento ordenado dos elétrons livres que JÁ estão no fio, empurrados pela tensão.
OUTPUT:  HyperFrames, 1920 x 1080, 30 fps.
TIME:    ~120 s (soma das falas + 0,7 s de respiro por cena). Narração = relógio. Sem música.
LOOK:    a "prancheta": fundo #0f1d30 (cor da marca) com grade de papel milimetrado (linhas a cada 48 px, branco a 5 %, e a cada 240 px a 9 %) — a grade é o meio, não um vazio.
         Tinta: branco #e9eef5 para traço e texto; acento ÚNICO amarelo de segurança #f5b300 só no que está sendo explicado na hora; vermelho #ef6b5b = carga positiva, azul #5aa9ff = carga negativa (convenção do curso).
         Títulos: Oswald 700 (condensada, próxima da Barlow do site), 96–140 px, tracking +1 %, caixa alta. Texto: Inter 600, 40–56 px. Rótulos: Inter 700, 34 px.
         Meio: desenho técnico — tudo é desenhado traço a traço (stroke-dashoffset), 5–7 px de traço, pontas arredondadas, sem sombras, sem brilho.
OBJECTS: interruptor de parede (espelho retangular com tecla), lâmpada (bulbo + rosca), fio de cobre (dois condutores cor de cobre #c8773a com isolação), átomo (núcleo com bolinhas +/0, órbitas elípticas, elétrons), rede de átomos de cobre, pilha (+/−), cano com registro e água, pulseira antiestática, cabo em corte.
MOTION:  entrada de desenho: draw-on 0.6–1.0 s `power2.inOut`; chegada de texto: blur 8→0 + opacidade em 0.18 s, palavras a 0.08 s; elétrons em movimento: linear (é velocidade constante); troca de cena: "blur swap" no mesmo palco (saída 0.2 s blur 8 px, entrada 0.18 s), a grade nunca corta.
SHOTS:   ver roteiro.json (15 cenas); cada peça aparece na palavra que a nomeia (pistas estimadas pela posição da palavra na fala).
BANNED:  vazio escuro com elemento pequeno no meio (todo herói ≥ 40 % da altura); brilho/glow; gradientes; tudo centralizado e entrando junto; bullets; três cartões em fila; texto que se mexe enquanto é lido; logo no canto.
QA:      quadro do gancho (interruptor+lâmpada legíveis), átomo completo, rede de cobre com elétrons livres, corrente ordenada, cano/registro, atração/repulsão, cena final.
