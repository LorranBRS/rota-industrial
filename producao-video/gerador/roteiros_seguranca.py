"""Gera os roteiros (producao-video/roteiros/seg-*.json) das 8 aulas de Segurança em Eletricidade.

Texto original, baseado no conteúdo escrito do site (data/aulas/seguranca-eletricidade.js).
Curso introdutório: não substitui NR-10 nem curso prático de primeiros socorros.
Uso: python3 roteiros_seguranca.py
"""
import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CURSO, NOME = "seguranca-eletricidade", "Segurança em Eletricidade"
TESTE = {"fala": "Agora, faça o teste rápido logo abaixo do vídeo."}


def F(i, fala, tts=None):
    f = {"id": f"s{i:02d}", "fala": fala}
    if tts:
        f["tts"] = tts
    return f


def fim_teste(i):
    return dict(F(i, TESTE["fala"]))


AULAS = {}

# ------------------------------------------------------------------ 1-1 choque
AULAS["1-1"] = [
    {"tipo": "pergunta", "texto": "NO CHOQUE, QUEM MATA: A TENSÃO OU A CORRENTE?", "destaque": "CORRENTE", "tam": 104,
     "falas": [F(1, "No choque elétrico, quem mata é a tensão ou a corrente? A resposta muda o jeito de olhar para uma simples tomada.")]},
    {"tipo": "titulo", "linhas": ["CHOQUE", "ELÉTRICO"], "destaque": "CHOQUE",
     "sub": {"texto": "Corrente passando pelo corpo, entre dois pontos com DDP", "palavra": "passagem"},
     "falas": [F(2, "Choque é a passagem de corrente pelo corpo. Acontece quando o corpo fica entre dois pontos com diferença de potencial: fase e terra, fase e neutro, ou duas fases.")]},
    {"tipo": "formula", "formula": "I = U / R", "tam": 170,
     "simbolos": [{"simbolo": "I", "texto": "corrente no corpo", "palavra": "corrente"},
                  {"simbolo": "U", "texto": "tensão (V)", "palavra": "tensão"},
                  {"simbolo": "R", "texto": "resistência do corpo", "palavra": "resistência"}],
     "exemplo": {"palavra": "pele molhada", "fala": "s04",
                 "linhas": [{"texto": "127 V ÷ 1.000 Ω ≈ 127 mA", "destaque": "127 mA", "palavra": "passam cerca", "fala": "s04"}]},
     "falas": [F(3, "Quem mata é a corrente. Mas é a tensão que empurra essa corrente, e a resistência do corpo é que limita."),
               F(4, "Com a pele molhada, a resistência pode cair para perto de mil ohms. Numa tomada de cento e vinte e sete volts, passam cerca de cento e vinte e sete miliampères.")]},
    {"tipo": "diagrama", "svg": "seg-efeitos-corrente", "titulo": "EFEITOS DA CORRENTE NO CORPO",
     "partes": [{"ate": 0.5}, {"ate": 1, "palavra": "algumas dezenas", "fala": "s06"}],
     "falas": [F(5, "Os efeitos crescem com a corrente. Acima de uns dez miliampères, a mão pode grudar no condutor, e a pessoa não consegue soltar."),
               F(6, "Com algumas dezenas de miliampères, a respiração pode parar, e o coração pode entrar em fibrilação: ele treme em vez de bombear.")]},
    {"tipo": "lista", "titulo": "O QUE AGRAVA O CHOQUE", "itens": [
        {"titulo": "Intensidade", "texto": "mais corrente, efeitos piores", "palavra": "intensidade", "cor": "pos"},
        {"titulo": "Tempo", "texto": "por isso o DR desliga em fração de segundo", "palavra": "tempo", "cor": "am"},
        {"titulo": "Caminho", "texto": "mão-mão e mão-pé passam pelo coração", "palavra": "caminho", "cor": "pos"},
        {"titulo": "Umidade", "texto": "pele, piso molhado e metal", "palavra": "umidade", "cor": "neg"}],
     "falas": [F(7, "O que agrava o choque: a intensidade da corrente, o tempo de passagem, o caminho pelo corpo, já que de mão para mão ou de mão para pé ela atravessa o coração, e a umidade.")]},
    {"tipo": "diagrama", "svg": "seg-toque-passo", "titulo": "TENSÃO DE TOQUE E DE PASSO",
     "partes": [{"ate": 0.47, "palavra": "tensão de toque"}, {"ate": 1, "palavra": "tensão de passo", "fala": "s09"}],
     "falas": [F(8, "Também dá para levar choque sem tocar num fio. Na tensão de toque, a carcaça de uma máquina com defeito fica energizada, e a corrente vai da mão para os pés."),
               F(9, "Na tensão de passo, o solo perto de um cabo caído fica energizado, e a corrente entra por um pé e sai pelo outro.")]},
    {"tipo": "alerta", "titulo": "CABO CAÍDO NO CHÃO", "texto": "Não se aproxime. Afaste as pessoas e ligue 193 e para a concessionária.",
     "destaque": "Não se aproxime",
     "apoio": {"texto": "Se já estiver perto: saia com passos curtos, sem afastar os pés.", "palavra": "passos curtos"},
     "falas": [F(10, "Viu um cabo de rede caído no chão? Não se aproxime. Afaste as pessoas e ligue para os bombeiros e para a concessionária. Se já estiver perto, saia com passos curtos, sem afastar os pés.")]},
    {"tipo": "fim", "frases": [
        {"texto": "Quem mata é a corrente; a tensão empurra", "palavra": "quem mata"},
        {"texto": "Pele molhada: resistência cai, risco sobe", "palavra": "molhada"},
        {"texto": "Dezenas de mA já podem ser fatais", "destaque": "fatais", "palavra": "dezenas"}],
     "falas": [F(11, "Resumindo: quem mata é a corrente, empurrada pela tensão. Com a pele molhada, o risco sobe. E algumas dezenas de miliampères já podem ser fatais."),
               fim_teste(12)]},
]

