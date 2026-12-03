#!/usr/bin/env python3
"""Přehled textů animace po záběrech -> projekty/<nazev>/TEXTY.md

Použití: python3 tools/prehled_textu.py <nazev>
Pro každý záběr: co je napsané na obrazovce (v pořadí kreslení) a co říká hlas (hlas/<id>.txt).
Spouští se automaticky z tools/nahled.sh.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXTOVE = {"text", "ramecek", "pruh"}
POPIS = {"ramecek": "nadpis v rámečku", "pruh": "nadpis v pruhu", "text": "text"}


def main(nazev):
    d = ROOT / "projekty" / nazev
    s = json.loads((d / "scena.json").read_text(encoding="utf-8"))
    prvky = {p["id"]: p for p in s["prvky"]}
    out = [f"# Přehled textů: {s.get('nazev', nazev)}", "",
           "Vygenerováno ze `scena.json` a `hlas/*.txt` (needitovat ručně, upravuje se scéna).", ""]
    slov_obr = slov_hlas = 0
    for i, z in enumerate(s["zabery"], 1):
        out.append(f"## {i}. {z['id']}")
        radky = []
        for pid in z["prvky"]:
            p = prvky.get(pid)
            if not p:
                continue
            if p["typ"] in TEXTOVE:
                druh = POPIS[p["typ"]]
                if p["typ"] == "text" and p.get("pismo") == "psane":
                    druh = "psací písmo"
                radky.append(f"- {p['text']}  _({druh})_")
                slov_obr += len(p["text"].split())
            elif p["typ"] == "podtrzeni":
                radky.append(f"- podtrženo: „{p['cast']}“")
        out.append("**Na obrazovce:**")
        out.extend(radky or ["- (bez textu)"])
        if z.get("hlas"):
            f = d / "hlas" / f"{z['hlas']}.txt"
            txt = f.read_text(encoding="utf-8").strip() if f.exists() else "(chybí soubor hlasu)"
            slov_hlas += len(txt.split())
            out += ["", f"**Hlas** (`hlas/{z['hlas']}.txt`):", f"> {txt}"]
        out.append("")
    out += ["---", f"Celkem slov na obrazovce: {slov_obr}, v mluveném slově: {slov_hlas}."]
    (d / "TEXTY.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(d / "TEXTY.md")


if __name__ == "__main__":
    main(sys.argv[1])
