"""Monta o vídeo da aula 1-1 (estilo Prancheta técnica) a partir de roteiro.json.

Gera: assets/narracao.wav (falas + respiros), index.html e compositions/*.html.
Uso: python3 build.py
"""
import json, os, subprocess, math

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
R = {c["id"]: c for c in json.load(open("roteiro.json", encoding="utf-8"))}
VOZ = "assets/voz-vs-ritmo"   # narração do VoiceStudio (perfil "Professora Rota Industrial"); antes: assets/voz (Kokoro)
for _id, _c in R.items():  # duração real de cada fala, medida no arquivo
    _c["dur"] = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                      f"{VOZ}/{_id}.wav"], capture_output=True, text=True).stdout.strip())
PRE, POS = 0.35, 0.65           # respiro antes e depois de cada fala
FIM_EXTRA = 1.8                 # segura o último quadro

# cenas visuais (composições) e as falas que cada uma cobre
CENAS = [
    ("gancho", ["s01"]), ("titulo", ["s02"]), ("atomo", ["s03", "s04", "s05"]),
    ("cobre", ["s06", "s07", "s08"]), ("cano", ["s09", "s10"]), ("carga", ["s11", "s12"]),
    ("trabalho", ["s13"]), ("resumo", ["s14", "s15"]),
]

# ---------------------------------------------------------------- tempos
inicio_fala = {}     # tempo absoluto em que cada fala começa
inicio_cena, dur_cena = {}, {}
t = 0.0
for nome, falas in CENAS:
    inicio_cena[nome] = round(t, 3)
    for f in falas:
        inicio_fala[f] = t + PRE
        t += PRE + R[f]["dur"] + POS
    dur_cena[nome] = round(t - inicio_cena[nome], 3)
dur_cena["resumo"] = round(dur_cena["resumo"] + FIM_EXTRA, 3)
TOTAL = round(t + FIM_EXTRA, 3)


def pista(cena, fala, trecho, depois=0.0):
    """tempo local (na cena) em que a palavra/trecho é dito, estimado pela posição no texto"""
    txt = R[fala]["fala"]
    i = txt.lower().find(trecho.lower())
    assert i >= 0, (fala, trecho)
    frac = i / len(txt)
    return round(inicio_fala[fala] - inicio_cena[cena] + R[fala]["dur"] * frac + depois, 2)


# ---------------------------------------------------------------- narração única
def narracao():
    partes, filt = [], []
    for nome, falas in CENAS:
        for f in falas:
            partes.append(f"{VOZ}/{f}.wav")
    cmd = ["ffmpeg", "-loglevel", "error", "-y"]
    for p in partes:
        cmd += ["-i", p]
    # cada fala ganha silêncio antes e depois; tudo em 24 kHz mono
    for i, _ in enumerate(partes):
        filt.append(f"[{i}:a]aresample=24000,adelay={int(PRE*1000)},apad=pad_dur={POS}[a{i}]")
    filt.append("".join(f"[a{i}]" for i in range(len(partes))) + f"concat=n={len(partes)}:v=0:a=1,apad=pad_dur={FIM_EXTRA},loudnorm=I=-16:TP=-1.5:LRA=11[out]")
    cmd += ["-filter_complex", ";".join(filt), "-map", "[out]", "-ar", "48000", "assets/narracao.wav"]
    subprocess.run(cmd, check=True)


# ---------------------------------------------------------------- estilo comum das cenas
CSS = """
#root { position: absolute; inset: 0; font-family: 'Inter', sans-serif; color: #e9eef5; }
#root svg { position: absolute; inset: 0; width: 1920px; height: 1080px; overflow: visible; }
.tr { fill: none; stroke-linecap: round; stroke-linejoin: round; }
.tr:not([stroke]) { stroke: #e9eef5; } .tr:not([stroke-width]) { stroke-width: 6; }
.tt { font-family: 'Oswald', sans-serif; font-weight: 700; letter-spacing: 1px; }
.tx { font-family: 'Inter', sans-serif; font-weight: 600; }
.am { fill: #f5b300; } .am-s { stroke: #f5b300; }
.pos { fill: #ef6b5b; } .neg { fill: #5aa9ff; } .neu { fill: #8d9bb0; }
"""