# ------------------------------------------------------------------ 1-2 arco
AULAS["1-2"] = [
    {"tipo": "pergunta", "texto": "DÁ PARA SE QUEIMAR SEM ENCOSTAR EM NADA?", "destaque": "SEM ENCOSTAR", "tam": 104,
     "falas": [F(1, "Dá para se queimar gravemente num painel elétrico sem encostar em nada? Dá. O nome disso é arco elétrico.")]},
    {"tipo": "titulo", "linhas": ["ARCO", "ELÉTRICO"], "destaque": "ARCO",
     "sub": {"texto": "Corrente passando pelo ar: curto, manobra com carga, ferramenta no barramento", "palavra": "pelo ar"},
     "falas": [F(2, "O arco é a corrente passando pelo ar, entre dois condutores, ou entre um condutor e a terra. Acontece num curto-circuito, ao abrir uma chave com carga, ou quando uma ferramenta cai no barramento.")]},
    {"tipo": "numero", "valor": "15.000 °C", "tam": 200, "rotulo": "no centro do arco: mais quente que a superfície do Sol",
     "destaque_rotulo": "superfície do Sol", "palavra": "quinze mil",
     "apoio": {"texto": "Queima a pele a distância, mesmo sem contato.", "palavra": "a distância"},
     "falas": [F(3, "O centro do arco pode passar de quinze mil graus Celsius, mais quente que a superfície do Sol. Ele queima a pele a distância, mesmo sem contato.")]},
    {"tipo": "lista", "titulo": "O QUE O ARCO PRODUZ", "itens": [
        {"titulo": "Calor intenso", "texto": "queimaduras a distância", "palavra": "calor", "cor": "pos"},
        {"titulo": "Metal derretido", "texto": "gotas de cobre lançadas em alta velocidade", "palavra": "metal", "cor": "am"},
        {"titulo": "Onda de pressão", "texto": "arremessa a pessoa e rompe tímpanos", "palavra": "pressão", "cor": "neg"},
        {"titulo": "Luz e ultravioleta", "texto": "lesões nos olhos", "palavra": "luz", "cor": "am"},
        {"titulo": "Gases tóxicos", "texto": "fumaça", "palavra": "gases", "cor": "cinza"}],
     "falas": [F(4, "Além do calor, o arco lança metal derretido, gera uma onda de pressão que pode arremessar a pessoa, uma luz forte que fere os olhos, e gases tóxicos.")]},
    {"tipo": "lista", "titulo": "CAUSAS COMUNS", "itens": [
        {"titulo": "Ferramenta caída no barramento", "palavra": "ferramenta", "marca": "!", "cor": "pos"},
        {"titulo": "Multímetro na função errada", "palavra": "multímetro", "marca": "!", "cor": "pos"},
        {"titulo": "Disjuntor ou fusível manobrado com carga", "palavra": "disjuntores", "marca": "!", "cor": "pos"},
        {"titulo": "Poeira, umidade e animais no painel", "palavra": "poeira", "marca": "!", "cor": "am"},
        {"titulo": "Bornes frouxos e contatos gastos", "palavra": "bornes", "marca": "!", "cor": "am"}],
     "falas": [F(5, "As causas mais comuns: uma ferramenta que cai sobre o barramento, o multímetro na função errada, tirar ou pôr disjuntores e fusíveis com carga, poeira, umidade e animais dentro do painel, e bornes frouxos.")]},
    {"tipo": "comparacao",
     "esq": {"titulo": "SINTÉTICO", "sub": "poliéster, náilon", "cor": "pos", "palavra": "sintética",
             "itens": [{"texto": "derrete e gruda na pele", "palavra": "derrete"}]},
     "dir": {"titulo": "PROTEÇÃO", "sub": "vestimenta antichama (ATPV)", "cor": "verde", "palavra": "antichama", "fala": "s07",
             "itens": [{"texto": "classificação maior que a energia do painel", "palavra": "maior", "fala": "s07"},
                       {"texto": "algodão por baixo", "palavra": "algodão", "fala": "s07"}]},
     "falas": [F(6, "Roupa sintética, como poliéster e náilon, derrete e gruda na pele."),
               F(7, "A proteção é a vestimenta antichama, com classificação maior que a energia calculada para o painel, e roupa de algodão por baixo.")]},
    {"tipo": "alerta", "titulo": "A VESTIMENTA É A ÚLTIMA BARREIRA", "texto": "Antes dela: trabalhar desenergizado, manter distância e manobrar de longe.",
     "destaque": "desenergizado",
     "apoio": {"texto": "Quem não está autorizado e protegido fica longe do painel aberto.", "palavra": "de longe"},
     "falas": [F(8, "Mas a vestimenta é a última barreira. Antes dela vem trabalhar desenergizado, manter distância, e fazer as manobras de longe, com o painel fechado.")]},
    {"tipo": "fim", "frases": [
        {"texto": "O arco queima mesmo sem contato", "palavra": "sem contato"},
        {"texto": "Sintético derrete: antichama + algodão", "palavra": "sintética"},
        {"texto": "Melhor proteção: trabalhar desenergizado", "destaque": "desenergizado", "palavra": "melhor proteção"}],
     "falas": [F(9, "Resumindo: o arco queima mesmo sem contato. Roupa sintética agrava a queimadura. E a melhor proteção é trabalhar desenergizado."),
               fim_teste(10)]},
]

