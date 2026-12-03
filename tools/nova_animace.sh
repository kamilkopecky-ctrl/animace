#!/usr/bin/env bash
# Nová animace ze šablony: ./tools/nova_animace.sh <nazev>   (krátký název bez diakritiky, např. kyberšikana -> kybersikana)
set -euo pipefail
N="${1:?název animace}"; ROOT="$(cd "$(dirname "$0")/.." && pwd)"; D="$ROOT/projekty/$N"
[ -e "$D" ] && { echo "Adresář $D už existuje" >&2; exit 1; }
cp -r "$ROOT/sablona" "$D"
sed -i "s/^# NÁZEV ANIMACE/# $N/" "$D/README.md"
echo "Vytvořeno: $D  → vyplň TEMA v navrh.py, pak: python3 projekty/$N/navrh.py && ./tools/nahled.sh $N"