JS_COMUM = """
const D = (sel, t, dur) => tl.fromTo(sel, { strokeDashoffset: 110 }, { strokeDashoffset: 0, duration: dur || 0.8, ease: "power2.inOut" }, t);
const T = (sel, t) => tl.fromTo(sel, { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.2, ease: "power2.out", stagger: 0.08 }, t);
const S = (sel, t) => tl.fromTo(sel, { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.6)", stagger: 0.06 }, t);
const OUT = (sel, t) => tl.to(sel, { opacity: 0, filter: "blur(8px)", duration: 0.22, ease: "power2.in" }, t);
"""


def dr(d, extra="", cls=""):
    """caminho desenhável (draw-on)"""
    return f'<path class="tr dw {cls}" pathLength="100" stroke-dasharray="100 120" stroke-dashoffset="110" d="{d}" {extra}/>'


def cena(nome, corpo_svg, js):
    dur = dur_cena[nome]
    html = f"""<template>
  <style>{CSS}</style>
  <div id="root" data-composition-id="{nome}" data-width="1920" data-height="1080">
    <div id="{nome}-palco" style="position:absolute;inset:0">
      <svg viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg" fill="#e9eef5">{corpo_svg}</svg>
    </div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      {JS_COMUM}
      {js}
      {'' if nome == 'resumo' else f'OUT("#{nome}-palco", {dur - 0.24:.2f});'}
      window.__timelines["{nome}"] = tl;
    }})();
  </script>
</template>
"""
    os.makedirs("compositions", exist_ok=True)
    open(f"compositions/{nome}.html", "w", encoding="utf-8").write(html)


# ================================================================ CENAS
# 1. gancho: interruptor liga a lâmpada
P = lambda fala, tr, d=0.0: pista("gancho", fala, tr, d)
raios = "".join(dr(f"M {1350+math.cos(math.radians(a))*190:.0f} {400+math.sin(math.radians(a))*190:.0f} L {1350+math.cos(math.radians(a))*250:.0f} {400+math.sin(math.radians(a))*250:.0f}", f'stroke="#f5b300"', "raio") for a in range(-160, 1, 32))
svg = f"""
  <rect x="250" y="250" width="300" height="440" rx="26" class="tr" id="g-espelho" style="stroke-dasharray:none" opacity="0"/>
  <g id="g-tecla"><rect x="330" y="330" width="140" height="280" rx="16" class="tr"/><line x1="350" y1="470" x2="450" y2="470" class="tr" stroke-width="4"/></g>
  {dr("M 550 470 C 760 470 820 640 1000 640 S 1240 640 1300 560", 'id="g-fio" stroke="#c8773a" stroke-width="10"')}
  <circle cx="1350" cy="400" r="150" class="tr" id="g-bulbo"/>
  <circle cx="1350" cy="400" r="146" id="g-luz" fill="#f5b300" opacity="0"/>
  <rect x="1290" y="545" width="120" height="70" rx="10" class="tr" id="g-rosca"/>
  {raios}
  <text x="960" y="900" text-anchor="middle" class="tt" font-size="112" id="g-perg">O QUE ANDA DENTRO DO <tspan class="am">FIO</tspan>?</text>
"""
js = f"""
T("#g-espelho", 0.1); T("#g-tecla", 0.15); T("#g-bulbo", 0.3); T("#g-rosca", 0.35);
tl.fromTo("#g-tecla", {{ y: 0 }}, {{ y: -40, duration: 0.18, ease: "power3.out" }}, {P('s01', 'liga')});
D("#g-fio", {P('s01', 'liga', 0.1)}, 0.7);
tl.fromTo("#g-luz", {{ opacity: 0 }}, {{ opacity: 0.85, duration: 0.25, ease: "power2.out" }}, {P('s01', 'acende')});
D(".raio", {P('s01', 'acende', 0.05)}, 0.4);
T("#g-perg", {P('s01', 'o que é')});
"""
cena("gancho", svg, js)