# ------------------------------------------------------------------ 1-3 incêndios
AULAS["1-3"] = [
    {"tipo": "pergunta", "texto": "COMO COMEÇA UM INCÊNDIO ELÉTRICO?", "destaque": "INCÊNDIO",
     "falas": [F(1, "Quase todo incêndio de origem elétrica começa do mesmo jeito: calor demais num ponto da instalação.")]},
    {"tipo": "titulo", "linhas": ["INCÊNDIOS DE", "ORIGEM ELÉTRICA"], "destaque": "ORIGEM ELÉTRICA",
     "sub": {"texto": "Causas, sinais de alerta e o extintor certo", "palavra": "causas"},
     "falas": [F(2, "Nesta aula: as causas, os sinais de alerta, e o extintor certo para fogo em equipamento energizado.")]},
    {"tipo": "lista", "titulo": "CAUSAS MAIS COMUNS", "itens": [
        {"titulo": "Sobrecarga", "texto": "cabo com mais corrente do que suporta", "palavra": "sobrecarga", "cor": "pos"},
        {"titulo": "Mau contato", "texto": "conexão frouxa ou oxidada esquenta no ponto", "palavra": "mau contato", "cor": "am"},
        {"titulo": "Benjamins e extensões", "texto": "vários aparelhos numa tomada", "palavra": "benjamins", "cor": "am"},
        {"titulo": "Disjuntor trocado por maior", "texto": "o cabo fica sem proteção", "palavra": "disjuntor", "fala": "s04", "cor": "pos"},
        {"titulo": "Emendas mal feitas", "texto": "aquecem escondidas no forro", "palavra": "emendas", "fala": "s04", "cor": "neg"}],
     "falas": [F(3, "As causas mais comuns: sobrecarga, quando o cabo leva mais corrente do que suporta; mau contato, numa conexão frouxa ou oxidada; e benjamins e extensões com vários aparelhos."),
               F(4, "E ainda o disjuntor trocado por um maior, que deixa o cabo sem proteção, e as emendas mal feitas, escondidas no forro.")]},
    {"tipo": "lista", "titulo": "SINAIS DE ALERTA", "itens": [
        {"titulo": "Cheiro de plástico queimado", "palavra": "cheiro", "marca": "!", "cor": "am"},
        {"titulo": "Tomada morna, plugue escurecido", "palavra": "morna", "marca": "!", "cor": "am"},
        {"titulo": "Disjuntor que desarma sempre", "palavra": "desarma", "marca": "!", "cor": "am"},
        {"titulo": "Chiado e estalos no quadro", "palavra": "chiado", "marca": "!", "cor": "am"}],
     "falas": [F(5, "Fique atento aos sinais: cheiro de plástico queimado, tomada morna ou plugue escurecido, disjuntor que desarma com frequência, e chiado ou estalos no quadro.")]},
    {"tipo": "lista", "titulo": "SE O FOGO COMEÇAR", "itens": [
        {"titulo": "Desligue a energia no quadro", "texto": "se der para fazer com segurança", "palavra": "desligue", "cor": "am"},
        {"titulo": "Avise as pessoas e ligue 193", "palavra": "avise", "cor": "am"},
        {"titulo": "Combata só foco pequeno", "texto": "com rota de fuga às costas", "palavra": "foco for pequeno", "cor": "am"}],
     "falas": [F(6, "Se o fogo começar: desligue a energia no quadro, se puder fazer isso com segurança. Avise as pessoas e ligue para os bombeiros, no cento e noventa e três. E só combata se o foco for pequeno e você tiver rota de fuga.")]},
    {"tipo": "comparacao",
     "esq": {"titulo": "ÁGUA, ESPUMA", "sub": "conduzem eletricidade", "cor": "pos", "palavra": "água",
             "itens": [{"texto": "nunca em equipamento energizado", "palavra": "nunca"}]},
     "dir": {"titulo": "CO₂ OU PÓ", "sub": "extintor BC ou ABC", "cor": "verde", "palavra": "gás carbônico", "fala": "s08",
             "itens": [{"texto": "classe C: equipamento energizado", "palavra": "classe C", "fala": "s08"}]},
     "falas": [F(7, "Em equipamento energizado, nunca use água nem espuma: elas conduzem a eletricidade até você."),
               F(8, "O certo é o extintor de gás carbônico ou de pó, BC ou ABC. É a classe C, de equipamentos energizados.")]},
    {"tipo": "fim", "frases": [
        {"texto": "Calor num ponto é o começo do incêndio", "palavra": "calor"},
        {"texto": "Disjuntor nunca se troca por um maior", "palavra": "disjuntor"},
        {"texto": "Energizado: CO₂ ou pó, nunca água", "destaque": "nunca água", "palavra": "gás carbônico"}],
     "falas": [F(9, "Resumindo: o incêndio começa com calor num ponto. Disjuntor nunca se troca por um maior. E em equipamento energizado, gás carbônico ou pó, nunca água."),
               fim_teste(10)]},
]

