#!/usr/bin/env python3
"""Tahy ruky pro obrázky: z každého obrázku v projekty/<nazev>/obrazky/ spočítá kostru černých obrysů
a uloží ji jako <obrazek>.tahy.json (SVG path v souřadnicích 0–1000 × 0–1000 vůči obrázku).
Přehrávač podle tahů vede ruku po konturách a obrázek postupně odkrývá.

Tahy se počítají jen jednou: existující .tahy.json se přeskočí (přepočet: --znovu).
Spouští se automaticky v tools/nahled.sh.

Použití: python3 tools/obrysy.py <nazev> [--prah 90] [--znovu]
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from skimage.morphology import skeletonize

ROOT = Path(__file__).resolve().parent.parent
SOUSEDE = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def tahy_obrazku(cesta, prah=90, sirka=420, min_delka=14):
    img = cv2.imdecode(np.fromfile(str(cesta), np.uint8), cv2.IMREAD_GRAYSCALE)
    h0, w0 = img.shape
    k = sirka / w0
    img = cv2.resize(img, (sirka, round(h0 * k)), interpolation=cv2.INTER_AREA)
    H, W = img.shape
    cary = (img < prah).astype(np.uint8)
    cary = cv2.morphologyEx(cary, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    kost = skeletonize(cary > 0)
    body = set(zip(*np.nonzero(kost)))

    def sousede(p):
        return [(p[0] + dy, p[1] + dx) for dy, dx in SOUSEDE if (p[0] + dy, p[1] + dx) in body]

    stupen = {p: len(sousede(p)) for p in body}
    navstiveno, tahy = set(), []
    # nejdřív začínat od koncových bodů, pak zbylé smyčky
    poradi = sorted(body, key=lambda p: (stupen[p] != 1, p[0], p[1]))
    for start in poradi:
        if start in navstiveno:
            continue
        cesta_b, p = [start], start
        navstiveno.add(p)
        while True:
            dalsi = [q for q in sousede(p) if q not in navstiveno]
            if not dalsi:
                break
            # rovné pokračování má přednost (přímí sousedé před diagonálními)
            dalsi.sort(key=lambda q: abs(q[0] - p[0]) + abs(q[1] - p[1]))
            p = dalsi[0]
            navstiveno.add(p)
            cesta_b.append(p)
        if len(cesta_b) >= min_delka:
            pts = np.array([[x, y] for y, x in cesta_b], np.float32).reshape(-1, 1, 2)
            pts = cv2.approxPolyDP(pts, 1.2, False).reshape(-1, 2)
            tahy.append(pts)

    # pořadí tahů: shora dolů, vždy nejbližší další (případně obrácený)
    hotove, pos = [], np.array([0.0, 0.0])
    zbyva = tahy[:]
    while zbyva:
        best, bi, rev = None, 0, False
        for i, t in enumerate(zbyva):
            for r, bod in ((False, t[0]), (True, t[-1])):
                d = np.hypot(*(bod - pos)) + bod[1] * 0.6  # mírná preference horních částí
                if best is None or d < best:
                    best, bi, rev = d, i, r
        t = zbyva.pop(bi)
        t = t[::-1] if rev else t
        hotove.append(t)
        pos = t[-1]

    d = ""
    for t in hotove:
        u = t[:, 0] / W * 1000
        v = t[:, 1] / H * 1000
        d += f"M{u[0]:.0f} {v[0]:.0f}" + "".join(f"L{a:.0f} {b:.0f}" for a, b in zip(u[1:], v[1:]))
    return {"d": d, "tahu": len(hotove), "sirka_cary": round(1000 * 3 / W, 1)}


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    prah = int(sys.argv[sys.argv.index("--prah") + 1]) if "--prah" in sys.argv else 90
    slozka = ROOT / "projekty" / sys.argv[1] / "obrazky"
    for f in sorted(slozka.glob("*")):
        if f.suffix.lower() not in (".webp", ".png", ".jpg", ".jpeg"):
            continue
        cil = f.with_name(f.stem + ".tahy.json")
        if cil.exists() and "--znovu" not in sys.argv:
            continue
        t = tahy_obrazku(f, prah)
        cil.write_text(json.dumps(t), encoding="utf-8")
        print(f"{f.name}: {t['tahu']} tahů, {len(t['d']) // 1024} kB")


if __name__ == "__main__":
    main()