# 2. título + lupa no fio
P = lambda fala, tr, d=0.0: pista("titulo", fala, tr, d)
svg = f"""
  <text x="160" y="200" class="tx" font-size="44" fill="#f5b300" id="t-aula">FUNDAMENTOS · AULA 1</text>
  <text x="160" y="370" class="tt" font-size="120" id="t-l1">ÁTOMO, ELÉTRONS</text>
  <text x="160" y="500" class="tt" font-size="120" id="t-l2">E CARGA ELÉTRICA</text>
  {dr("M 120 860 L 1800 860", 'id="t-fio" stroke="#c8773a" stroke-width="40"')}
  <circle cx="1420" cy="760" r="170" class="tr" id="t-lupa" stroke-width="10"/>
  <line x1="1540" y1="880" x2="1680" y2="1010" class="tr" stroke-width="22" id="t-cabo"/>
  <g id="t-atomo">
    <ellipse cx="1420" cy="760" rx="120" ry="48" class="tr" stroke-width="4"/>
    <ellipse cx="1420" cy="760" rx="120" ry="48" class="tr" stroke-width="4" transform="rotate(60 1420 760)"/>
    <ellipse cx="1420" cy="760" rx="120" ry="48" class="tr" stroke-width="4" transform="rotate(-60 1420 760)"/>
    <circle cx="1420" cy="760" r="22" class="pos"/>
  </g>
"""
js = f"""
T("#t-aula", 0.1); T("#t-l1", 0.25); T("#t-l2", 0.4);
D("#t-fio", {P('s02', 'descer')}, 0.7);
S("#t-lupa", {P('s02', 'menor parte')}); S("#t-cabo", {P('s02', 'menor parte', 0.1)});
S("#t-atomo", {P('s02', 'o átomo')});
"""
cena("titulo", svg, js)

# 3. átomo: núcleo, elétrons e tabela
P = lambda fala, tr, d=0.0: pista("atomo", fala, tr, d)
CX, CY = 600, 560
nuc = [(0, 0, "pos"), (-44, -30, "neu"), (44, -28, "pos"), (-40, 36, "pos"), (40, 38, "neu"), (0, -62, "neu"), (2, 64, "pos")]
nucleo = "".join(f'<g class="nc {k}-n"><circle cx="{CX+x}" cy="{CY+y}" r="34" class="{k}"/>' + (f'<text x="{CX+x}" y="{CY+y+13}" text-anchor="middle" class="tt" font-size="38" fill="#0f1d30">+</text>' if k == "pos" else "") + "</g>" for x, y, k in nuc)
orbitas = "".join(dr(f"M {CX-420} {CY} a 420 150 0 1 0 840 0 a 420 150 0 1 0 -840 0", f'stroke-width="4" transform="rotate({a} {CX} {CY})"', "orb") for a in (0, 60, -60))
eletrons = "".join(f'<g class="el" id="el{i}"><circle r="26" class="neg"/><text y="12" text-anchor="middle" class="tt" font-size="44" fill="#0f1d30">−</text></g>' for i in range(3))
rotulos = """
  <g id="a-r1"><line x1="680" y1="470" x2="1080" y2="300" class="tr" stroke-width="3"/><text x="1100" y="312" class="tt" font-size="64">NÚCLEO</text></g>
  <g id="a-r2"><text x="1100" y="440" class="tx" font-size="48"><tspan class="pos">PRÓTONS</tspan> · carga positiva (+)</text></g>
  <g id="a-r3"><text x="1100" y="530" class="tx" font-size="48"><tspan class="neu">NÊUTRONS</tspan> · sem carga (0)</text></g>
  <g id="a-r4"><text x="1100" y="680" class="tx" font-size="48"><tspan class="neg">ELÉTRONS</tspan> · carga negativa (−)</text></g>
"""
tabela = """
  <g id="a-tab">
  <g id="a-t1"><circle cx="1150" cy="360" r="40" class="pos"/><text x="1150" y="375" text-anchor="middle" class="tt" font-size="48" fill="#0f1d30">+</text><text x="1230" y="378" class="tt" font-size="64">PRÓTON <tspan class="tx" font-size="44" fill="#9fb0c4">· positivo</tspan></text></g>
  <g id="a-t2"><circle cx="1150" cy="540" r="40" class="neu"/><text x="1150" y="555" text-anchor="middle" class="tt" font-size="44" fill="#0f1d30">0</text><text x="1230" y="558" class="tt" font-size="64">NÊUTRON <tspan class="tx" font-size="44" fill="#9fb0c4">· neutro</tspan></text></g>
  <g id="a-t3"><circle cx="1150" cy="720" r="40" class="neg"/><text x="1150" y="735" text-anchor="middle" class="tt" font-size="56" fill="#0f1d30">−</text><text x="1230" y="738" class="tt" font-size="64">ELÉTRON <tspan class="tx" font-size="44" fill="#9fb0c4">· negativo</tspan></text></g>
  </g>
"""
svg = orbitas + nucleo + eletrons + rotulos + tabela
t_orb = P('s04', 'ao redor')
t_el = P('s04', 'elétrons')
js = f"""
S(".nc", 0.15);
T("#a-r1", {P('s03', 'núcleo')});
T("#a-r2", {P('s03', 'prótons')});
tl.fromTo(".pos-n circle", {{ stroke: "#f5b300", strokeWidth: 0 }}, {{ strokeWidth: 8, duration: 0.2, yoyo: true, repeat: 1 }}, {P('s03', 'prótons')});
T("#a-r3", {P('s03', 'nêutrons')});
tl.fromTo(".neu-n circle", {{ stroke: "#f5b300", strokeWidth: 0 }}, {{ strokeWidth: 8, duration: 0.2, yoyo: true, repeat: 1 }}, {P('s03', 'nêutrons')});
D(".orb", {t_orb}, 0.9);
// elétrons girando nas órbitas (posição calculada pelo tempo: determinístico)
const els = [0, 1, 2].map((i) => document.querySelector("#el" + i));
const ang = [0, 60, -60].map((a) => a * Math.PI / 180);
const pos = (p) => els.forEach((e, i) => {{
  const th = p * Math.PI * 2 * (1.2 + i * 0.15) + i * 2.1;
  const x = 420 * Math.cos(th), y = 150 * Math.sin(th);
  e.setAttribute("transform", "translate(" + ({CX} + x * Math.cos(ang[i]) - y * Math.sin(ang[i])).toFixed(1) + "," + ({CY} + x * Math.sin(ang[i]) + y * Math.cos(ang[i])).toFixed(1) + ")");
}});
pos(0);
const pr = {{ p: 0 }};
tl.fromTo(pr, {{ p: 0 }}, {{ p: 1, duration: {dur_cena['atomo'] - t_el:.2f}, ease: "none", onUpdate: () => pos(pr.p) }}, {t_el});
S(".el", {t_el});
T("#a-r4", {P('s04', 'carga negativa')});
OUT("#a-r1, #a-r2, #a-r3, #a-r4", {P('s05', 'então', -0.1)});
T("#a-t1", {P('s05', 'próton')}); T("#a-t2", {P('s05', 'nêutron')}); T("#a-t3", {P('s05', 'elétron')});
"""
cena("atomo", svg, js)

