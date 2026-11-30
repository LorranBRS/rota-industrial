#!/usr/bin/env bash
# Revisão de layout com duração simulada (antes da voz): monta e roda o check em cada aula.
cd "$(dirname "$0")"
for a in "$@"; do
  SIMULAR=1 python3 produzir.py montar "$a" >/dev/null || { echo "$a: ERRO ao montar"; continue; }
  ( cd "../$a" && timeout 600 npx hyperframes check --json 2>/dev/null ) | python3 -c "
import json,sys
t=sys.stdin.read(); d=json.loads(t[t.find('{'):])
ach=[(k,f['code'],f.get('selector'),f.get('time'),(f.get('text') or '')[:30]) for k,v in d.items() if isinstance(v,dict) and 'findings' in v for f in v['findings'] if f['code'] not in ('audio_clip_silent',)]
print('$a', 'OK' if d.get('ok') else 'FALHOU', len(ach), 'achados'); [print('   ',*a) for a in ach]"
done
