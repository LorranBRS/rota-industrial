"""Confere um roteiro antes de gerar a voz: toda "palavra" precisa estar na fala indicada."""
import json, sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def objs(x):
    if isinstance(x, dict):
        yield x
        for v in x.values(): yield from objs(v)
    elif isinstance(x, list):
        for v in x: yield from objs(v)
erros = 0
for aid in sys.argv[1:]:
    r = json.load(open(os.path.join(BASE, "roteiros", f"{aid}.json"), encoding="utf-8"))
    ids = set()
    for c in r["cenas"]:
        txt = {f["id"]: f["fala"].lower() for f in c["falas"]}
        for f in c["falas"]:
            if f["id"] in ids: print(aid, "id repetido", f["id"]); erros += 1
            ids.add(f["id"])
        for o in objs({k: v for k, v in c.items() if k != "falas"}):
            if "palavra" in o:
                fid = o.get("fala", c["falas"][0]["id"])
                if fid not in txt or o["palavra"].lower() not in txt[fid]:
                    print(aid, c["tipo"], "palavra não encontrada:", repr(o["palavra"]), "em", fid); erros += 1
print("ok" if not erros else f"{erros} erro(s)")
