#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "$0")" && pwd -P)"
SOURCE="${1:-spec/00_informe.md}"
FINAL="${2:-out/LLuz3_01_diseno_borrador_20261231.pdf}"
SUMMARY_ID="${3:-resumen}"

[[ "$SOURCE" = /* ]] || SOURCE="$ROOT/$SOURCE"
[[ "$FINAL" = /* ]] || FINAL="$ROOT/$FINAL"
[[ -f "$SOURCE" ]] || { echo "No existe el Markdown: $SOURCE" >&2; exit 2; }
[[ "$FINAL" = *.pdf ]] || { echo "La salida debe terminar en .pdf" >&2; exit 2; }
mkdir -p "$ROOT/out" "$(dirname -- "$FINAL")"
STEM="$(basename -- "$FINAL" .pdf)"
HTML="$ROOT/out/$STEM.html"
PDF="$ROOT/out/$STEM.pdf"

pandoc "$SOURCE" \
  --from=gfm+yaml_metadata_block \
  --to=html5 --standalone --toc --toc-depth=2 \
  --css="$ROOT/spec/report.css" \
  --resource-path="$ROOT/spec:$ROOT" \
  -o "$HTML"
python3 - "$HTML" "$ROOT/spec/report.css" "$SUMMARY_ID" <<'PY'
import re
import sys
from pathlib import Path

doc = Path(sys.argv[1])
css = Path(sys.argv[2]).read_text()
summary_id = sys.argv[3]
s = doc.read_text()
s = re.sub(r'<link rel="stylesheet" href="[^"]+" ?/?>\s*', '', s, count=1)
s = s.replace('</head>', '<style>\n' + css + '\n</style>\n</head>', 1)
s = s.replace('<nav id="TOC"', '<br clear="all" style="page-break-before:always" />\n<nav id="TOC"', 1)
heading = f'<h2 id="{summary_id}"'
if heading not in s:
    raise SystemExit(f'No encuentro el encabezado summary id={summary_id!r}')
s = s.replace(heading, '<br clear="all" style="page-break-before:always" />\n' + heading, 1)
doc.write_text(s)
PY
rm -f "$PDF"
soffice --headless --convert-to pdf --outdir "$ROOT/out" "$HTML"
test -s "$PDF"
if [[ "$PDF" != "$FINAL" ]]; then mv -f "$PDF" "$FINAL"; fi
printf 'PDF listo: %s\n' "$FINAL"