# ------------------------------------------------------------------ 2-1 EPI e EPC
AULAS["2-1"] = [
    {"tipo": "pergunta", "texto": "O EPI É A PRIMEIRA PROTEÇÃO?", "destaque": "PRIMEIRA",
     "falas": [F(1, "Muita gente acha que segurança é só vestir o EPI. Mas ele é a última linha de defesa, não a primeira.")]},
    {"tipo": "lista", "titulo": "ORDEM DE PRIORIDADE", "itens": [
        {"titulo": "Eliminar o risco", "texto": "trabalhar desenergizado", "palavra": "eliminar", "cor": "verde"},
        {"titulo": "Proteção coletiva (EPC)", "texto": "protege todo mundo", "palavra": "coletiva", "cor": "am"},
        {"titulo": "Proteção individual (EPI)", "texto": "protege só quem está usando", "palavra": "individual", "cor": "pos"}],
     "falas": [F(2, "A ordem é: primeiro, eliminar o risco, trabalhando desenergizado. Depois, a proteção coletiva, o EPC. E por último, a proteção individual, o EPI, que protege só quem está usando.")]},
    {"tipo": "lista", "titulo": "EPC: PROTEGE TODO MUNDO", "itens": [
        {"titulo": "Cones, fitas e grades", "texto": "isolam a área", "palavra": "cones", "cor": "am"},
        {"titulo": "Placas de sinalização", "palavra": "placas", "cor": "am"},
        {"titulo": "Cadeados de bloqueio", "palavra": "cadeados", "cor": "am"},
        {"titulo": "Aterramento temporário", "palavra": "aterramento", "cor": "am"},
        {"titulo": "Mantas e tapetes isolantes", "palavra": "mantas", "cor": "am"}],
     "falas": [F(3, "São EPCs: cones, fitas e grades que isolam a área, placas de sinalização, cadeados de bloqueio, o conjunto de aterramento temporário, e mantas e tapetes isolantes.")]},
    {"tipo": "lista", "titulo": "EPI DO ELETRICISTA", "itens": [
        {"titulo": "Capacete para trabalho elétrico", "palavra": "capacete", "cor": "neg"},
        {"titulo": "Óculos e protetor facial", "palavra": "óculos", "cor": "neg"},
        {"titulo": "Luva isolante + luva de couro", "palavra": "luvas", "cor": "neg"},
        {"titulo": "Calçado isolante, sem metal", "palavra": "calçado", "cor": "neg"},
        {"titulo": "Vestimenta adequada ao risco", "palavra": "vestimenta", "cor": "neg"}],
     "falas": [F(4, "O EPI do eletricista: capacete para trabalho elétrico, óculos e protetor facial, luvas isolantes com luva de couro por cima, calçado isolante sem partes metálicas, e vestimenta adequada ao risco.")]},
    {"tipo": "lista", "titulo": "ANTES DE USAR", "itens": [
        {"titulo": "CA válido", "texto": "Certificado de Aprovação (NR-6)", "palavra": "certificado", "marca": "✓", "cor": "verde"},
        {"titulo": "Teste de inflar a luva", "texto": "procure furos, cortes e ressecamento", "palavra": "inflar", "marca": "✓", "cor": "verde"},
        {"titulo": "Tire anéis, relógio e correntes", "palavra": "anéis", "marca": "✓", "cor": "verde"}],
     "falas": [F(5, "Antes de usar: confira se o EPI tem certificado de aprovação válido. Faça o teste de inflar a luva isolante, procurando furos. E tire anéis, relógio e correntes.")]},
    {"tipo": "alerta", "titulo": "LUVA FURADA NÃO ISOLA", "texto": "A luva de couro protege contra cortes. Quem isola é a de borracha: furou, não use.",
     "destaque": "Quem isola é a de borracha",
     "apoio": {"texto": "Fita isolante no cabo não transforma ferramenta comum em isolada.", "palavra": "fita isolante", "fala": "s07"},
     "falas": [F(6, "Atenção: a luva de couro só protege contra cortes. Quem isola é a de borracha. Se ela tem um furo, não use."),
               F(7, "E fita isolante enrolada no cabo não transforma uma ferramenta comum em ferramenta isolada.")]},
    {"tipo": "fim", "frases": [
        {"texto": "Eliminar o risco, depois EPC, depois EPI", "palavra": "eliminar"},
        {"texto": "EPI só com CA válido e inspecionado", "palavra": "inspecionado"},
        {"texto": "Luva de borracha furada: descarte", "destaque": "descarte", "palavra": "furada"}],
     "falas": [F(8, "Resumindo: primeiro eliminar o risco, depois o EPC, e por último o EPI. Todo EPI com certificado válido e inspecionado. E luva de borracha furada vai para o descarte."),
               fim_teste(9)]},
]

