#!/usr/bin/env python3
"""ŠABLONA první návrh plátna animace -> scena.json + hlas/*.txt

Nová animace: ./tools/nova_animace.sh <nazev>  (zkopíruje tuto šablonu do projekty/<nazev>/)
Pak vyplň slovník TEMA níže (jen ze zdroje!) a spusť:  python3 projekty/<nazev>/navrh.py
Další úpravy dělá Kamil v editoru (tools/prehravac); upravenou scénu pošle jako scena.json.

Styl podle styl/STYL.md: myšlenková mapa, hlavní nadpis v černém rámečku s ilustrací, kapitoly kolem dokola
(rámeček s barevným nadpisem → malá definice → větší příklady s podtržením → obrázek), velké tlusté šipky,
kamera najede do každé kapitoly, na konci přehled celé mapy a závěrečný záběr.
Délka: aspoň 5 minut → 6–10 kapitol, cca 650–750 slov mluveného slova.
"""
import json
import math
from pathlib import Path

DIR = Path(__file__).resolve().parent
INK = "#1a1a1a"
BARVY = ["#f15a29", "#507dbf", "#5fbb46", "#ee3483", "#4f2b83", "#d91b26", "#8a5a2b", "#0f8b8d", "#b2192a", "#2b7a3d"]

# ======================= VYPLNIT (obsah jen ze zadaného zdroje) =======================
TEMA = {
    "nazev": "Název animace",
    "nadpis": "HLAVNÍ NADPIS",                       # do černého rámečku uprostřed
    "podnadpis": "Krátké vysvětlení pod nadpisem.",
    "obrazek": None,                                 # např. "obrazky/uvod.webp" (ústřední ilustrace)
    "hlas_uvod": "Úvodní věty mluveného slova.",
    "kapitoly": [
        # nadpis (VERZÁLKY), definice (malé písmo), příklady [(věta, podtržená část nebo None)],
        # obrazek (obrazky/....webp nebo None), hlas (mluvené slovo k této kapitole)
        # volitelně: podnadpis (menší řádek v obdélníku, např. anglický termín), zvyraznit (slova definice červeně a tučně)
        dict(nadpis="KAPITOLA 1", podnadpis="(PODNADPIS)", definice="Krátká definice z textu.", zvyraznit=["definice"],
             priklady=[("Příklad s podtrženou částí.", "podtrženou částí")],
             obrazek=None, hlas="Mluvené slovo ke kapitole 1."),
        dict(nadpis="KAPITOLA 2", definice="Krátká definice z textu.",
             priklady=[("Další příklad.", None)], obrazek=None, hlas="Mluvené slovo ke kapitole 2."),
    ],
    "hlas_zaver": "Shrnutí na závěr (při oddálení na celou mapu).",
    "e_bezpeci": None,  # pro E-Bezpečí hlavní odkaz tématu, např. "E-BEZPECI.CZ/PRORODICE"
    # nadpisy kapitol: "obdelnik" = vyplněný barevný obdélník s bílým textem (a podnadpisem), "ramecek" = bílý rámeček
    "styl_nadpisu": "obdelnik",
    # zdroje na závěrečný slajd: jen „Autor: Název“, bez nakladatelství a roku (ty patří do popisku videa)
    "zdroje": ["Autor Příjmení: Název knihy"],
}
# =======================================================================================

prvky, zabery = [], []


def add(**p):
    prvky.append(p)
    return p["id"]


def kam(cx, cy, w):
    return {"x": round(cx - w / 2), "y": round(cy - w * 9 / 32), "w": w}


def sirka_ramecku(text, vel=54):
    return round(len(text) * vel * 0.63 + 110)


def hlas(idx, nazev, text):
    """Text mluveného slova -> hlas/NN-nazev.txt (nepřepisuje už existující soubor)."""
    hid = f"{idx:02d}-{nazev}"
    f = DIR / "hlas" / f"{hid}.txt"
    f.parent.mkdir(exist_ok=True)
    if not f.exists():
        f.write_text(text.strip() + "\n", encoding="utf-8")
    return hid


# --- rozvržení: střed a kapitoly po elipse kolem něj ---
K = TEMA["kapitoly"]
n = len(K)
CX, CY = 2400, 1500
RX, RY = 1550 + 60 * max(0, n - 6), 950 + 40 * max(0, n - 6)

