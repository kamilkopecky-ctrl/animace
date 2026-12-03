#!/usr/bin/env bash
# Výroba MP4: ./tools/video.sh <nazev> [vystup.mp4] [fps]
# Obraz vykreslí přehrávač (tools/video.mjs, Playwright + Chromium, virtuální čas), zvuk přimíchá tools/video_zvuk.py.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
P=${1:?Použití: tools/video.sh <nazev> [vystup.mp4] [fps]}
OUT=${2:-$ROOT/projekty/$P/video/$P.mp4}
FPS=${3:-30}
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$(dirname "$OUT")"
"$ROOT/tools/nahled.sh" "$P" "$TMP/nahled" >/dev/null
# Playwright: z tools/node_modules, nebo z PLAYWRIGHT_NODE_MODULES (v cloudu /opt/node-tools/node_modules)
NM=${PLAYWRIGHT_NODE_MODULES:-}
[ -z "$NM" ] && for d in "$ROOT/tools/node_modules" /opt/node-tools/node_modules /opt/npm-tools/node_modules; do
  [ -d "$d/playwright" ] && NM=$d && break; done
[ -z "$NM" ] && { echo "Chybí Playwright: (cd tools && npm i playwright)"; exit 1; }
mkdir -p "$TMP/run" && ln -s "$NM" "$TMP/run/node_modules" && cp "$ROOT/tools/video.mjs" "$TMP/run/"
if [ -z "${CHROMIUM_PATH:-}" ]; then CHROMIUM_PATH=$(ls -d /opt/pw-browsers/chromium-*/chrome-linux*/chrome 2>/dev/null | head -1 || true); export CHROMIUM_PATH; fi
node "$TMP/run/video.mjs" "$TMP/nahled" "$TMP/obraz.mp4" "$TMP/udalosti.json" "$FPS"
python3 "$ROOT/tools/video_zvuk.py" "$TMP/udalosti.json" "$TMP/nahled" "$TMP/obraz.mp4" "$OUT"
