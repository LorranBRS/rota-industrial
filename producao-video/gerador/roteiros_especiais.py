"""Gera os roteiros (producao-video/roteiros/*.json) das Aulas especiais.

Uso: python3 roteiros_especiais.py
"""
import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def F(i, fala, tts=None):
    f = {"id": f"s{i:02d}", "fala": fala}
    if tts:
        f["tts"] = tts
    return f


ROTEIROS = {}

# ------------------------------------------------------------------ Ventilador de teto
ROTEIROS["vent-1-1"] = {
    "curso": "ventilador-teto", "curso_nome": "Ventilador de Teto", "aula": "1-1", "kicker": "AULA ESPECIAL",
    "cenas": [
        {"tipo": "pergunta", "texto": "PARECE FÁCIL. ATÉ O VENTILADOR BALANÇAR.", "destaque": "BALANÇAR", "tam": 110,
         "fundo": {"arquivo": "vent-abertura.mp4", "escurecer": 0.55},
         "falas": [F(1, "Instalar ventilador de teto parece fácil. Até ele balançar, zumbir, ou o disjuntor desarmar.")]},
        {"tipo": "titulo", "linhas": ["VENTILADOR", "DE TETO"], "destaque": "VENTILADOR",
         "fundo": {"arquivo": "vent-capa.jpg", "escurecer": 0.72},
         "sub": {"texto": "Identificação, ligação e instalação", "palavra": "identificar"},
         "falas": [F(2, "Nesta aula especial, você vai aprender a identificar os fios do motor, ligar o controle de parede e instalar com segurança.")]},
        {"tipo": "alerta", "titulo": "CONFIRA A TENSÃO", "texto": "Ventilador de 127 V ligado em 220 V queima o motor.", "destaque": "queima o motor",
         "apoio": {"texto": "Está na etiqueta do ventilador. Compare com a tensão do ponto.", "palavra": "etiqueta"},
         "falas": [F(3, "Antes de tudo, confira na etiqueta a tensão do ventilador. Um ventilador de cento e vinte e sete volts ligado em duzentos e vinte queima o motor.")]},
        {"tipo": "lista", "titulo": "DENTRO DO MOTOR", "itens": [
            {"titulo": "Bobina principal", "texto": "de trabalho: recebe a tensão da rede", "palavra": "principal", "cor": "neg"},
            {"titulo": "Bobina auxiliar", "texto": "de partida: em série com o capacitor", "palavra": "auxiliar", "cor": "am"},
            {"titulo": "Comum", "texto": "o ponto onde as duas se encontram", "palavra": "comum", "fala": "s05", "cor": "verde"}],
         "falas": [F(4, "O motor do ventilador tem duas bobinas. A principal, de trabalho, recebe a tensão da rede. A auxiliar, de partida, fica em série com o capacitor, que faz o motor girar."),
                   F(5, "As duas se encontram num ponto: o comum. Por isso o motor tem três fios.")]},
        {"tipo": "foto", "fundo": {"arquivo": "vent-multimetro.jpg"},
         "legenda": {"texto": "Sem manual? Meça as bobinas com o multímetro", "destaque": "multímetro", "palavra": "multímetro"},
         "falas": [F(6, "As cores dos fios mudam de marca para marca. Se o manual sumiu, use o multímetro em ohms, com tudo desligado, e meça os três pares de fios.")]},
        {"tipo": "diagrama", "svg": "vent-identificacao", "titulo": "QUAL FIO É O COMUM?",
         "partes": [{"ate": 0.55}, {"ate": 1, "palavra": "fio que fica fora"}],
         "falas": [F(7, "A maior leitura é entre principal e auxiliar, as duas em série. O fio que fica fora dela é o comum. E, a partir do comum, a menor resistência costuma ser a principal.")]},
        {"tipo": "lista", "titulo": "O CAPACITOR", "fundo": {"arquivo": "vent-controle-capacitor.jpg", "escurecer": 0.86}, "itens": [
            {"titulo": "Na troca: mesmo valor em µF", "texto": "e tensão igual ou maior", "palavra": "mesmo valor", "cor": "am"},
            {"titulo": "Menos µF, giro mais lento", "texto": "é assim que muitos controles mudam a velocidade", "palavra": "menor capacitância", "cor": "neg"},
            {"titulo": "Reversão: inverte a auxiliar", "texto": "só com o ventilador parado", "palavra": "reversão", "cor": "pos"}],
         "falas": [F(8, "Na troca do capacitor, use o mesmo valor em microfarad. Muitos controles mudam a velocidade trocando o capacitor: menor capacitância, giro mais lento. E a reversão inverte a bobina auxiliar, sempre com o ventilador parado.")]},
        {"tipo": "diagrama", "svg": "vent-ligacao", "titulo": "LIGAÇÃO COM CONTROLE DE PAREDE",
         "partes": [{"ate": 0.55}, {"ate": 1, "palavra": "neutro", "fala": "s10"}],
         "falas": [F(9, "Na ligação, a fase vai para o controle de parede. Dele saem os retornos: um para a luz, e outro para o motor."),
                   F(10, "O neutro e o terra vão direto ao ventilador. E atenção: use o neutro do mesmo circuito, senão o DR desarma.")]},
        {"tipo": "diagrama", "svg": "vent-instalacao", "titulo": "FIXAÇÃO E ALTURA",
         "partes": [{"ate": 0.62}, {"ate": 1, "palavra": "deixe as pás"}],
         "falas": [F(11, "Na fixação, prenda na laje ou na estrutura, nunca só no forro de gesso ou PVC. E deixe as pás a dois metros e trinta ou mais do piso, conforme o manual.")]},
        {"tipo": "lista", "titulo": "PASSO A PASSO", "fundo": {"arquivo": "vent-instalacao.mp4", "escurecer": 0.84}, "itens": [
            {"titulo": "Desligue e teste a ausência de tensão", "palavra": "desligue", "cor": "pos"},
            {"titulo": "Fixe o suporte na laje", "palavra": "fixe", "cor": "am"},
            {"titulo": "Pendure e faça as ligações", "palavra": "pendure", "cor": "am"},
            {"titulo": "Instale o controle de parede", "palavra": "controle", "cor": "am"},
            {"titulo": "Aperte bem todas as pás", "palavra": "aperte", "fala": "s13", "cor": "am"},
            {"titulo": "Teste luz, velocidades e reversão", "palavra": "teste a luz", "fala": "s13", "cor": "verde"}],
         "falas": [F(12, "O passo a passo: desligue o disjuntor e teste a ausência de tensão. Fixe o suporte na laje. Pendure o ventilador e faça as ligações. Instale o controle de parede."),
                   F(13, "Depois, aperte bem todas as pás, religue, e teste a luz, todas as velocidades e a reversão.")]},
        {"tipo": "lista", "titulo": "SE DER PROBLEMA", "itens": [
            {"titulo": "Gira devagar ou só com empurrão", "texto": "capacitor fraco ou queimado", "palavra": "devagar", "marca": "!", "cor": "am"},
            {"titulo": "Balança muito", "texto": "reaperte as pás e faça o balanceamento", "palavra": "balança", "marca": "!", "cor": "am"},
            {"titulo": "O DR desarma", "texto": "neutro de outro circuito ou fuga", "palavra": "o DR", "marca": "!", "cor": "pos"}],
         "falas": [F(14, "Se der problema: gira devagar ou só com empurrão, é o capacitor. Balança muito, reaperte as pás e faça o balanceamento. Se o DR desarma, confira o neutro.")]},
        {"tipo": "fim", "frases": [
            {"texto": "Confira a tensão antes de ligar", "palavra": "tensão"},
            {"texto": "Sem manual: o multímetro acha o comum", "palavra": "multímetro"},
            {"texto": "Fixe na laje, nunca só no forro", "destaque": "nunca só no forro", "palavra": "laje"}],
         "falas": [F(15, "Resumindo: confira a tensão antes de ligar. Sem manual, o multímetro acha o comum. E fixe sempre na laje, nunca só no forro."),
                   F(16, "Agora, faça o teste rápido logo abaixo do vídeo.")]},
    ],
}

if __name__ == "__main__":
    for aid, r in ROTEIROS.items():
        r = {"id": aid, **r}
        with open(os.path.join(BASE, "roteiros", f"{aid}.json"), "w", encoding="utf-8") as f:
            json.dump(r, f, ensure_ascii=False, indent=1)
        n = sum(len(c["falas"]) for c in r["cenas"])
        pal = sum(len(x["fala"].split()) for c in r["cenas"] for x in c["falas"])
        print(aid, len(r["cenas"]), "cenas,", n, "falas, ~", round(pal / 2.55 / 0.92 + n * 1.0), "s")
