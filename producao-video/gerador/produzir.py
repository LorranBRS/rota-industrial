"""Gerador de vídeos das aulas — estilo "Prancheta técnica".

Cada aula é um roteiro em producao-video/roteiros/<id>.json:
  { "id": "fund-1-2", "curso": "fundamentos-eletricidade", "aula": "1-2", "kicker": "FUNDAMENTOS · AULA 2",
    "cenas": [ { "tipo": "titulo", "falas": [ {"id": "s01", "fala": "..."} ], ...parâmetros do tipo } ] }

Tipos de cena: titulo, pergunta, diagrama, lista, formula, comparacao, numero, alerta, fim, foto.
Qualquer cena aceita "fundo": {"arquivo": "x.jpg" (assets/img/fotos) ou "x.mp4" (producao-video/midia), "escurecer": 0..1}.
Cada elemento que deve aparecer junto com a fala tem "palavra": um trecho da fala (opcional "fala": id).

Uso:
  python3 produzir.py voz <id>        gera as falas no VoiceStudio (pula as que já existem)
  python3 produzir.py montar <id>     monta narração + cenas + index.html (precisa das falas)
  python3 produzir.py render <id>     check + render + copia para assets/videos + atualiza data/videos.js
  python3 produzir.py tudo <id>       as três etapas
  python3 produzir.py legendas <id>   (re)gera assets/videos/<id>.vtt a partir das falas (o render já faz isso)
"""
import json, math, os, re, shutil, subprocess, sys, time, html as H

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # producao-video/
SITE = os.path.dirname(BASE)                                                # raiz do site
VOICE_URL = "http://localhost:3900/v1/audio/speech"
VOICE_ID = "d86a7882"            # perfil "Professora Rota Industrial" no VoiceStudio
RITMO = 0.92                     # desacelera a fala (atempo), sem mudar o tom
PRE, POS, FIM_EXTRA = 0.35, 0.65, 1.8

AM, POSC, NEGC, NEU, COBRE, CINZA, TINTA = "#f5b300", "#ef6b5b", "#5aa9ff", "#8d9bb0", "#c8773a", "#9fb0c4", "#e9eef5"
CORES = {"am": AM, "pos": POSC, "neg": NEGC, "neu": NEU, "cobre": COBRE, "verde": "#4cc283", "cinza": CINZA, "branco": TINTA}


def sh(*cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)


def dur_wav(p):
    return float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p).stdout.strip())


def carregar(aid):
    r = json.load(open(os.path.join(BASE, "roteiros", f"{aid}.json"), encoding="utf-8"))
    r["dir"] = os.path.join(BASE, aid)
    return r


def falas(r):
    return [f for c in r["cenas"] for f in c["falas"]]


# =============================================================== VOZ
def voz(r):
    d = r["dir"]
    os.makedirs(f"{d}/assets/voz-vs", exist_ok=True)
    os.makedirs(f"{d}/assets/voz-vs-ritmo", exist_ok=True)
    for f in falas(r):
        bruto, final = f"{d}/assets/voz-vs/{f['id']}.wav", f"{d}/assets/voz-vs-ritmo/{f['id']}.wav"
        if not os.path.exists(bruto) or os.path.getsize(bruto) < 2000:
            t0 = time.time()
            txt = f.get("tts", f["fala"])
            req = json.dumps({"model": "tts-1", "voice": VOICE_ID, "input": txt, "response_format": "wav"})
            p = subprocess.run(["curl", "--fail-with-body", "-s", "-m", "900", VOICE_URL, "-H", "Content-Type: application/json",
                                "--data-binary", req, "-o", bruto], capture_output=True, text=True)
            ok = p.returncode == 0 and sh("file", bruto).stdout.find("WAVE") >= 0
            print(r["id"], f["id"], "ok" if ok else "ERRO", f"{time.time()-t0:.0f}s", flush=True)
            if not ok:
                os.remove(bruto)
                raise SystemExit(f"falha na voz {f['id']}: {p.stdout[:200]}")
        if not os.path.exists(final) or os.path.getmtime(final) < os.path.getmtime(bruto):
            sh("ffmpeg", "-loglevel", "error", "-y", "-i", bruto, "-af", f"atempo={RITMO}", final)