# 4. cobre: elétrons livres, tensão, corrente
P = lambda fala, tr, d=0.0: pista("cobre", fala, tr, d)
atomos = ""
for r_ in range(3):
    for c_ in range(6):
        x, y = 330 + c_ * 250, 420 + r_ * 150
        atomos += f'<g class="cu"><circle cx="{x}" cy="{y}" r="26" fill="#c8773a"/>{dr(f"M {x-62} {y} a 62 62 0 1 0 124 0 a 62 62 0 1 0 -124 0", 'stroke-width="3" stroke="#c8773a" opacity="0.8"', "camada")}</g>'
N = 22
livres = "".join(f'<g class="lv" id="lv{i}"><circle r="15" class="neg"/></g>' for i in range(N))
svg = f"""
  <rect x="150" y="320" width="1620" height="500" rx="250" class="tr" stroke="#c8773a" stroke-width="8" id="c-fio" opacity="0"/>
  {atomos}{livres}
  <text x="960" y="230" text-anchor="middle" class="tt" font-size="96" id="c-livres"><tspan class="neg">ELÉTRONS LIVRES</tspan></text>
  <g id="c-menos"><circle cx="80" cy="570" r="56" class="neg"/><text x="80" y="590" text-anchor="middle" class="tt" font-size="72" fill="#0f1d30">−</text></g>
  <g id="c-mais"><circle cx="1840" cy="570" r="56" class="pos"/><text x="1840" y="594" text-anchor="middle" class="tt" font-size="72" fill="#0f1d30">+</text></g>
  <text x="960" y="935" text-anchor="middle" class="tx" font-size="46" id="c-tensao"><tspan class="am">TENSÃO</tspan> aplicada nas pontas do fio</text>
  {dr("M 700 1000 L 1220 1000", 'id="c-seta" stroke="#f5b300" stroke-width="8"')}
  {dr("M 1190 975 L 1225 1000 L 1190 1025", 'id="c-seta2" stroke="#f5b300" stroke-width="8"')}
  <rect x="300" y="140" width="1320" height="130" rx="18" fill="#0f1d30" id="c-fundo-corr" opacity="0"/>
  <text x="960" y="232" text-anchor="middle" class="tt" font-size="104" id="c-corr">= <tspan class="am">CORRENTE ELÉTRICA</tspan></text>
"""
t_ord = P('s07', 'andar')
js = f"""
T("#c-fio", 0.05); S(".cu", 0.15);
D(".camada", {P('s06', 'última camada')}, 0.6);
tl.fromTo(".camada", {{ stroke: "#c8773a" }}, {{ stroke: "#f5b300", duration: 0.3 }}, {P('s06', 'fracamente')});
// elétrons livres: andam ao acaso e depois em ordem (peso w de 0 a 1)
const lv = Array.from({{ length: {N} }}, (_, i) => document.querySelector("#lv" + i));
const seed = (i, k) => {{ const s = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453; return s - Math.floor(s); }};
const st = {{ t: 0, w: 0 }};
const desenha = () => lv.forEach((e, i) => {{
  const bx = 220 + seed(i, 1) * 1480, by = 380 + seed(i, 2) * 380;
  const jx = Math.sin(st.t * (1.6 + seed(i, 3) * 2) + i) * 70, jy = Math.cos(st.t * (1.3 + seed(i, 4) * 2) + i * 1.7) * 55;
  let x = bx + jx * (1 - st.w), y = by + jy * (1 - st.w) + Math.sin(st.t * 3 + i) * 6 * st.w;
  const dx = st.drift || 0;
  x = 200 + ((((x - 200 + dx) % 1520) + 1520) % 1520);
  e.setAttribute("transform", "translate(" + x.toFixed(1) + "," + y.toFixed(1) + ")");
}});
st.drift = 0; desenha();
S(".lv", {P('s06', 'pulam')});
tl.fromTo(st, {{ t: 0 }}, {{ t: {dur_cena['cobre']:.2f}, duration: {dur_cena['cobre']:.2f}, ease: "none", onUpdate: desenha }}, 0);
tl.fromTo(st, {{ w: 0 }}, {{ w: 1, duration: 0.8, ease: "power2.inOut", onUpdate: desenha }}, {t_ord});
tl.fromTo(st, {{ drift: 0 }}, {{ drift: {(dur_cena['cobre'] - t_ord) * 260:.0f}, duration: {dur_cena['cobre'] - t_ord:.2f}, ease: "none", onUpdate: desenha }}, {t_ord});
T("#c-livres", {P('s06', 'são os elétrons livres')});
OUT("#c-livres", {P('s07', 'quando', -0.1)});
S("#c-menos, #c-mais", {P('s07', 'tensão')}); T("#c-tensao", {P('s07', 'tensão')});
D("#c-seta", {P('s07', 'mesmo sentido')}, 0.5); D("#c-seta2", {P('s07', 'mesmo sentido', 0.4)}, 0.2);
T("#c-fundo-corr", {P('s08', 'esse movimento')}); T("#c-corr", {P('s08', 'corrente elétrica')});
"""
cena("cobre", svg, js)

