#!/usr/bin/env bash
# Esteira: para cada aula, espera a voz ficar pronta e então monta, checa, renderiza e publica.
cd "$(dirname "$0")"
for a in "$@"; do
  tot=$(python3 -c "import json;r=json.load(open('../roteiros/$a.json'));print(sum(len(c['falas']) for c in r['cenas']))")
  while [ "$(ls ../$a/assets/voz-vs-ritmo/*.wav 2>/dev/null | wc -l)" -lt "$tot" ]; do sleep 30; done
  sleep 5
  echo "[$(date +%H:%M)] $a: voz pronta ($tot falas), montando"
  if python3 produzir.py montar "$a" && python3 produzir.py render "$a"; then
    echo "[$(date +%H:%M)] $a: PUBLICADO"
  else
    echo "[$(date +%H:%M)] $a: FALHOU (ver acima)"
  fi
done
echo "[$(date +%H:%M)] esteira terminou"