# =============================================================== MONTAGEM
CSS = f"""
#root {{ position: absolute; inset: 0; font-family: 'Inter', sans-serif; color: {TINTA}; }}
#root svg {{ position: absolute; inset: 0; width: 1920px; height: 1080px; overflow: visible; }}
.palco {{ position: absolute; inset: 0; }}
.tr {{ fill: none; stroke-linecap: round; stroke-linejoin: round; }}
.tr:not([stroke]) {{ stroke: {TINTA}; }} .tr:not([stroke-width]) {{ stroke-width: 6; }}
.tt {{ font-family: 'Oswald', sans-serif; font-weight: 700; letter-spacing: 1px; line-height: 1.05; }}
.tx {{ font-family: 'Inter', sans-serif; font-weight: 600; line-height: 1.3; }}
.am {{ color: {AM}; }} .pos {{ color: {POSC}; }} .neg {{ color: {NEGC}; }} .cobre {{ color: {COBRE}; }} .cz {{ color: {CINZA}; }} .verde {{ color: #4cc283; }}
.bloco {{ position: absolute; }}
.cartao {{ background: #ffffff; border-radius: 22px; padding: 26px; box-shadow: 0 0 0 6px rgba(255,255,255,.12); }}
.cartao img {{ display: block; width: 100%; height: 100%; object-fit: contain; }}
.linha {{ display: flex; align-items: center; gap: 30px; }}
.marca {{ flex: none; width: 74px; height: 74px; border-radius: 50%; display: grid; place-items: center; font-family: 'Oswald', sans-serif; font-weight: 700; font-size: 40px; color: #0f1d30; }}
.caixa {{ border: 5px solid {TINTA}; border-radius: 22px; padding: 26px 34px; }}
"""

JS = """
const D = (sel, t, dur) => tl.fromTo(sel, { strokeDashoffset: 110 }, { strokeDashoffset: 0, duration: dur || 0.8, ease: "power2.inOut" }, t);
const T = (sel, t) => tl.fromTo(sel, { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.22, ease: "power2.out", stagger: 0.08 }, t);
const S = (sel, t) => tl.fromTo(sel, { opacity: 0, scale: 0.7, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.5)", stagger: 0.06 }, t);
const L = (sel, t) => tl.fromTo(sel, { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.45, ease: "expo.out" }, t);
const OUT = (sel, t) => tl.to(sel, { opacity: 0, filter: "blur(8px)", duration: 0.22, ease: "power2.in" }, t);
"""


def esc(s):
    return H.escape(str(s), quote=True)


def realce(txt, destaque, cls="am"):
    """envolve as palavras de destaque com <span class=cls>"""
    out = esc(txt)
    for w in ([destaque] if isinstance(destaque, str) else (destaque or [])):
        if w:
            out = out.replace(esc(w), f'<span class="{cls}">{esc(w)}</span>', 1)
    return out


