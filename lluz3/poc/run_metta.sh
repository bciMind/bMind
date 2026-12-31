#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "$0")/.." && pwd -P)"
if ! command -v metta-py >/dev/null 2>&1; then
  echo "No encuentro metta-py. Activa un entorno Python 3.12 con hyperon; ver poc/README.md." >&2
  exit 127
fi

python3 "$ROOT/poc/export_graph_metta.py"
raw="$(metta-py "$ROOT/poc/graph_seed.metta")"
mapfile -t results < <(printf '%s\n' "$raw" | awk '$0 != "[()]" && NF')

if [[ "${#results[@]}" -ne 3 ]]; then
  echo "Esperaba tres resultados MeTTa y recibí ${#results[@]}. Salida completa:" >&2
  printf '%s\n' "$raw" >&2
  exit 1
fi

cat <<'TEXT'
LLuz3 · DEMO LOCAL DEL GRAFO
Regla 1 · Busca la afirmación P1269 y conserva el ID de fuente:
TEXT
printf '  %s\n' "${results[0]}"
cat <<'TEXT'
Regla 2 · Resuelve la revisión fijada por esa fuente:
TEXT
printf '  %s\n' "${results[1]}"
cat <<'TEXT'
Regla 3 · Sigue los enlaces editoriales de la página de desambiguación:
TEXT
printf '  %s\n' "${results[2]}"
cat <<'TEXT'

Lectura: el resultado muestra qué relaciones están en la semilla y de qué fuente vienen.
No es una inferencia de un LLM ni una comprobación independiente de las afirmaciones.
TEXT