# ------------------------------------------------------------------ 2-2 desenergização
AULAS["2-2"] = [
    {"tipo": "pergunta", "texto": "DESLIGUEI O DISJUNTOR. ESTÁ SEGURO?", "destaque": "ESTÁ SEGURO?", "tam": 110,
     "falas": [F(1, "Desliguei o disjuntor, então está seguro? Não. Muitos acidentes acontecem justamente com quem desligou.")]},
    {"tipo": "lista", "titulo": "POR QUE DESLIGAR NÃO BASTA", "itens": [
        {"titulo": "Era o disjuntor de outro circuito", "palavra": "outro circuito", "marca": "!", "cor": "pos"},
        {"titulo": "Alguém religou sem saber", "palavra": "religou", "marca": "!", "cor": "pos"},
        {"titulo": "Outra fonte: gerador, nobreak, solar", "palavra": "outra fonte", "marca": "!", "cor": "pos"},
        {"titulo": "Capacitor ainda carregado", "palavra": "capacitor", "marca": "!", "cor": "pos"}],
     "falas": [F(2, "O disjuntor era de outro circuito. Alguém religou sem saber. Havia outra fonte, como gerador, nobreak ou placa solar. Ou um capacitor ainda estava carregado.")]},
    {"tipo": "diagrama", "svg": "seg-desenergizacao", "titulo": "OS 6 PASSOS DA NR-10", "eixo": "y",
     "partes": [{"ate": 0.47, "palavra": "seccionamento"}, {"ate": 1, "palavra": "quatro", "fala": "s04"}],
     "falas": [F(3, "Por isso a NR-10 define seis passos. Um: seccionamento, abrir o circuito certo. Dois: bloquear a religação. Três: constatar a ausência de tensão, medindo.",
                 "Por isso a norma NR dez define seis passos. Um: seccionamento, abrir o circuito certo. Dois: bloquear a religação. Três: constatar a ausência de tensão, medindo."),
               F(4, "Quatro: aterramento temporário. Cinco: proteger o que continua energizado por perto. Seis: sinalizar. Só então a instalação está desenergizada.")]},
    {"tipo": "lista", "titulo": "TESTA, MEDE, TESTA", "itens": [
        {"titulo": "Teste numa fonte energizada", "texto": "o detector está funcionando?", "palavra": "testa o instrumento", "cor": "am"},
        {"titulo": "Meça o circuito desligado", "texto": "todos os condutores", "palavra": "mede o circuito", "cor": "neg"},
        {"titulo": "Teste de novo na fonte", "texto": "não falhou no meio?", "palavra": "testa de novo", "cor": "am"}],
     "falas": [F(5, "No passo três, cuidado com detector com defeito. Use a regra: testa, mede, testa. Testa o instrumento numa fonte energizada, mede o circuito desligado, e testa de novo.")]},
    {"tipo": "pergunta", "texto": "PARA QUE ATERRAR SE JÁ ESTÁ DESLIGADO?", "destaque": "ATERRAR", "tam": 104, "palavra": "para que",
     "apoio": {"texto": "Religação por engano ou tensão induzida vão para a terra, não para você.", "palavra": "religar"},
     "falas": [F(6, "E para que aterrar, se já está desligado? Se alguém religar por engano, ou aparecer tensão induzida, a energia vai para a terra, em vez de passar por você.")]},
    {"tipo": "lista", "titulo": "FONTES ESQUECIDAS", "itens": [
        {"titulo": "Geradores e nobreaks", "palavra": "geradores", "cor": "pos"},
        {"titulo": "Placas solares", "texto": "geram com sol, mesmo sem a rede", "palavra": "placas solares", "cor": "am"},
        {"titulo": "Capacitores", "texto": "espere a descarga", "palavra": "capacitores", "cor": "neg"},
        {"titulo": "Comando de outro quadro", "palavra": "comando", "cor": "pos"}],
     "falas": [F(7, "Lembre das fontes esquecidas: geradores e nobreaks; placas solares, que geram com sol mesmo com a rede desligada; capacitores, que precisam descarregar; e circuitos de comando que vêm de outro quadro.")]},
    {"tipo": "fim", "frases": [
        {"texto": "Desligar o disjuntor não basta", "palavra": "não basta"},
        {"texto": "6 passos antes de pôr a mão", "palavra": "seis passos"},
        {"texto": "Detector: testa, mede, testa", "destaque": "testa, mede, testa", "palavra": "testa, mede"}],
     "falas": [F(8, "Resumindo: desligar o disjuntor não basta. São seis passos antes de pôr a mão. E no detector: testa, mede, testa."),
               fim_teste(9)]},
]