def montar(r):
    d = r["dir"]
    os.makedirs(f"{d}/compositions", exist_ok=True)
    os.makedirs(f"{d}/assets/diagramas", exist_ok=True)
    for base in ("hyperframes.json", "package.json"):
        if not os.path.exists(f"{d}/{base}"):
            s = open(os.path.join(BASE, "fund-1-1", base), encoding="utf-8").read().replace("fund-1-1", r["id"])
            open(f"{d}/{base}", "w", encoding="utf-8").write(s)
    if not os.path.exists(f"{d}/meta.json"):
        json.dump({"id": r["id"], "name": r["id"], "createdAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}, open(f"{d}/meta.json", "w"))

    # tempos
    SIM = os.environ.get("SIMULAR") == "1"   # revisão de layout antes da voz existir: duração estimada pelo texto
    if SIM:
        durs = {f["id"]: round(len(f["fala"].split()) / 2.55, 2) for f in falas(r)}
    else:
        durs = {f["id"]: dur_wav(f"{d}/assets/voz-vs-ritmo/{f['id']}.wav") for f in falas(r)}
    texto = {f["id"]: f["fala"] for f in falas(r)}
    ini_fala, ini_cena, dur_cena, t = {}, [], [], 0.0
    for c in r["cenas"]:
        ini_cena.append(round(t, 3))
        for f in c["falas"]:
            ini_fala[f["id"]] = t + PRE
            t += PRE + durs[f["id"]] + POS
        dur_cena.append(round(t - ini_cena[-1], 3))
    dur_cena[-1] = round(dur_cena[-1] + FIM_EXTRA, 3)
    total = round(t + FIM_EXTRA, 3)

    for i, c in enumerate(r["cenas"]):
        nome = f"c{i+1:02d}"
        fala_padrao = c["falas"][0]["id"]

        def P(palavra=None, fala=None, depois=0.0, _i=i, _fp=fala_padrao):
            fid = fala or _fp
            if not palavra:
                return round(ini_fala[fid] - ini_cena[_i] + depois, 2)
            txt = texto[fid]
            k = txt.lower().find(palavra.lower())
            if k < 0:
                raise SystemExit(f"[{r['id']} {nome}] palavra '{palavra}' não está na fala {fid}: {txt}")
            return round(ini_fala[fid] - ini_cena[_i] + durs[fid] * k / len(txt) + depois, 2)

        def Q(obj, depois=0.0, txt=None, _i=i):
            t = P(obj.get("palavra"), obj.get("fala"), depois)
            texto_ = txt if txt is not None else " ".join(str(obj.get(k, "")) for k in ("titulo", "texto", "valor", "rotulo") if obj.get(k))
            if texto_:
                ler = 0.5 + 0.3 * len(texto_.split())
                t = min(t, dur_cena[_i] - 0.3 - ler)
            return round(max(0.05, t), 2)

        corpo, js = CENA[c["tipo"]](c, P, Q, r, d, nome)
        sair = "" if i == len(r["cenas"]) - 1 else f'OUT("#{nome}-palco", {dur_cena[i] - 0.24:.2f});'
        html = f"""<template>
  <style>{CSS}</style>
  <div id="root" data-composition-id="{nome}" data-width="1920" data-height="1080">
    <div id="{nome}-palco" class="palco">{corpo}</div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      {JS}
      {js}
      {sair}
      window.__timelines["{nome}"] = tl;
    }})();
  </script>
</template>
"""
        open(f"{d}/compositions/{nome}.html", "w", encoding="utf-8").write(html)

    # narração única
    if SIM:
        sh("ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", f"{total}", f"{d}/assets/narracao.wav")
        lista = []
    else:
        lista = [f"{d}/assets/voz-vs-ritmo/{f['id']}.wav" for f in falas(r)]
    if lista:
        cmd = ["ffmpeg", "-loglevel", "error", "-y"]
        for p in lista:
            cmd += ["-i", p]
        filt = [f"[{k}:a]aresample=24000,adelay={int(PRE*1000)},apad=pad_dur={POS}[a{k}]" for k in range(len(lista))]
        filt.append("".join(f"[a{k}]" for k in range(len(lista))) + f"concat=n={len(lista)}:v=0:a=1,apad=pad_dur={FIM_EXTRA},loudnorm=I=-16:TP=-1.5:LRA=11[out]")
        sh(*cmd, "-filter_complex", ";".join(filt), "-map", "[out]", "-ar", "48000", f"{d}/assets/narracao.wav")

    # fundos: foto (zoom lento) ou vídeo (loop, sem som) atrás da cena, com camada escura por cima
    fundos_html, fundos_js = [], []
    for i, c in enumerate(r["cenas"]):
        fu = c.get("fundo")
        if not fu:
            continue
        nome, t0, dur = f"c{i+1:02d}", ini_cena[i], dur_cena[i]
        os.makedirs(f"{d}/assets/midia", exist_ok=True)
        arq = fu["arquivo"]
        escuro = fu.get("escurecer", 0.15 if c["tipo"] == "foto" else 0.75)
        if arq.endswith(".mp4"):
            dest = f"assets/midia/{nome}-{arq}"
            orig = os.path.join(BASE, "midia", arq)
            lento = min(2.2, max(1.0, dur / dur_wav(orig)))   # câmera lenta (até 2,2×) antes de repetir: evita o "pulo" do loop
            sh("ffmpeg", "-loglevel", "error", "-y", "-stream_loop", "-1", "-i", orig, "-t", f"{dur:.3f}", "-an",
               "-vf", f"setpts={lento:.3f}*PTS,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30", "-c:v", "libx264", "-crf", "20",
               "-pix_fmt", "yuv420p", "-movflags", "+faststart", f"{d}/{dest}")
            el = f'<video id="fx-{nome}" class="clip fundo" src="{dest}" data-start="{t0}" data-duration="{dur}" data-track-index="{50 + 2*i}" muted playsinline></video>'
        else:
            dest = f"assets/midia/{arq}"
            shutil.copy(os.path.join(SITE, "assets/img/fotos", arq), f"{d}/{dest}")
            el = f'<img id="fx-{nome}" class="clip fundo" src="{dest}" data-start="{t0}" data-duration="{dur}" data-track-index="{50 + 2*i}" alt="">'
            fundos_js.append(f'tlm.fromTo("#fx-{nome}", {{ scale: 1 }}, {{ scale: 1.08, duration: {dur}, ease: "none" }}, {t0});')
        fundos_html.append(f'      {el}\n      <div id="fy-{nome}" class="clip" data-start="{t0}" data-duration="{dur}" data-track-index="{51 + 2*i}" style="position:absolute; inset:0; opacity:0; background:rgba(10,20,34,{escuro})"></div>')
        if t0 == 0:   # primeira cena: fundo já visível no quadro 0
            fundos_js.append(f'tlm.set("#fx-{nome}, #fy-{nome}", {{ opacity: 1 }}, 0);')
        else:
            fundos_js.append(f'tlm.fromTo("#fx-{nome}, #fy-{nome}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power1.out" }}, {t0});')
        fundos_js.append(f'tlm.to("#fx-{nome}, #fy-{nome}", {{ opacity: 0, duration: 0.3, ease: "power1.in" }}, {t0 + dur - 0.3:.2f});')
    fundos = "\n".join(fundos_html)
    fundos_tl = "\n      ".join(fundos_js)

    hosts = "\n".join(
        f'      <div id="c{i+1:02d}" class="clip" data-composition-id="c{i+1:02d}" data-composition-src="compositions/c{i+1:02d}.html" data-start="{ini_cena[i]}" data-duration="{dur_cena[i]}" data-track-index="{i+1}" data-track-kind="graphics" data-width="1920" data-height="1080"></div>'
        for i in range(len(r["cenas"])))
    open(f"{d}/index.html", "w", encoding="utf-8").write(f"""<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #0f1d30; }}
      .fundo {{ position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; object-fit: cover; transform-origin: 50% 50%; opacity: 0; }}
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
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1920" data-height="1080">
      <div id="grade"></div>
{fundos}
      <div id="fio-base" style="position:absolute; left:120px; right:120px; top:1022px; height:8px; border-radius:4px; background:rgba(200,119,58,.35)"></div>
      <div id="fio-prog" style="position:absolute; left:120px; width:1680px; top:1022px; height:8px; border-radius:4px; background:#f5b300; transform-origin:0 50%"></div>
      <div id="fio-el" style="position:absolute; left:108px; top:1014px; width:24px; height:24px; border-radius:50%; background:#5aa9ff"></div>
{hosts}
      <audio id="narracao" class="clip" src="assets/narracao.wav" data-start="0" data-duration="{total}" data-track-index="40" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tlm = gsap.timeline({{ paused: true }});
      tlm.fromTo("#fio-prog", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {total}, ease: "none" }}, 0);
      tlm.fromTo("#fio-el", {{ x: 0 }}, {{ x: 1680, duration: {total}, ease: "none" }}, 0);
      {fundos_tl}
      window.__timelines["main"] = tlm;
    </script>
  </body>
</html>
""")
    json.dump({"total": total, "cenas": ini_cena, "duracoes": dur_cena}, open(f"{d}/tempos.json", "w"))
    print(r["id"], "montado:", total, "s,", len(r["cenas"]), "cenas")
    return total


# =============================================================== TIPOS DE CENA
def c_titulo(c, P, Q, r, d, nome):
    linhas = "".join(f'<div class="tt" id="{nome}-l{k}" style="font-size:{c.get("tam", 128)}px">{realce(l, c.get("destaque"))}</div>' for k, l in enumerate(c["linhas"]))
    corpo = f"""
      <div class="bloco" style="left:160px; top:{330 - 40*len(c['linhas'])}px; width:1600px">
        <div class="tx am" id="{nome}-k" style="font-size:44px; margin-bottom:22px">{esc(r['kicker'])}</div>{linhas}
      </div>
      <svg viewBox="0 0 1920 1080"><path class="tr" id="{nome}-fio" pathLength="100" stroke-dasharray="100 120" stroke-dashoffset="110"
        d="M 160 {420 + 100*len(c['linhas'])} L 1760 {420 + 100*len(c['linhas'])}" stroke="{COBRE}" stroke-width="22"/></svg>"""
    if nome == "c01":   # primeira cena: título já visível no quadro 0 (capa)
        js = f'tl.set("#{nome}-k, ' + ", ".join(f"#{nome}-l{k}" for k in range(len(c["linhas"]))) + '", { opacity: 1 }, 0);'
    else:
        js = f'T("#{nome}-k", 0.1);' + "".join(f'T("#{nome}-l{k}", {0.25 + 0.15*k:.2f});' for k in range(len(c["linhas"])))
    js += f'D("#{nome}-fio", {P()}, 1.0);'
    if c.get("sub"):
        corpo += f'<div class="bloco tx cz" id="{nome}-sub" style="left:160px; top:{470 + 100*len(c["linhas"])}px; width:1600px; font-size:48px">{esc(c["sub"]["texto"])}</div>'
        js += f'T("#{nome}-sub", {Q(c["sub"])});'
    return corpo, js


def c_pergunta(c, P, Q, r, d, nome):
    corpo = f"""<div class="bloco tt" id="{nome}-q" style="left:160px; top:0; height:1080px; width:1600px; display:flex; align-items:center; font-size:{c.get('tam', 118)}px">
      <div>{realce(c['texto'], c.get('destaque'))}</div></div>"""
    js = f'tl.set("#{nome}-q", {{ opacity: 1 }}, 0);' if nome == "c01" else f'T("#{nome}-q", {Q(c, -0.1) if c.get("palavra") else P(depois=0.0)});'
    if c.get("apoio"):
        corpo += f'<div class="bloco tx cz" id="{nome}-ap" style="left:160px; top:820px; width:1600px; font-size:46px">{esc(c["apoio"]["texto"])}</div>'
        js += f'T("#{nome}-ap", {Q(c["apoio"])});'
    return corpo, js


def c_diagrama(c, P, Q, r, d, nome):
    src = c["svg"]
    shutil.copy(os.path.join(SITE, "assets/img/diagramas", f"{src}.svg"), f"{d}/assets/diagramas/{src}.svg")
    vb = re.search(r'viewBox="([-\d.]+) ([-\d.]+) ([\d.]+) ([\d.]+)"', open(f"{d}/assets/diagramas/{src}.svg", encoding="utf-8").read())
    w, h = float(vb.group(3)), float(vb.group(4))
    tem_titulo = bool(c.get("titulo"))
    topo, maxh = (230 if tem_titulo else 110), (650 if tem_titulo else 760) - (90 if c.get("legenda") else 0)
    cw = min(1680, maxh * w / h)
    ch = cw * h / w
    x = (1920 - cw) / 2
    corpo = ""
    js = ""
    if tem_titulo:
        corpo += f'<div class="bloco tt" id="{nome}-tit" style="left:160px; top:96px; width:1600px; text-align:center; font-size:76px; white-space:nowrap">{realce(c["titulo"], c.get("destaque"))}</div>'
        js += f'T("#{nome}-tit", 0.1);'
    corpo += f"""<div class="bloco cartao" id="{nome}-card" style="left:{x-26:.0f}px; top:{topo}px; width:{cw+52:.0f}px; height:{ch+52:.0f}px">
        <div id="{nome}-mask" style="width:100%; height:100%; clip-path: inset(0 100% 0 0)"><img src="assets/diagramas/{src}.svg" alt=""></div></div>"""
    p0 = (c.get("partes") or [{}])[0]
    t_rev = Q(p0) if p0.get("palavra") else P()          # quando o desenho começa a aparecer
    js += f'tl.fromTo("#{nome}-card", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "expo.out" }}, {max(0.05, t_rev - 0.35):.2f});'
    eixo = c.get("eixo", "x")
    partes = c.get("partes") or [{"ate": 1}]
    ant = 0.0
    for k, p in enumerate(partes):
        t0 = Q(p) if p.get("palavra") else (P() if k == 0 else P(depois=1.0))
        ate = p["ate"]
        ini = f"inset(0 {100*(1-ant):.1f}% 0 0)" if eixo == "x" else f"inset(0 0 {100*(1-ant):.1f}% 0)"
        fim = f"inset(0 {100*(1-ate):.1f}% 0 0)" if eixo == "x" else f"inset(0 0 {100*(1-ate):.1f}% 0)"
        if k == 0:
            js += f'tl.fromTo("#{nome}-mask", {{ clipPath: "{ini}" }}, {{ clipPath: "{fim}", duration: 0.9, ease: "power2.inOut" }}, {t0:.2f});'
        else:   # continua de onde a etapa anterior parou
            js += f'tl.to("#{nome}-mask", {{ clipPath: "{fim}", duration: 0.9, ease: "power2.inOut" }}, {t0:.2f});'
        ant = ate
    if c.get("legenda"):
        corpo += f'<div class="bloco tx" id="{nome}-leg" style="left:160px; top:{topo + ch + 90:.0f}px; width:1600px; text-align:center; font-size:46px">{realce(c["legenda"]["texto"], c["legenda"].get("destaque"))}</div>'
        js += f'T("#{nome}-leg", {Q(c["legenda"])});'
    return corpo, js


def c_lista(c, P, Q, r, d, nome):
    itens = c["itens"]
    tem_tit = bool(c.get("titulo"))
    com_texto = any(it.get("texto") for it in itens)
    passo = 150 if len(itens) <= 4 else (140 if com_texto else 124)
    alto = len(itens) * passo
    y0 = (1080 - alto - (130 if tem_tit else 0)) / 2 + (130 if tem_tit else 0)
    corpo, js = "", ""
    if tem_tit:
        corpo += f'<div class="bloco tt" id="{nome}-tit" style="left:200px; top:{y0-150:.0f}px; width:1520px; font-size:84px">{realce(c["titulo"], c.get("destaque"))}</div>'
        js += f'T("#{nome}-tit", {P(depois=-0.1) if P() > 0.3 else 0.1});'
    for k, it in enumerate(itens):
        cor = CORES.get(it.get("cor", "am"), AM)
        marca = esc(it.get("marca", str(k + 1)))
        corpo += f"""<div class="bloco linha" id="{nome}-i{k}" style="left:200px; top:{y0 + k*passo:.0f}px; width:1560px">
          <div class="marca" style="background:{cor}">{marca}</div>
          <div><div class="tt" style="font-size:62px">{esc(it['titulo'])}</div>{f'<div class="tx cz" style="font-size:40px; margin-top:8px">{esc(it["texto"])}</div>' if it.get('texto') else ''}</div></div>"""
        js += f'L("#{nome}-i{k}", {Q(it)});'
    return corpo, js


def c_formula(c, P, Q, r, d, nome):
    corpo = f'<div class="bloco tt" id="{nome}-f" style="left:0; top:120px; width:1920px; text-align:center; font-size:{c.get("tam", 170)}px">{realce(c["formula"], c.get("destaque"))}</div>'
    js = f'S("#{nome}-f", {Q(c) if c.get("palavra") else P()});'
    simb = c.get("simbolos", [])
    if simb:
        larg = 1600 / len(simb)
        for k, s in enumerate(simb):
            corpo += f"""<div class="bloco" id="{nome}-s{k}" style="left:{160 + k*larg:.0f}px; top:{390}px; width:{larg:.0f}px; text-align:center">
              <div class="tt am" style="font-size:72px">{esc(s['simbolo'])}</div><div class="tx" style="font-size:40px">{esc(s['texto'])}</div></div>"""
            js += f'T("#{nome}-s{k}", {Q(s)});'
    ex = c.get("exemplo")
    if ex:
        linhas = "".join(f'<div class="tx" id="{nome}-e{k}" style="font-size:48px; margin:6px 0">{realce(l["texto"], l.get("destaque"))}</div>' for k, l in enumerate(ex["linhas"]))
        corpo += f"""<div class="bloco caixa" id="{nome}-ex" style="left:360px; top:{600 if simb else 470}px; width:1200px">
          <div class="tx am" style="font-size:36px; margin-bottom:8px">EXEMPLO</div>{linhas}</div>"""
        js += f'T("#{nome}-ex", {Q(ex)});'
        js += "".join(f'T("#{nome}-e{k}", {Q(l)});' for k, l in enumerate(ex["linhas"]))
    return corpo, js


def c_comparacao(c, P, Q, r, d, nome):
    corpo = '<svg viewBox="0 0 1920 1080"><line x1="960" y1="160" x2="960" y2="920" class="tr" stroke="#2c4566" stroke-width="4"/></svg>'
    js = ""
    for lado, x in (("esq", 140), ("dir", 1020)):
        b = c[lado]
        cor = CORES.get(b.get("cor", "am"), AM)
        itens = "".join(f'<div class="tx" id="{nome}-{lado}-i{k}" style="font-size:50px; margin:26px 0; padding-left:30px; border-left:8px solid {cor}">{realce(it["texto"], it.get("destaque"))}</div>' for k, it in enumerate(b["itens"]))
        corpo += f"""<div class="bloco" id="{nome}-{lado}" style="left:{x}px; top:0; height:1000px; width:760px; display:flex; flex-direction:column; justify-content:center">
          <div class="tt" style="font-size:100px; line-height:1.2; color:{cor}">{esc(b['titulo'])}</div>{f'<div class="tx cz" style="font-size:40px; margin-top:16px">{esc(b["sub"])}</div>' if b.get('sub') else ''}{itens}</div>"""
        js += f'T("#{nome}-{lado}", {Q(b)});' + "".join(f'L("#{nome}-{lado}-i{k}", {Q(it)});' for k, it in enumerate(b["itens"]))
    return corpo, js


def c_numero(c, P, Q, r, d, nome):
    corpo = ""
    js = ""
    if c.get("conta"):
        corpo += f'<div class="bloco tx" id="{nome}-c" style="left:0; top:250px; width:1920px; text-align:center; font-size:58px">{realce(c["conta"]["texto"], c["conta"].get("destaque"))}</div>'
        js += f'T("#{nome}-c", {Q(c["conta"])});'
    corpo += f"""<div class="bloco tt am" id="{nome}-n" style="left:0; top:380px; width:1920px; text-align:center; font-size:{c.get('tam', 230)}px">{esc(c['valor'])}</div>
      <div class="bloco tx" id="{nome}-r" style="left:0; top:700px; width:1920px; text-align:center; font-size:54px">{realce(c['rotulo'], c.get('destaque_rotulo'))}</div>"""
    js += f'S("#{nome}-n", {Q(c)}); T("#{nome}-r", {Q(c, 0.35)});'
    if c.get("apoio"):
        corpo += f'<div class="bloco tx cz" id="{nome}-ap" style="left:0; top:830px; width:1920px; text-align:center; font-size:44px">{esc(c["apoio"]["texto"])}</div>'
        js += f'T("#{nome}-ap", {Q(c["apoio"])});'
    return corpo, js


def c_alerta(c, P, Q, r, d, nome):
    corpo = f"""<div class="bloco" id="{nome}-a" style="left:200px; top:250px; width:1520px; border-left:22px solid {POSC}; padding:40px 56px; background:rgba(239,107,91,.10); border-radius:0 24px 24px 0">
        <div class="tt" style="font-size:72px; color:{POSC}; margin-bottom:22px">⚠ {esc(c.get('titulo', 'ATENÇÃO'))}</div>
        <div class="tx" style="font-size:52px">{realce(c['texto'], c.get('destaque'))}</div></div>"""
    js = f'L("#{nome}-a", {Q(c) if c.get("palavra") else P()});'
    if c.get("apoio"):
        corpo += f'<div class="bloco tx cz" id="{nome}-ap" style="left:200px; top:800px; width:1520px; font-size:44px">{esc(c["apoio"]["texto"])}</div>'
        js += f'T("#{nome}-ap", {Q(c["apoio"])});'
    return corpo, js


def c_fim(c, P, Q, r, d, nome):
    frases = c["frases"]
    corpo = '<div class="bloco tt cz" id="%s-tit" style="left:200px; top:120px; font-size:72px">RESUMINDO</div>' % nome
    js = f'T("#{nome}-tit", 0.1);'
    for k, f in enumerate(frases):
        corpo += f"""<div class="bloco linha" id="{nome}-f{k}" style="left:200px; top:{250 + k*120}px; width:1560px">
          <div class="marca" style="background:{AM}; width:58px; height:58px; font-size:32px">✓</div>
          <div class="tx" style="font-size:50px">{realce(f['texto'], f.get('destaque'))}</div></div>"""
        js += f'L("#{nome}-f{k}", {Q(f)});'
    ult = c["falas"][-1]["id"]
    corpo += f"""<div class="bloco" id="{nome}-cta" style="left:460px; top:{290 + len(frases)*120}px; width:1000px; height:140px; border-radius:70px; background:{AM}; display:grid; place-items:center">
        <div class="tt" style="font-size:70px; color:#0f1d30">FAÇA O TESTE RÁPIDO ↓</div></div>
      <div class="bloco tx cz" id="{nome}-m" style="left:0; top:{460 + len(frases)*120}px; width:1920px; text-align:center; font-size:34px">Rota Industrial · {esc(r['curso_nome'])} · {esc(r['kicker'].split('·')[-1].strip().title())}</div>"""
    js += f'S("#{nome}-cta", {P(fala=ult)}); T("#{nome}-m", {P(fala=ult, depois=1.0)});'
    return corpo, js


def c_foto(c, P, Q, r, d, nome):
    """mídia em tela cheia (definida em "fundo") com uma frase na faixa de baixo"""
    corpo, js = "", ""
    lg = c.get("legenda")
    if lg:
        corpo += (f'<div class="bloco" id="{nome}-faixa" style="left:0; top:700px; width:1920px; height:380px; '
                  f'background:linear-gradient(180deg, rgba(10,20,34,0), rgba(10,20,34,.92) 55%)"></div>'
                  f'<div class="bloco tt" id="{nome}-lt" style="left:160px; top:850px; width:1600px; font-size:76px">{realce(lg["texto"], lg.get("destaque"))}</div>')
        js += f'T("#{nome}-faixa", 0.05); T("#{nome}-lt", {Q(lg)});'
    return corpo, js


CENA = {"titulo": c_titulo, "pergunta": c_pergunta, "diagrama": c_diagrama, "lista": c_lista, "formula": c_formula,
        "comparacao": c_comparacao, "numero": c_numero, "alerta": c_alerta, "fim": c_fim, "foto": c_foto}


# =============================================================== LEGENDAS (WebVTT)
def _ts(t):
    t = max(0.0, t)
    return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{t % 60:06.3f}"


def _partir(txt, maximo=84):
    """divide a fala em trechos de até ~2 linhas, preferindo fim de frase, depois vírgula/dois-pontos"""
    frases = [f.strip() for f in re.split(r"(?<=[.!?])\s+", txt.strip()) if f.strip()]
    out = []
    for f in frases:
        while len(f) > maximo:
            corte = max((m.end() for m in re.finditer(r"[,:;]\s", f[:maximo + 1])), default=0)
            if corte < maximo * 0.35:
                corte = f.rfind(" ", 0, maximo) + 1 or maximo
            out.append(f[:corte].strip()); f = f[corte:].strip()
        if f:
            out.append(f)
    return out


def _quebrar(trecho, largura=42):
    """quebra um trecho em no máximo 2 linhas equilibradas"""
    if len(trecho) <= largura:
        return trecho
    meio, esp = len(trecho) // 2, [i for i, ch in enumerate(trecho) if ch == " "]
    if not esp:
        return trecho
    k = min(esp, key=lambda i: abs(i - meio))
    return trecho[:k] + "\n" + trecho[k + 1:]


def gerar_vtt(itens, destino):
    """itens: [(inicio_s, duracao_s, texto)] — o tempo de cada trecho é proporcional ao nº de letras"""
    linhas = ["WEBVTT", ""]
    n = 0
    for ini, dur, txt in itens:
        partes = _partir(txt)
        total = sum(len(x) for x in partes) or 1
        t = ini
        for j, x in enumerate(partes):
            d = dur * len(x) / total
            n += 1
            fim = t + d + (0.4 if j == len(partes) - 1 else 0)   # a última segura um pouco no respiro
            linhas += [str(n), f"{_ts(t)} --> {_ts(fim)}", _quebrar(x), ""]
            t += d
    open(destino, "w", encoding="utf-8").write("\n".join(linhas))


def legendas(r):
    d = r["dir"]
    itens, t = [], 0.0
    for f in falas(r):
        dur = dur_wav(f"{d}/assets/voz-vs-ritmo/{f['id']}.wav")
        itens.append((t + PRE, dur, f["fala"]))
        t += PRE + dur + POS
    gerar_vtt(itens, os.path.join(SITE, "assets/videos", f"{r['id']}.vtt"))


def legendas_piloto():
    """aula 1-1 (feita à mão em fund-1-1/build.py): mesmas regras de tempo"""
    d = os.path.join(BASE, "fund-1-1")
    itens, t = [], 0.0
    for f in json.load(open(f"{d}/roteiro.json", encoding="utf-8")):
        dur = dur_wav(f"{d}/assets/voz-vs-ritmo/{f['id']}.wav")
        itens.append((t + PRE, dur, f["fala"].replace("culomb", "coulomb (C)")))
        t += PRE + dur + POS
    gerar_vtt(itens, os.path.join(SITE, "assets/videos", "fund-1-1.vtt"))


# =============================================================== CHECK + RENDER + PUBLICAR
def render(r):
    d = r["dir"]
    TRANSITORIOS = {"check_runtime_failure", "check_cleanup_failure"}   # navegador lento (CPU ocupada com a voz)
    for tentativa in range(3):
        p = subprocess.run(["npx", "hyperframes", "check", "--json"], cwd=d, capture_output=True, text=True, timeout=900)
        try:
            rel = json.loads(p.stdout[p.stdout.find("{"):])
        except Exception:
            raise SystemExit(f"check sem JSON: {p.stdout[-400:]} {p.stderr[-400:]}")
        achados = [(k, f["code"], f.get("severity"), f.get("selector"), f.get("time"), (f.get("message") or "")[:120])
                   for k, v in rel.items() if isinstance(v, dict) and "findings" in v for f in v["findings"]]
        if rel.get("ok") or not achados or any(a[1] not in TRANSITORIOS for a in achados if a[2] == "error"):
            break
        print(f"  check: navegador não respondeu, tentando de novo ({tentativa + 2}/3)")
        time.sleep(20)
    for a in achados:
        print("  check:", *a)
    if not rel.get("ok"):
        raise SystemExit(f"{r['id']}: check com erro — corrija antes de renderizar")
    os.makedirs(f"{d}/renders", exist_ok=True)
    sh("npx", "hyperframes", "render", "-o", f"renders/{r['id']}.mp4", "--crf", "28", cwd=d, timeout=3000)
    dest = os.path.join(SITE, "assets/videos", f"{r['id']}.mp4")
    sh("ffmpeg", "-loglevel", "error", "-y", "-i", f"{d}/renders/{r['id']}.mp4", "-c", "copy", "-movflags", "+faststart", dest)
    tempos = json.load(open(f"{d}/tempos.json"))
    t_capa = min(tempos["total"] - 1, tempos["cenas"][1] - 0.6) if len(tempos["cenas"]) > 1 else 3
    sh("ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t_capa:.2f}", "-i", f"{d}/renders/{r['id']}.mp4", "-frames:v", "1", "-vf", "scale=1280:-2", "-q:v", "4",
       os.path.join(SITE, "assets/videos", f"{r['id']}.jpg"))
    legendas(r)
    atualizar_lista()
    print(r["id"], "publicado:", os.path.getsize(dest) // 1024, "KB")


def atualizar_lista():
    """reescreve data/videos.js a partir dos MP4 de assets/videos e dos roteiros"""
    pasta = os.path.join(SITE, "assets/videos")
    mapa = {}
    for f in sorted(os.listdir(pasta)):
        if not f.endswith(".mp4"):
            continue
        vid = f[:-4]
        rot = os.path.join(BASE, "roteiros", f"{vid}.json")
        if os.path.exists(rot):
            j = json.load(open(rot, encoding="utf-8")); curso, aula = j["curso"], j["aula"]
        elif vid == "fund-1-1":
            curso, aula = "fundamentos-eletricidade", "1-1"
        else:
            continue
        p = os.path.join(pasta, f)
        dur = float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p).stdout)
        v = int(os.path.getmtime(p)) % 100000
        mapa.setdefault(curso, {})[aula] = {"src": f"assets/videos/{f}?v={v}", "poster": f"assets/videos/{vid}.jpg?v={v}",
                                            "duracao": f"{int(dur // 60)}:{int(dur % 60):02d}"}
        vtt = os.path.join(pasta, f"{vid}.vtt")
        if os.path.exists(vtt):
            mapa[curso][aula]["legenda"] = f"assets/videos/{vid}.vtt?v={int(os.path.getmtime(vtt)) % 100000}"
    out = ("/*\n * Vídeos das aulas hospedados no próprio site (assets/videos/). Gerado por producao-video/gerador/produzir.py.\n"
           " * Chave: curso → \"<módulo>-<aula>\" → { src, poster, duracao, legenda }. Uma aula com \"youtube\" em data/aulas tem prioridade.\n */\n"
           "window.ROTA_VIDEOS = " + json.dumps(mapa, ensure_ascii=False, indent=2) + ";\n")
    open(os.path.join(SITE, "data/videos.js"), "w", encoding="utf-8").write(out)


if __name__ == "__main__":
    etapa, ids = sys.argv[1], sys.argv[2:]
    for aid in ids:
        if aid == "fund-1-1":
            if etapa == "legendas":
                legendas_piloto(); atualizar_lista()
            continue
        r = carregar(aid)
        os.makedirs(r["dir"], exist_ok=True)
        if etapa in ("voz", "tudo"):
            voz(r)
        if etapa in ("montar", "tudo"):
            montar(r)
        if etapa in ("render", "tudo"):
            render(r)
        if etapa == "legendas":
            legendas_piloto() if aid == "fund-1-1" else legendas(r)
        if etapa in ("lista", "legendas"):
            atualizar_lista()