# 5. cano d'água → fio
P = lambda fala, tr, d=0.0: pista("cano", fala, tr, d)
gotas = "".join(f'<circle class="gt" id="gt{i}" r="18" fill="#8fd0ff"/>' for i in range(16))
svg = f"""
  <rect x="180" y="380" width="1560" height="240" rx="20" fill="#5aa9ff" opacity="0" id="k-agua"/>
  <path d="M 180 380 L 1740 380 M 180 620 L 1740 620" class="tr" stroke-width="12" id="k-cano"/>
  {gotas}
  <g id="k-reg"><path d="M 945 380 L 945 262 L 975 262 L 975 380" class="tr"/><g id="k-vol"><circle cx="960" cy="190" r="74" class="tr" stroke="#f5b300" stroke-width="10"/>
    <path d="M 886 190 L 1034 190 M 960 116 L 960 264" class="tr" stroke="#f5b300" stroke-width="8"/><circle cx="960" cy="190" r="14" fill="#f5b300"/></g></g>
  <text x="1070" y="214" class="tt" font-size="72" id="k-t1">REGISTRO</text>
  <text x="180" y="760" class="tx" font-size="50" id="k-t2">ÁGUA <tspan fill="#9fb0c4">→</tspan> <tspan class="neg">ELÉTRONS LIVRES</tspan></text>
  <text x="180" y="850" class="tx" font-size="50" id="k-t3">PRESSÃO <tspan fill="#9fb0c4">→</tspan> <tspan class="am">TENSÃO</tspan></text>
"""
t_abre = P('s09', 'abrir o registro')
js = f"""
T("#k-cano", 0.05); tl.fromTo("#k-agua", {{ opacity: 0 }}, {{ opacity: 0.28, duration: 0.5 }}, {P('s09', 'cheio de água')});
S(".gt", {P('s09', 'já está')}); T("#k-reg", {P('s09', 'registro', -0.4)}); T("#k-t1", {P('s09', 'registro', -0.2)});
tl.fromTo("#k-vol", {{ rotation: 0, svgOrigin: "960 190" }}, {{ rotation: 270, svgOrigin: "960 190", duration: 1.0, ease: "power2.inOut" }}, {t_abre});
const gt = Array.from({{ length: 16 }}, (_, i) => document.querySelector("#gt" + i));
const g = {{ d: 0 }};
const anda = () => gt.forEach((e, i) => {{
  const x = 200 + (((i * 97) % 1520) + g.d) % 1520, y = 430 + ((i * 53) % 140);
  e.setAttribute("cx", x.toFixed(1)); e.setAttribute("cy", y);
}});
anda();
tl.fromTo(g, {{ d: 0 }}, {{ d: {(dur_cena['cano'] - t_abre) * 300:.0f}, duration: {dur_cena['cano'] - t_abre:.2f}, ease: "power1.in", onUpdate: anda }}, {t_abre + 0.3});
tl.to("#k-cano", {{ stroke: "#c8773a", duration: 0.5 }}, {P('s10', 'no fio')});
tl.to(".gt", {{ attr: {{ fill: "#5aa9ff" }}, duration: 0.5 }}, {P('s10', 'elétrons')});
tl.to("#k-agua", {{ opacity: 0.08, duration: 0.5 }}, {P('s10', 'elétrons')});
T("#k-t2", {P('s10', 'elétrons já')}); T("#k-t3", {P('s10', 'a tensão')});
"""
cena("cano", svg, js)

