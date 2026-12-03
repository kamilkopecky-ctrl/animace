#!/usr/bin/env bash
# Složí náhled projektu: ./tools/nahled.sh silne-heslo [cilova_slozka]
# Výsledek se otevře přes lokální server: python3 -m http.server -d <slozka>
set -euo pipefail
P="${1:?název projektu}"; ROOT="$(cd "$(dirname "$0")/.." && pwd)"; OUT="${2:-$ROOT/render/nahled-$P}"
python3 "$ROOT/tools/prehled_textu.py" "$P" >/dev/null
python3 "$ROOT/tools/obrysy.py" "$P" || true
rm -rf "$OUT"; mkdir -p "$OUT/hlas" "$OUT/ruce"
cp "$ROOT/tools/prehravac/index.html" "$OUT/"
echo "$P" > "$OUT/projekt.txt"
cp "$ROOT/projekty/$P/scena.json" "$OUT/"
cp "$ROOT/projekty/$P/hlas/"*.txt "$OUT/hlas/" 2>/dev/null || true
cp "$ROOT/projekty/$P/hlas/"*.mp3 "$ROOT/projekty/$P/hlas/"*.timing.json "$OUT/hlas/" 2>/dev/null || true
mkdir -p "$OUT/obrazky"; cp "$ROOT/projekty/$P/obrazky/"*.webp "$ROOT/projekty/$P/obrazky/"*.png "$ROOT/projekty/$P/obrazky/"*.tahy.json "$OUT/obrazky/" 2>/dev/null || true
cp "$ROOT/assets/ruky.json" "$ROOT/assets/"*-web.webp "$OUT/ruce/"
mkdir -p "$OUT/fonty" && cp "$ROOT/assets/fonty/"*.woff2 "$OUT/fonty/"
H=$(python3 -c "import json,sys;print((json.load(open(sys.argv[1])).get('hudba') or {}).get('soubor') or '')" "$ROOT/projekty/$P/scena.json")
if [ -n "$H" ]; then mkdir -p "$OUT/hudba"; cp "$ROOT/assets/hudba/$H" "$OUT/hudba/"; fi
echo "$OUT"