# --- střed ---
stred = []
if TEMA["obrazek"]:
    stred.append(add(id="uvod-obr", typ="obrazek", soubor=TEMA["obrazek"], x=CX, y=CY - 300, sirka=640, vyska=420))
stred.append(add(id="nadpis", typ="ramecek", text=TEMA["nadpis"], x=CX, y=CY,
                 sirka=max(700, sirka_ramecku(TEMA["nadpis"], 100)), vyska=170, vel=100, barva=INK, tloustka=5))
stred.append(add(id="podnadpis", typ="text", text=TEMA["podnadpis"], x=CX, y=CY + 150, pismo="text", vel=42, barva=INK))
zabery.append({"id": "uvod", "hlas": hlas(0, "uvod", TEMA["hlas_uvod"]), "kamera": kam(CX, CY - 80, 1500), "prvky": stred})

PREHLED = kam(CX, CY, 2 * RX + 1400)
for i, c in enumerate(K):
    a = -math.pi / 2 - math.pi / n + 2 * math.pi * i / n          # první kapitola vlevo nahoře, pak po směru hodin
    x, y = CX + RX * math.cos(a), CY + RY * math.sin(a)
    vyska_bloku = 105 + 34 * 1.35 + 20 + len(c.get("priklady", [])) * 48 * 1.35 + (330 if c.get("obrazek") else 0)
    # horní kapitoly celým blokem nad elipsu (šipka míří na spodní okraj), dolní nadpisem pod ni
    x, y = round(x), round(y - vyska_bloku + 60 if math.sin(a) < -0.2 else y - 60)
    barva = c.get("barva") or BARVY[i % len(BARVY)]
    k = f"k{i + 1}"
    if TEMA.get("styl_nadpisu", "obdelnik") == "obdelnik":
        sir = max(sirka_ramecku(c["nadpis"], 50), sirka_ramecku(c.get("podnadpis") or "", 31))
        ids = [add(id=f"{k}-nadpis", typ="pruh", text=c["nadpis"], podtext=c.get("podnadpis") or None, x=x,
                   y=y + (12 if c.get("podnadpis") else 0), sirka=sir, vyska=124 if c.get("podnadpis") else 100, vel=50,
                   barva=barva)]
        yy = y + 105 + (24 if c.get("podnadpis") else 0) + 34 * 1.35
    else:
        ids = [add(id=f"{k}-nadpis", typ="ramecek", text=c["nadpis"], x=x, y=y, sirka=sirka_ramecku(c["nadpis"]),
                   vyska=100, vel=54, barva=barva, tloustka=4)]
        yy = y + 105 + 34 * 1.35
    d = dict(id=f"{k}-def", typ="text", text=c["definice"], x=x, y=round(yy), pismo="text", vel=34, barva=INK)
    if c.get("zvyraznit"):
        d.update(zvyrazni=c["zvyraznit"], barva_zvyrazneni="#d91b26", zvyrazneni_tucne=True)
    ids.append(add(**d))
    yy += 20
    for j, (veta, podtrh) in enumerate(c.get("priklady", [])):
        yy += 48 * 1.35
        ids.append(add(id=f"{k}-p{j + 1}", typ="text", text=veta, x=x, y=round(yy), pismo="text", vel=48, barva=INK))
        if podtrh:
            ids.append(add(id=f"{k}-p{j + 1}-podtrh", typ="podtrzeni", k=f"{k}-p{j + 1}", cast=podtrh, barva=barva))
    if c.get("obrazek"):
        ids.append(add(id=f"{k}-obr", typ="obrazek", soubor=c["obrazek"], x=x, y=round(yy + 190), sirka=380, vyska=280))
        yy += 330
    # šipka ze středu ke kapitole: končí kousek před nejbližším okrajem bloku kapitoly
    bx0, bx1 = x - 330, x + 330
    by0, by1 = y - 60, yy + 30
    bcx, bcy = x, (by0 + by1) / 2
    dx, dy = CX - bcx, CY - bcy
    t = min(abs((bx1 - bcx) / dx) if dx else 9e9, abs((by1 - bcy) / dy) if dy else 9e9)
    L = math.hypot(dx, dy)
    ex, ey = bcx + dx * t + dx / L * 70, bcy + dy * t + dy / L * 70
    ux, uy = (ex - CX) / math.hypot(ex - CX, ey - CY), (ey - CY) / math.hypot(ex - CX, ey - CY)
    sx, sy = CX + ux * 520, CY + uy * 240
    mx, my = (sx + ex) / 2 - uy * 90, (sy + ey) / 2 + ux * 90
    add(id=f"{k}-sipka", typ="sipka", d=f"M{sx:.0f} {sy:.0f} Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}", tloustka=10, barva=INK)
    zabery.append({"id": f"{k}-sipka", "kamera": PREHLED, "prvky": [f"{k}-sipka"], "pauza": 0.3})
    zabery.append({"id": k, "hlas": hlas(i + 1, k, c["hlas"]), "kamera": kam(x, (y - 60 + yy) / 2, 1250), "prvky": ids})