# 6. carga: ganhou/perdeu, atração/repulsão
P = lambda fala, tr, d=0.0: pista("carga", fala, tr, d)
def sinais(cx, cy, s, cls, n=6):
    out = ""
    for i in range(n):
        a = i * 2 * math.pi / n
        out += f'<text x="{cx+math.cos(a)*105:.0f}" y="{cy+math.sin(a)*105+30:.0f}" text-anchor="middle" class="tt {cls} sn-{cls}" font-size="96">{s}</text>'
    return out
def par(y, s1, s2, atrai, cls1, cls2):
    a, b = 640, 860   # centros das duas cargas
    if atrai:   # setas de fora para dentro, apontando para a outra carga
        seta = f'M {a-170} {y} L {a-80} {y} M {a-104} {y-22} L {a-78} {y} L {a-104} {y+22} M {b+170} {y} L {b+80} {y} M {b+104} {y-22} L {b+78} {y} L {b+104} {y+22}'
    else:       # setas saindo para fora
        seta = f'M {a-80} {y} L {a-170} {y} M {a-146} {y-22} L {a-172} {y} L {a-146} {y+22} M {b+80} {y} L {b+170} {y} M {b+146} {y-22} L {b+172} {y} L {b+146} {y+22}'
    return (f'<circle cx="{a}" cy="{y}" r="62" class="{cls1}"/><text x="{a}" y="{y+26}" text-anchor="middle" class="tt" font-size="80" fill="#0f1d30">{s1}</text>'
            f'<circle cx="{b}" cy="{y}" r="62" class="{cls2}"/><text x="{b}" y="{y+26}" text-anchor="middle" class="tt" font-size="80" fill="#0f1d30">{s2}</text>'
            f'<path d="{seta}" class="tr" stroke="#f5b300" stroke-width="9"/>')
