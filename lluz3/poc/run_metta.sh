#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "$0")/.." && pwd -P)"
if ! command -v metta-py >/dev/null 2>&1; then
  echo "No encuentro metta-py. Activa .venv-metta e instala hyperon, o revisa poc/README.md." >&2
  exit 127
fi
python3 "$ROOT/poc/export_graph_metta.py"
exec metta-py "$ROOT/poc/graph_seed.metta"
