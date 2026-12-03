#!/usr/bin/env python3
"""První návrh plátna pro cvičnou animaci Silné heslo -> scena.json.
Další úpravy se dělají v editoru (tools/prehravac), ten ukládá přímo scena.json."""
import json
from pathlib import Path

INK = "#1a1a1a"
ORANZ, MODRA, ZELENA, RUZOVA = "#f15a29", "#507dbf", "#5fbb46", "#ee3483"


def vlnka(x1, y, x2, amp=3, krok=110):
    """Rovná, jen mírně zvlněná čára (podtržení, spojnice) – jako tažená rukou."""
    n = max(2, round((x2 - x1) / krok)); d = f"M{x1} {y}"
    for i in range(1, n + 1):
        x = x1 + (x2 - x1) * i / n; cx = x - (x2 - x1) / n / 2
        d += f" Q{cx:.0f} {y + (amp if i % 2 else -amp)} {x:.0f} {y}"
    return d


def kruh(cx, cy, r):
    return f"M{cx - r} {cy} a{r} {r} 0 1 0 {2 * r} 0 a{r} {r} 0 1 0 {-2 * r} 0"


def klic(dx, dy, zuby):
    d = kruh(dx - 60, dy, 22) + f" M{dx - 38} {dy} h112"
    for zx, zl in zuby:
        d += f" M{dx + zx} {dy} v{zl}"
    return d


prvky = []


def add(**p):
    prvky.append(p)
    return p["id"]


# --- střed ---
add(id="zamek", typ="kresba", x=1600, y=650, mer=2.2, cary=[
    {"d": "M-75 -5 h150 v115 h-150 Z"},
    {"d": "M-48 -5 v-45 a48 48 0 0 1 96 0 v45"},
    {"d": kruh(0, 38, 13), "barva": ORANZ},
    {"d": "M0 51 v28", "barva": ORANZ},
])
add(id="nadpis", typ="ramecek", text="SILNÉ HESLO", x=1600, y=1000, sirka=900, vyska=170, vel=110, barva=INK, tloustka=5)
add(id="podnadpis", typ="text", text="Jak ochránit svůj účet?", x=1600, y=1150, pismo="text", vel=44, barva=INK)

# --- kapitoly ---
KAP = [
    dict(k="delka", x=700, y=450, barva=ORANZ, nadpis="DÉLKA", sipka="M1280 640 Q1190 585 1135 525",
         ikona=[
             {"d": "M-130 -35 h260 v70 h-260 Z"},
             *[{"d": kruh(-95 + i * 38, 0, 9), "barva": ORANZ} for i in range(6)],
             {"d": "M-130 65 h260"}, {"d": "M-112 53 l-18 12 l18 12"}, {"d": "M112 53 l18 12 l-18 12"},
         ],
         radky=[("def", "Čím delší heslo, tím hůř se prolamuje."), ("text", "Aspoň 12 znaků, ideálně víc.")], podtrh=(2, "12 znaků")),
    dict(k="veta", x=2500, y=450, barva=MODRA, nadpis="CELÁ VĚTA", sipka="M1920 640 Q2010 585 2065 525",
         ikona=[
             {"d": "M-110 -70 h220 a20 20 0 0 1 20 20 v80 a20 20 0 0 1 -20 20 h-130 l-45 38 v-38 h-45 "
                   "a20 20 0 0 1 -20 -20 v-80 a20 20 0 0 1 20 -20 Z"},
             {"d": "M-85 -30 h170", "barva": MODRA}, {"d": "M-85 5 h120", "barva": MODRA},
         ],
         radky=[("def", "Místo jednoho slova použij celou větu:"), ("psane", "kocour jí rohlík na střeše")]),
    dict(k="kazdy-ucet", x=2500, y=1380, barva=ZELENA, nadpis="PRO KAŽDÝ ÚČET JINÉ",
         sipka="M1920 1150 Q2010 1205 2065 1265",
         ikona=[
             {"d": klic(0, -60, [(52, 22), (70, 14)])},
             {"d": klic(0, 0, [(44, 14), (60, 24), (76, 12)]), "barva": ZELENA},
             {"d": klic(0, 60, [(50, 18), (72, 22)])},
         ],
         radky=[("def", "Když jedno unikne, ostatní jsou v bezpečí."), ("text", "Pomůže správce hesel.")], podtrh=(2, "správce hesel")),
    dict(k="dvoufazove", x=700, y=1380, barva=RUZOVA, nadpis="DVOUFÁZOVÉ OVĚŘENÍ",
         sipka="M1280 1150 Q1190 1205 1135 1265",
         ikona=[
             {"d": "M-55 -95 h110 a14 14 0 0 1 14 14 v172 a14 14 0 0 1 -14 14 h-110 "
                   "a14 14 0 0 1 -14 -14 v-172 a14 14 0 0 1 14 -14 Z"},
             {"d": "M-20 -80 h40"}, {"d": kruh(0, 78, 7)},
             {"d": "M-30 0 l20 22 l42 -48", "barva": RUZOVA},
         ],
         radky=[("def", "Kromě hesla zadáš i kód z mobilu."), ("text", "Samotné heslo útočníkovi nestačí.")], podtrh=(2, "nestačí")),
]