svg = f"""
  <g id="q-a"><circle cx="560" cy="500" r="190" class="tr"/>{sinais(560, 500, "−", "neg")}
    <text x="560" y="800" text-anchor="middle" class="tx" font-size="46">GANHOU elétrons</text>
    <text x="560" y="880" text-anchor="middle" class="tt neg" font-size="80">NEGATIVO</text></g>
  <g id="q-b"><circle cx="1360" cy="500" r="190" class="tr"/>{sinais(1360, 500, "+", "pos")}
    <text x="1360" y="800" text-anchor="middle" class="tx" font-size="46">PERDEU elétrons</text>
    <text x="1360" y="880" text-anchor="middle" class="tt pos" font-size="80">POSITIVO</text></g>
  <g id="q-p1">{par(280, "+", "+", False, "pos", "pos")}<text x="1120" y="306" class="tt" font-size="76">SE REPELEM</text></g>
  <g id="q-p2">{par(490, "−", "−", False, "neg", "neg")}<text x="1120" y="516" class="tt" font-size="76">SE REPELEM</text></g>
  <g id="q-p3">{par(700, "+", "−", True, "pos", "neg")}<text x="1120" y="726" class="tt am" font-size="76">SE ATRAEM</text></g>
  <text x="960" y="930" text-anchor="middle" class="tx" font-size="50" id="q-c">Unidade de carga: <tspan class="am" font-weight="800">COULOMB (C)</tspan></text>
"""
js = f"""
T("#q-a circle", {P('s11', 'um corpo')}); T("#q-b circle", {P('s11', 'um corpo', 0.15)});
tl.fromTo(".sn-neg", {{ opacity: 0, x: -260, y: -120 }}, {{ opacity: 1, x: 0, y: 0, duration: 0.5, ease: "power3.out", stagger: 0.28 }}, {P('s11', 'ganha')});
T("#q-a text:not(.sn-neg)", {P('s11', 'carga negativa', -0.2)});
tl.fromTo(".sn-pos", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, stagger: 0.18 }}, {P('s11', 'perde', -0.3)});
T("#q-b text:not(.sn-pos)", {P('s11', 'carga positiva', -0.2)});
OUT("#q-a, #q-b", {P('s12', 'cargas iguais', -0.25)});
T("#q-p1", {P('s12', 'iguais')}); T("#q-p2", {P('s12', 'se repelem', 0.2)}); T("#q-p3", {P('s12', 'diferentes')});
T("#q-c", {P('s12', 'medida')});
"""
cena("carga", svg, js)

# 7. trabalho: cabo de cobre e pulseira antiestática
P = lambda fala, tr, d=0.0: pista("trabalho", fala, tr, d)
fios = "".join(f'<circle cx="{480+math.cos(a)*r:.0f}" cy="{520+math.sin(a)*r:.0f}" r="26" fill="#c8773a"/>' for r, n in ((0, 1), (58, 6), (116, 12)) for a in [k * 2 * math.pi / n for k in range(n)])
svg = f"""
  <g id="w-cabo"><circle cx="480" cy="520" r="210" class="tr" stroke-width="10"/><circle cx="480" cy="520" r="150" class="tr" stroke-width="4" opacity="0.6"/>{fios}
    <text x="480" y="830" text-anchor="middle" class="tt" font-size="64">CABOS DE <tspan fill="#c8773a">COBRE</tspan></text>
    <text x="480" y="900" text-anchor="middle" class="tx" font-size="42" fill="#9fb0c4">muitos elétrons livres</text></g>
  <g id="w-placa"><rect x="1080" y="300" width="560" height="360" rx="14" class="tr" stroke="#4cc283"/>
    <rect x="1150" y="370" width="140" height="100" class="tr" stroke-width="4"/><rect x="1340" y="370" width="220" height="100" class="tr" stroke-width="4"/>
    <path d="M 1130 560 L 1590 560 M 1130 600 L 1450 600" class="tr" stroke="#4cc283" stroke-width="4"/></g>
  <g id="w-pulseira"><ellipse cx="1360" cy="790" rx="150" ry="60" class="tr" stroke="#f5b300" stroke-width="12"/>
    <path d="M 1500 780 C 1640 760 1700 640 1660 560" class="tr" stroke-width="5"/><circle cx="1660" cy="548" r="16" class="am"/></g>
  <text x="1360" y="950" text-anchor="middle" class="tt" font-size="56" id="w-txt">PULSEIRA ANTIESTÁTICA</text>
"""
js = f"""
T("#w-cabo", {P('s13', 'cabos')});
T("#w-placa", {P('s13', 'placas', -0.6)}); T("#w-pulseira", {P('s13', 'pulseira')}); T("#w-txt", {P('s13', 'antiestática')});
"""
cena("trabalho", svg, js)

