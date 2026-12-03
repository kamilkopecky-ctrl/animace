#!/usr/bin/env python3
"""Návrh plátna pro animaci Pragmatika češtiny -> scena.json.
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


def bublina(cx, cy, w, h, ocasek=1):
    """Řečová bublina se zaoblenými rohy; ocasek 1 = vlevo dole, -1 = vpravo dole."""
    x0, y0, r = cx - w / 2, cy - h / 2, 20
    d = (f"M{x0 + r} {y0} h{w - 2 * r} a{r} {r} 0 0 1 {r} {r} v{h - 2 * r} a{r} {r} 0 0 1 {-r} {r} ")
    if ocasek == 1:
        d += f"h{-(w - 2 * r - 70)} l-40 35 v-35 h{-(30)} "
    else:
        d += f"h-30 v35 l-40 -35 h{-(w - 2 * r - 70)} "
    d += f"a{r} {r} 0 0 1 {-r} {-r} v{-(h - 2 * r)} a{r} {r} 0 0 1 {r} {-r} Z"
    return d


# --- střed: úvodní obrázek ---
add(id="uvod-obr", typ="obrazek", soubor="obrazky/uvod.webp", x=1600, y=640, sirka=470, vyska=480)
add(id="nadpis", typ="ramecek", text="PRAGMATIKA ČEŠTINY", x=1600, y=1000, sirka=1260, vyska=170, vel=100, barva=INK, tloustka=5)
add(id="podnadpis", typ="text", text="Jak jazyk užíváme v kontextu", x=1600, y=1150, pismo="text", vel=44, barva=INK)

# --- kapitoly ---
KAP = [
    dict(k="kontext", obr=("obrazky/kontext.webp", 300, 383), x=700, y=450, barva=ORANZ, nadpis="KONTEXT", sipka="M1300 780 Q1160 560 950 470",
         ikona=[  # špendlík na mapě + hodiny
             {"d": "M-60 40 c-50 -60 -50 -110 0 -110 c50 0 50 50 0 110 Z"},
             {"d": kruh(-60, -35, 16), "barva": ORANZ},
             {"d": kruh(70, -15, 50)},
             {"d": "M70 -15 v-32 M70 -15 h24", "barva": ORANZ},
         ],
         radky=[("def", "Význam slov závisí na tom, kdo mluví, kde a kdy."),
                ("def", "Tomuto jevu se říká deixe."),
                ("psane", "„tady“, „my“, „už běžím“")], podtrh=(2, "deixe")),
    dict(k="mluvni-akty", obr=("obrazky/mluvni-akty.webp", 380, 366), x=2500, y=450, barva=MODRA, nadpis="MLUVNÍ AKTY", sipka="M1900 780 Q2040 560 2250 470",
         ikona=[  # bublina s vykřičníkem
             {"d": bublina(0, 0, 220, 130, 1)},
             {"d": "M0 -40 v45", "barva": MODRA}, {"d": kruh(0, 30, 6), "barva": MODRA},
         ],
         radky=[("def", "Mluvením také jednáme: slibujeme, prosíme, žádáme."),
                ("psane", "„Slibuji, že přijdu.“"),
                ("psane", "„Můžeš mi podat sůl?“")]),
    dict(k="spoluprace", obr=("obrazky/podane-ruce.webp", 420, 197), x=2500, y=1380, barva=ZELENA, nadpis="SPOLUPRÁCE",
         sipka="M2020 1110 Q2100 1260 2250 1330",
         ikona=[  # seznam se čtyřmi zaškrtnutími (4 maximy)
             *[{"d": f"M-80 {-60 + i * 40} l10 12 l20 -24", "barva": ZELENA} for i in range(4)],
             *[{"d": f"M-35 {-60 + i * 40} h{120 - (i % 2) * 30}"} for i in range(4)],
         ],
         radky=[("def", "V rozhovoru se řídíme kooperačním principem."),
                ("text", "Množství, pravdivost, relevance, způsob"),
                ("def", "Co sdělíme nad rámec doslovného významu, je implikatura.")],
         podtrh=(3, "implikatura")),
    dict(k="zdvorilost", obr=("obrazky/srdce.webp", 300, 269), x=700, y=1380, barva=RUZOVA, nadpis="ZDVOŘILOST",
         sipka="M1180 1110 Q1100 1260 950 1330",
         ikona=[  # usměvavý obličej
             {"d": kruh(0, 0, 75)},
             {"d": kruh(-26, -20, 6)}, {"d": kruh(26, -20, 6)},
             {"d": "M-35 20 Q0 55 35 20", "barva": RUZOVA},
         ],
         radky=[("def", "Stejnou prosbu můžeme vyjádřit různě."),
                ("psane", "„Mohl byste mi napsat mail?“"),
                ("def", "Patří sem i volba mezi tykáním a vykáním.")], podtrh=(3, "tykáním a vykáním")),
]

for c in KAP:
    k = c["k"]
    add(id=f"{k}-sipka", typ="sipka", d=c["sipka"], tloustka=10, barva=INK)
    sirka = round(len(c["nadpis"]) * 34 + 110)
    add(id=f"{k}-pruh", typ="ramecek", text=c["nadpis"], x=c["x"], y=c["y"], sirka=sirka, vyska=100, vel=54,
        barva=c["barva"], tloustka=4)
    y = c["y"] + 105
    for i, (pismo, t) in enumerate(c["radky"]):
        vel = {"def": 34, "text": 48, "psane": 60}[pismo]
        y += vel * 1.35
        add(id=f"{k}-r{i + 1}", typ="text", text=t, x=c["x"], y=round(y),
            pismo="text" if pismo == "def" else pismo, vel=vel, barva=c["barva"] if pismo == "psane" else INK)
        y += 20 if pismo == "def" else 10
    f, w, h = c["obr"]
    c["dole"] = round(y + 40 + h)
    add(id=f"{k}-obr", typ="obrazek", soubor=f, x=c["x"], y=round(y + 40 + h / 2), sirka=w, vyska=h)
    if c.get("podtrh"):
        r, slova = c["podtrh"]
        add(id=f"{k}-podtrh", typ="podtrzeni", k=f"{k}-r{r}", cast=slova, barva=c["barva"])

# --- závěr ---
add(id="podtrzeni", typ="podtrzeni", k="podnadpis", cast="v kontextu", barva=ORANZ)
add(id="konec-diky", typ="text", text="Děkuji za pozornost", x=4000, y=820, pismo="nadpis", vel=96, barva=INK)
add(id="konec-zdroj", typ="text", text="Zdroj: Pragmatika, studijní příručka (FF UK, Karolinum 2014)", x=4000, y=920, pismo="text", vel=34, barva=INK)
add(id="konec-yt", typ="text", text="další videa: youtube.com/kopeckyk", x=4000, y=990, pismo="text", vel=46, barva=ORANZ)
add(id="konec-kk", typ="text", text="KK", x=4000, y=1120, pismo="podpis", vel=90, barva=INK)


def kam(cx, cy, w):
    return {"x": round(cx - w / 2), "y": round(cy - w * 9 / 32), "w": w}


PREHLED = {"x": 300, "y": 120, "w": 2600}
zabery = [{"id": "uvod", "hlas": "00-uvod", "kamera": kam(1600, 785, 1560), "prvky": ["uvod-obr", "nadpis", "podnadpis"]}]
for i, c in enumerate(KAP, 1):
    k = c["k"]
    zabery.append({"id": f"{k}-sipka", "kamera": PREHLED, "prvky": [f"{k}-sipka"], "pauza": 0.3})
    hore, dole = c["y"] - 60, c["dole"] + 40
    zabery.append({"id": k, "hlas": f"0{i}-{k}", "kamera": kam(c["x"], (hore + dole) / 2, max(1250, round((dole - hore) * 16 / 9))),
                   "prvky": [f"{k}-pruh"] + [f"{k}-r{j + 1}" for j in range(len(c["radky"]))]
                   + ([f"{k}-podtrh"] if c.get("podtrh") else []) + [f"{k}-obr"]})
zabery.append({"id": "prehled", "hlas": "05-zaver", "kamera": {"x": -300, "y": 10, "w": 3800}, "prvky": ["podtrzeni"]})
zabery.append({"id": "konec", "kamera": kam(4000, 960, 1250), "prvky": ["konec-diky", "konec-zdroj", "konec-yt", "konec-kk"], "pauza": 3})

scena = {
    "nazev": "Pragmatika češtiny",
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