# ------------------------------------------------------------------ 2-3 LOTO
AULAS["2-3"] = [
    {"tipo": "pergunta", "texto": "E SE ALGUÉM RELIGAR ENQUANTO VOCÊ TRABALHA?", "destaque": "RELIGAR", "tam": 104,
     "falas": [F(1, "Você está com a mão dentro da máquina, e alguém, do outro lado da fábrica, religa a chave. É para isso que existe o bloqueio.")]},
    {"tipo": "titulo", "linhas": ["BLOQUEIO E", "ETIQUETAGEM"], "destaque": "BLOQUEIO",
     "sub": {"texto": "LOTO (lockout / tagout): o passo 2 da desenergização", "palavra": "passo dois"},
     "falas": [F(2, "Bloqueio e etiquetagem é o passo dois da desenergização: garantir que ninguém religue o circuito enquanto alguém trabalha nele.")]},
    {"tipo": "diagrama", "svg": "seg-loto", "titulo": "UM CADEADO POR TRABALHADOR",
     "partes": [{"ate": 0.55}, {"ate": 1, "palavra": "garra múltipla", "fala": "s04"}],
     "falas": [F(3, "A regra de ouro: cada trabalhador coloca o seu próprio cadeado, e só ele tem a chave."),
               F(4, "Com várias pessoas, usa-se a garra múltipla. A chave só religa quando o último cadeado sair.")]},
    {"tipo": "comparacao",
     "esq": {"titulo": "ETIQUETA", "sub": "avisa", "cor": "am", "palavra": "etiqueta",
             "itens": [{"texto": "quem bloqueou, por quê, quando, contato", "palavra": "quem bloqueou"}]},
     "dir": {"titulo": "CADEADO", "sub": "impede", "cor": "verde", "palavra": "cadeado", "fala": "s06",
             "itens": [{"texto": "ninguém religa sem a chave", "palavra": "impede", "fala": "s06"}]},
     "falas": [F(5, "A etiqueta informa quem bloqueou, por quê, quando, e como contatar. Mas a etiqueta só avisa."),
               F(6, "Quem impede a religação é o cadeado. Etiqueta sozinha não é bloqueio.")]},
    {"tipo": "lista", "titulo": "PASSO A PASSO", "itens": [
        {"titulo": "Identificar todas as fontes", "palavra": "identificar", "cor": "am"},
        {"titulo": "Avisar quem será afetado", "palavra": "avisar", "cor": "am"},
        {"titulo": "Desligar e isolar as fontes", "palavra": "desligar", "cor": "am"},
        {"titulo": "Bloquear e etiquetar cada ponto", "palavra": "bloquear e etiquetar", "cor": "am"},
        {"titulo": "Liberar energia armazenada", "palavra": "liberar", "fala": "s08", "cor": "am"},
        {"titulo": "Testar: a máquina não pode partir", "palavra": "testar", "fala": "s08", "cor": "verde"}],
     "falas": [F(7, "O passo a passo: identificar todas as fontes de energia, avisar quem será afetado, desligar e isolar as fontes, e bloquear e etiquetar cada ponto."),
               F(8, "Depois, liberar a energia armazenada, como capacitores, molas e pressão. E testar: tente ligar, a máquina não pode partir.")]},
    {"tipo": "lista", "titulo": "NÃO É SÓ ELETRICIDADE", "itens": [
        {"titulo": "Elétrica", "texto": "seccionadora com cadeado", "palavra": "elétrica", "cor": "am"},
        {"titulo": "Pneumática e hidráulica", "texto": "válvula bloqueada, pressão aliviada", "palavra": "pneumática", "cor": "neg"},
        {"titulo": "Mecânica", "texto": "calço em peças suspensas", "palavra": "mecânica", "cor": "pos"},
        {"titulo": "Térmica", "texto": "esperar esfriar", "palavra": "térmica", "cor": "pos"}],
     "falas": [F(9, "E não é só eletricidade: o bloqueio vale para energia elétrica, pneumática, hidráulica, mecânica e térmica. Em máquinas, a NR-12 também exige isso.",
                 "E não é só eletricidade: o bloqueio vale para energia elétrica, pneumática, hidráulica, mecânica e térmica. Em máquinas, a norma NR doze também exige isso.")]},
    {"tipo": "fim", "frases": [
        {"texto": "Cada um com o seu cadeado", "palavra": "seu cadeado"},
        {"texto": "Etiqueta avisa, cadeado impede", "palavra": "etiqueta avisa"},
        {"texto": "Bloqueou? Teste a partida", "destaque": "Teste a partida", "palavra": "teste a partida"}],
     "falas": [F(10, "Resumindo: cada um com o seu cadeado. A etiqueta avisa, o cadeado impede. E depois de bloquear, teste a partida."),
               fim_teste(11)]},
]