# 8. resumo + teste
P = lambda fala, tr, d=0.0: pista("resumo", fala, tr, d)
def caixa(x, txt, cls, id_):
    return f'<g id="{id_}"><rect x="{x}" y="420" width="520" height="200" rx="20" class="tr" stroke-width="6"/><text x="{x+260}" y="545" text-anchor="middle" class="tt {cls}" font-size="62">{txt}</text></g>'
svg = f"""
  <text x="960" y="250" text-anchor="middle" class="tt" font-size="72" id="r-tit" fill="#9fb0c4">RESUMINDO</text>
  {caixa(80, "TENSÃO", "am", "r-1")}
  {dr("M 616 520 L 684 520 M 660 496 L 686 520 L 660 544", 'id="r-s1" stroke="#9fb0c4" stroke-width="8"')}
  {caixa(700, "ELÉTRONS LIVRES", "neg", "r-2")}
  {dr("M 1236 520 L 1304 520 M 1280 496 L 1306 520 L 1280 544", 'id="r-s2" stroke="#9fb0c4" stroke-width="8"')}
  {caixa(1320, "CORRENTE", "", "r-3")}
  <rect x="460" y="760" width="1000" height="150" rx="75" fill="#f5b300" id="r-cta"/>
  <text x="960" y="860" text-anchor="middle" class="tt" font-size="72" fill="#0f1d30" id="r-ctat">FAÇA O TESTE RÁPIDO ↓</text>
  <text x="960" y="1000" text-anchor="middle" class="tx" font-size="34" fill="#9fb0c4" id="r-marca">Rota Industrial · Fundamentos de Eletricidade · Aula 1</text>
"""
js = f"""
T("#r-tit", 0.15);
T("#r-1", {P('s14', 'tensão')}); D("#r-s1", {P('s14', 'empurra')}, 0.4);
T("#r-2", {P('s14', 'elétrons livres')}); D("#r-s2", {P('s14', 'esse movimento')}, 0.4);
T("#r-3", {P('s14', 'corrente')});
S("#r-cta", {P('s15', 'faça')}); T("#r-ctat", {P('s15', 'faça', 0.1)}); T("#r-marca", {P('s15', 'até a próxima')});
"""
cena("resumo", svg, js)

# ---------------------------------------------------------------- composição raiz
hosts = "\n".join(
    f'      <div id="{n}" class="clip" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{inicio_cena[n]}" data-duration="{dur_cena[n]}" data-track-index="{i+1}" data-track-kind="graphics" data-width="1920" data-height="1080"></div>'
    for i, (n, _) in enumerate(CENAS))
index = f"""<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #0f1d30; }}
      #grade {{ position: absolute; inset: 0;
        background:
          linear-gradient(rgba(255,255,255,.09) 2px, transparent 2px) 0 0 / 240px 240px,
          linear-gradient(90deg, rgba(255,255,255,.09) 2px, transparent 2px) 0 0 / 240px 240px,
          linear-gradient(rgba(255,255,255,.045) 1px, transparent 1px) 0 0 / 48px 48px,
          linear-gradient(90deg, rgba(255,255,255,.045) 1px, transparent 1px) 0 0 / 48px 48px,
          #0f1d30; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1920" data-height="1080">
      <div id="grade"></div>
{hosts}
      <audio id="narracao" class="clip" src="assets/narracao.wav" data-start="0" data-duration="{TOTAL}" data-track-index="20" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
open("index.html", "w", encoding="utf-8").write(index)
narracao()
print("total", TOTAL, "s;", {n: (inicio_cena[n], dur_cena[n]) for n, _ in CENAS})