# --- přehled celé mapy + závěr ---
zabery.append({"id": "prehled", "hlas": hlas(n + 1, "zaver", TEMA["hlas_zaver"]), "kamera": PREHLED, "prvky": []})
ZX = CX + RX + 1500
# --- závěrečný slajd (stejný ve všech animacích, mění se jen zdroje) ---
import shutil
(DIR / "obrazky").mkdir(exist_ok=True)
if not (DIR / "obrazky" / "kamil.webp").exists():
    shutil.copy(DIR.parent.parent / "assets" / "kamil.webp", DIR / "obrazky" / "kamil.webp")
KW, KH = 520, 363  # assets/kamil.webp (1000 × 698)
konec = [add(id="konec-ohen-l", typ="ohnostroj", x=ZX - 570, y=CY - 60, sirka=340, vyska=640, pocet=3, polomer=140),
         add(id="konec-ohen-p", typ="ohnostroj", x=ZX + 570, y=CY - 60, sirka=340, vyska=640, pocet=3, polomer=140),
         add(id="konec-diky", typ="text", text="Děkuji za pozornost", x=ZX, y=CY - 270, pismo="nadpis", vel=96, barva=INK),
         add(id="konec-kamil", typ="obrazek", soubor="obrazky/kamil.webp", x=ZX, y=round(CY - 200 + KH / 2), sirka=KW,
             vyska=KH)]
Y = CY - 200 + KH
if TEMA["e_bezpeci"]:
    konec += [
        add(id="konec-odkaz", typ="text", text=TEMA["e_bezpeci"], x=ZX, y=Y + 75, pismo="nadpis", vel=56, barva=BARVY[0]),
        add(id="konec-prac1", typ="text", text="E-Bezpečí, pracoviště Institutu výzkumu a vzdělávání v oblasti digitálních",
            x=ZX, y=Y + 130, pismo="text", vel=28, barva=INK),
        add(id="konec-prac2", typ="text", text="technologií a kyberbezpečnosti, Pedagogická fakulta Univerzity Palackého v Olomouci",
            x=ZX, y=Y + 168, pismo="text", vel=28, barva=INK),
        add(id="konec-inst", typ="text", text="INSTITUT.UPOL.CZ", x=ZX, y=Y + 220, pismo="nadpis", vel=36, barva=INK),
    ]
else:
    konec += [
        add(id="konec-yt1", typ="text", text="Další vzdělávací videa najdete na:", x=ZX, y=Y + 80, pismo="text", vel=44,
            barva=INK),
        add(id="konec-yt", typ="text", text="youtube.com/kopeckyk", x=ZX, y=Y + 150, pismo="nadpis", vel=56, barva=BARVY[0]),
    ]
if TEMA.get("zdroje"):
    konec.append(add(id="konec-zdroj", typ="text", text=("Zdroj: " if len(TEMA["zdroje"]) == 1 else "Zdroje: ")
                     + " · ".join(TEMA["zdroje"]), x=ZX, y=CY + 395, pismo="text", vel=30, barva=INK))
zabery.append({"id": "konec", "kamera": kam(ZX, CY + 40, 1500), "prvky": konec, "pauza": 6})

scena = {
    "nazev": TEMA["nazev"],
    "format": {"sirka": 1920, "vyska": 1080, "fps": 30},
    "pozadi": "#ffffff",
    "ruka": "pero2",
    "velikost_ruky": 0.54,
    "chveni_ruky": 1.0,
    "hudba": {"soubor": "learning-together.mp3", "hlasitost": 0.25, "pod_hlasem": 0.11},
    "odkaz": "www.kopeckykamil.cz",
    "prejezd": 1.0,
    "prvky": prvky,
    "zabery": zabery,
}
(DIR / "scena.json").write_text(json.dumps(scena, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(prvky)} prvků, {len(zabery)} záběrů, {n} kapitol -> {DIR / 'scena.json'}")