# ------------------------------------------------------------------ 3-1 acidente
AULAS["3-1"] = [
    {"tipo": "pergunta", "texto": "SEU COLEGA ESTÁ LEVANDO CHOQUE. VOCÊ PUXA?", "destaque": "VOCÊ PUXA?", "tam": 104,
     "falas": [F(1, "Seu colega está levando choque. O impulso é puxar. Mas se ele ainda está na energia, você vira a segunda vítima.")]},
    {"tipo": "lista", "titulo": "PASSO A PASSO", "itens": [
        {"titulo": "Desligue a energia", "texto": "disjuntor, chave geral ou plugue", "palavra": "desligue", "cor": "am"},
        {"titulo": "Não dá para desligar?", "texto": "baixa tensão: afaste com material seco e isolante", "palavra": "não der", "cor": "am"},
        {"titulo": "Ligue 192 ou 193", "palavra": "ligue para", "fala": "s03", "cor": "pos"},
        {"titulo": "Avalie: responde? respira?", "texto": "se não: comece a RCP", "palavra": "avalie", "fala": "s03", "cor": "pos"}],
     "falas": [F(2, "Primeiro, desligue a energia: disjuntor, chave geral, ou tire o plugue da tomada. Se não der para desligar, em baixa tensão, afaste a vítima com um material seco e isolante, como um cabo de vassoura de madeira."),
               F(3, "Depois, ligue para o cento e noventa e dois ou o cento e noventa e três. E avalie: a vítima responde? Está respirando normalmente? Se não, comece a RCP.")]},
    {"tipo": "alerta", "titulo": "ALTA TENSÃO: NÃO SE APROXIME", "texto": "Rede de rua, cabo caído, subestação: isole a área e chame a concessionária e o 193.",
     "destaque": "isole a área",
     "falas": [F(4, "Na alta tensão, como rede de rua, cabo caído ou subestação, não se aproxime. Isole a área e chame a concessionária e os bombeiros.")]},
    {"tipo": "comparacao",
     "esq": {"titulo": "FAÇA", "sub": "queimadura elétrica", "cor": "verde", "palavra": "resfrie",
             "itens": [{"texto": "água corrente por ~20 min", "palavra": "água corrente"},
                       {"texto": "tire anéis e relógio", "palavra": "anéis"},
                       {"texto": "cubra com pano limpo", "palavra": "pano limpo"}]},
     "dir": {"titulo": "NÃO FAÇA", "sub": "pioram a lesão", "cor": "pos", "palavra": "não use", "fala": "s06",
             "itens": [{"texto": "gelo, pasta de dente, manteiga", "palavra": "gelo", "fala": "s06"},
                       {"texto": "furar bolhas", "palavra": "bolhas", "fala": "s06"},
                       {"texto": "arrancar roupa grudada", "palavra": "roupa grudada", "fala": "s06"}]},
     "falas": [F(5, "Na queimadura elétrica, com a energia já desligada: resfrie com água corrente por uns vinte minutos, tire anéis e relógio, e cubra com um pano limpo."),
               F(6, "Não use gelo, pasta de dente nem manteiga. Não fure bolhas, e não arranque roupa grudada na pele.")]},
    {"tipo": "pergunta", "texto": "ELE DISSE QUE ESTÁ BEM. PODE VOLTAR AO TRABALHO?", "destaque": "PODE VOLTAR", "tam": 100, "palavra": "e se",
     "apoio": {"texto": "Todo choque precisa de avaliação médica: lesões internas e arritmias aparecem depois.", "palavra": "avaliação médica"},
     "falas": [F(7, "E se a vítima levantar e disser que está bem? Mesmo assim, precisa de avaliação médica. A corrente pode causar queimaduras internas e alterações no coração que aparecem depois.")]},
    {"tipo": "fim", "frases": [
        {"texto": "Desligue antes de tocar na vítima", "palavra": "desligue"},
        {"texto": "Alta tensão: distância e 193", "palavra": "alta tensão"},
        {"texto": "Todo choque: avaliação médica", "destaque": "avaliação médica", "palavra": "avaliação"}],
     "falas": [F(8, "Resumindo: desligue antes de tocar na vítima. Em alta tensão, distância e bombeiros. E todo choque precisa de avaliação médica."),
               F(9, "Primeiros socorros se aprendem na prática: faça um curso presencial. Agora, faça o teste rápido logo abaixo do vídeo.")]},
]