for c in KAP:
    k = c["k"]
    add(id=f"{k}-sipka", typ="sipka", d=c["sipka"], tloustka=6, barva=INK)
    sirka = round(len(c["nadpis"]) * 34 + 110)
    add(id=f"{k}-pruh", typ="ramecek", text=c["nadpis"], x=c["x"], y=c["y"], sirka=sirka, vyska=100, vel=54,
        barva=c["barva"], tloustka=4)
    y = c["y"] + 105
    for i, (pismo, t) in enumerate(c["radky"]):
        vel = {"def": 34, "text": 48, "psane": 60}[pismo]
        y += vel * 1.35
        add(id=f"{k}-r{i + 1}", typ="text", text=t, x=c["x"], y=round(y),
            pismo="text" if pismo == "def" else pismo, vel=vel, barva=c["barva"] if pismo == "psane" else INK)
        if pismo == "def":
            y += 20
    add(id=f"{k}-ikona", typ="kresba", x=c["x"], y=round(y + 150), mer=0.9, cary=c["ikona"])
    if c.get("podtrh"):
        r, slova = c["podtrh"]
        add(id=f"{k}-podtrh", typ="podtrzeni", k=f"{k}-r{r}", cast=slova, barva=c["barva"])

# --- závěr ---
add(id="podtrzeni", typ="podtrzeni", k="podnadpis", cast="svůj účet", barva=ORANZ)
add(id="konec-diky", typ="text", text="Děkuji za pozornost", x=4000, y=820, pismo="nadpis", vel=96, barva=INK)
add(id="konec-yt", typ="text", text="další videa: youtube.com/kopeckyk", x=4000, y=920, pismo="text", vel=46, barva=ORANZ)
add(id="konec-kk", typ="text", text="KK", x=4000, y=1060, pismo="podpis", vel=90, barva=INK)


def kam(cx, cy, w):
    return {"x": round(cx - w / 2), "y": round(cy - w * 9 / 32), "w": w}


PREHLED = {"x": 300, "y": 120, "w": 2600}
zabery = [{"id": "uvod", "hlas": "00-uvod", "kamera": kam(1600, 800, 1400), "prvky": ["zamek", "nadpis", "podnadpis"]}]
for i, c in enumerate(KAP, 1):
    k = c["k"]
    zabery.append({"id": f"{k}-sipka", "kamera": PREHLED, "prvky": [f"{k}-sipka"], "pauza": 0.3})
    zabery.append({"id": k, "hlas": f"0{i}-{k}", "kamera": kam(c["x"], c["y"] + 190, 1150),
                   "prvky": [f"{k}-pruh"] + [f"{k}-r{j + 1}" for j in range(len(c["radky"]))]
                   + ([f"{k}-podtrh"] if c.get("podtrh") else []) + [f"{k}-ikona"]})
zabery.append({"id": "prehled", "hlas": "05-zaver", "kamera": {"x": 0, "y": 0, "w": 3200}, "prvky": ["podtrzeni"]})
zabery.append({"id": "konec", "kamera": kam(4000, 930, 1150), "prvky": ["konec-diky", "konec-yt", "konec-kk"], "pauza": 3})

scena = {
    "nazev": "Silné heslo (cvičná animace)",
    "format": {"sirka": 1920, "vyska": 1080, "fps": 30},
    "pozadi": "#ffffff",
    "ruka": "pero2",
    "velikost_ruky": 0.54,
    "chveni_ruky": 1.0,
    "odkaz": "www.kopeckykamil.cz",
    "prejezd": 1.0,
    "prvky": prvky,
    "zabery": zabery,
}
Path(__file__).with_name("scena.json").write_text(json.dumps(scena, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(prvky), "prvků,", len(zabery), "záběrů")