# ------------------------------------------------------------------ 3-2 RCP
AULAS["3-2"] = [
    {"tipo": "pergunta", "texto": "NÃO RESPONDE E NÃO RESPIRA. E\u00a0AGORA?", "destaque": "E\u00a0AGORA?", "tam": 110,
     "falas": [F(1, "A pessoa não responde e não respira normalmente. Cada minuto sem ajuda diminui a chance de sobreviver.")]},
    {"tipo": "titulo", "linhas": ["NOÇÕES", "DE RCP"], "destaque": "RCP",
     "sub": {"texto": "Ressuscitação cardiopulmonar: manter o sangue circulando até o socorro", "palavra": "circulando"},
     "falas": [F(2, "A RCP, ressuscitação cardiopulmonar, mantém o sangue circulando até o desfibrilador e a equipe médica chegarem. Feita por quem está perto, ela aumenta muito a chance de sobreviver.")]},
    {"tipo": "lista", "titulo": "ANTES DE COMEÇAR", "itens": [
        {"titulo": "Local seguro: energia desligada", "palavra": "seguro", "cor": "am"},
        {"titulo": "Chame alto e toque nos ombros", "palavra": "chame", "cor": "am"},
        {"titulo": "Ligue 192 e peça o DEA", "texto": "desfibrilador externo automático", "palavra": "ligue", "cor": "pos"}],
     "falas": [F(3, "Antes: confira se o local é seguro, com a energia desligada. Chame alto e toque nos ombros. Ligue para o cento e noventa e dois e peça para buscarem um DEA, o desfibrilador.")]},
    {"tipo": "diagrama", "svg": "seg-rcp", "titulo": "COMPRESSÕES NO ADULTO",
     "partes": [{"ate": 0.43}, {"ate": 1, "palavra": "forte e rápido", "fala": "s05"}],
     "falas": [F(4, "Coloque a base de uma mão no centro do peito, a outra por cima, com os braços esticados."),
               F(5, "Comprima forte e rápido: de cem a cento e vinte vezes por minuto, afundando de cinco a seis centímetros, e deixe o peito voltar totalmente.")]},
    {"tipo": "comparacao",
     "esq": {"titulo": "SEM TREINO", "sub": "em ventilação", "cor": "am", "palavra": "não é treinado",
             "itens": [{"texto": "só compressões, sem parar", "palavra": "só compressões"}]},
     "dir": {"titulo": "TREINADO", "sub": "em ventilação", "cor": "neg", "palavra": "se é treinado",
             "itens": [{"texto": "30 compressões e 2 ventilações", "palavra": "trinta"}]},
     "falas": [F(6, "Se você não é treinado em ventilação, faça só compressões, sem parar. Se é treinado, faça trinta compressões e duas ventilações.")]},
    {"tipo": "lista", "titulo": "QUANDO O DEA CHEGAR", "itens": [
        {"titulo": "Ligue e siga a voz do aparelho", "palavra": "siga", "cor": "verde"},
        {"titulo": "Ninguém toca na vítima no choque", "palavra": "ninguém", "cor": "pos"},
        {"titulo": "Revezem a cada 2 minutos", "texto": "até a equipe médica assumir", "palavra": "revezem", "cor": "am"}],
     "falas": [F(7, "Quando o DEA chegar, ligue e siga as instruções faladas pelo aparelho. Ninguém toca na vítima durante o choque. E revezem a cada dois minutos, até a equipe médica assumir.")]},
    {"tipo": "alerta", "titulo": "ISTO É SÓ UMA NOÇÃO", "texto": "RCP se aprende com treino prático em manequim. Faça um curso presencial e repita o treino.",
     "destaque": "treino prático",
     "falas": [F(8, "Atenção: esta aula é só uma noção. A RCP se aprende com treino prático em manequim. Faça um curso presencial, e repita o treinamento de tempos em tempos.")]},
    {"tipo": "fim", "frases": [
        {"texto": "Não responde e não respira: comece", "palavra": "não respira"},
        {"texto": "Forte e rápido: 100 a 120 por minuto", "palavra": "forte"},
        {"texto": "Use o DEA assim que chegar", "destaque": "DEA", "palavra": "use o DEA"}],
     "falas": [F(9, "Resumindo: não responde e não respira, comece. Forte e rápido, de cem a cento e vinte por minuto. E use o DEA assim que chegar."),
               fim_teste(10)]},
]

N_AULA = {"1-1": 1, "1-2": 2, "1-3": 3, "2-1": 4, "2-2": 5, "2-3": 6, "3-1": 7, "3-2": 8}

if __name__ == "__main__":
    for aula, cenas in AULAS.items():
        aid = f"seg-{aula}"
        r = {"id": aid, "curso": CURSO, "curso_nome": NOME, "aula": aula,
             "kicker": f"SEGURANÇA · AULA {N_AULA[aula]}", "cenas": cenas}
        with open(os.path.join(BASE, "roteiros", f"{aid}.json"), "w", encoding="utf-8") as f:
            json.dump(r, f, ensure_ascii=False, indent=1)
        n = sum(len(c["falas"]) for c in cenas)
        pal = sum(len(x["fala"].split()) for c in cenas for x in c["falas"])
        print(aid, len(cenas), "cenas,", n, "falas, ~", round(pal / 2.55 / 0.92 + n * 1.0), "s")
