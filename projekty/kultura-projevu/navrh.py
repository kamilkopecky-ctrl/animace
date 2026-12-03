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
    "nazev": "Kultura mluveného projevu",
    "nadpis": "KULTURA MLUVENÉHO PROJEVU",
    "podnadpis": "Jak mluvit srozumitelně, spisovně a přiměřeně situaci",
    "obrazek": "obrazky/uvod.webp",
    "hlas_uvod": "Ema má zítra před celou třídou přednést referát. Ví, co chce říct. Ale jak to říct, aby ji ostatní "
                 "rádi poslouchali? Právě tím se zabývá kultura mluveného projevu. Patří k ní spisovná výslovnost, "
                 "přízvuk, intonace a pauzy, náš hlas, řeč těla a také zásady, jak mluvit sami před ostatními "
                 "a jak vést rozhovor. Pojďme se na to podívat postupně.",
    "kapitoly": [
        dict(nadpis="VÝSLOVNOST", podnadpis="(ORTOEPICKÁ NORMA)",
             definice="Pravidla spisovné výslovnosti.\nVyslovujeme všechny hlásky, ale ne podle písma.",
             zvyraznit=["spisovné", "výslovnosti."],
             priklady=[("jestli – ne „jesli“", "jestli"), ("vždyť – ne „dyť“", "vždyť"),
                       ("hrad [hrat], kdo [gdo]", "[hrat]")],
             obrazek="obrazky/ortoepie.webp",
             hlas="Začneme výslovností. Pravidla spisovné výslovnosti se nazývají ortoepická norma. Spisovně "
                  "vyslovujeme všechny hlásky, které do slova patří. Říkáme tedy jestli, a ne jesli, a vždyť, a ne dyť. "
                  "Zároveň ale slova nevyslovujeme přesně tak, jak se píšou. Na konci slova a ve skupinách souhlásek se "
                  "znělost přizpůsobuje. Píšeme hrad, ale říkáme hrat, píšeme kdo, ale říkáme gdo. Této změně říkáme "
                  "spodoba znělosti a je zcela spisovná."),
        dict(nadpis="PŘÍZVUK A TAKT",
             definice="V češtině je přízvuk vždy na první slabice slova.\nPředložka si přízvuk bere sama.",
             zvyraznit=["první", "slabice"],
             priklady=[("KAmarád, Učitelka", "KA"), ("NA stole, DO školy", "NA"), ("Viděl jsem ho. = jeden takt", "jeden takt")],
             obrazek="obrazky/prizvuk.webp",
             hlas="V češtině leží přízvuk vždy na první slabice slova: kamarád, učitelka, nádraží. Přízvuk na jiné "
                  "slabice zní cize. Jednoslabičná předložka si přízvuk bere sama a tvoří se slovem jeden celek: "
                  "na stole, do školy. Slovo s přízvukem spolu s krátkými slovy, která se k němu přimknou, tvoří "
                  "přízvukový takt. Věta Viděl jsem ho je tedy jediný takt."),
        dict(nadpis="DŮRAZ", podnadpis="(VĚTNÝ PŘÍZVUK)",
             definice="Nejdůležitější slovo věty vyslovíme výrazněji.",
             zvyraznit=["Nejdůležitější"],
             priklady=[("Petr přijde zítra.", "zítra"), ("Petr přijde zítra.", "Petr")],
             obrazek="obrazky/duraz.webp",
             hlas="Kromě přízvuku slovního máme i větný důraz. Slovo, které je pro sdělení nejdůležitější, "
                  "vyslovíme výrazněji. V běžné větě bývá důraz na konci: Petr přijde zítra. Tedy kdy? Zítra. "
                  "Když ale zdůrazníme jméno, říkáme, že přijde právě Petr, a ne někdo jiný. Stejná slova tak nesou "
                  "různý význam. Proto si před projevem rozmyslete, co chcete zdůraznit."),
        dict(nadpis="INTONACE", podnadpis="(MELODIE ŘEČI)",
             definice="Stoupání a klesání hlasu na konci výpovědi.",
             zvyraznit=["Stoupání", "klesání"],
             priklady=[("Prší. ↘", "↘"), ("Prší? ↗", "↗"), ("Kdy přijdeš? ↘", "↘")],
             obrazek="obrazky/intonace.webp",
             hlas="Intonace je melodie řeči, tedy stoupání a klesání hlasu. U oznamovací věty hlas na konci klesá: "
                  "Prší. Zjišťovací otázka, na kterou odpovídáme ano, nebo ne, končí stoupavě: Prší? Doplňovací otázka "
                  "s tázacím slovem, jako kdy, kdo nebo proč, ale opět klesá: Kdy přijdeš? A pozor: jednotvárná melodie "
                  "bez stoupání a klesání posluchače rychle unaví."),
        dict(nadpis="PAUZA",
             definice="Ticho, které člení řeč na smysluplné celky.\nDává čas posluchači i mluvčímu.",
             zvyraznit=["člení"],
             priklady=[("Pomilovat, nelze popravit.", "Pomilovat,"), ("Pomilovat nelze, popravit.", "nelze,")],
             obrazek="obrazky/pauza.webp",
             hlas="Pauza je chvíle ticha v řeči. Člení projev na celky, dává posluchači čas sdělení pochopit "
                  "a mluvčímu čas nadechnout se. Pauza může změnit i význam. Porovnejte: Pomilovat, nelze popravit. "
                  "A: Pomilovat nelze, popravit. Nadechujeme se proto na hranicích smyslových celků, ne uprostřed nich. "
                  "A krátká pauza před důležitou myšlenkou upoutá pozornost."),
        dict(nadpis="HLAS", podnadpis="(PARAVERBÁLNÍ PROSTŘEDKY)",
             definice="Jak řeč zní: tempo, hlasitost, výška a barva hlasu.",
             zvyraznit=["tempo,", "hlasitost,", "výška", "barva"],
             priklady=[("Ani rychle, ani pomalu.", "Ani rychle,"), ("Hlasitost podle prostoru.", "podle prostoru."),
                       ("Barva hlasu prozradí emoce.", "emoce.")],
             obrazek="obrazky/hlas.webp",
             hlas="Posluchači nevnímají jen slova, ale i to, jak zní náš hlas. Tempu, hlasitosti, výšce a barvě hlasu "
                  "říkáme paraverbální prostředky. Příliš rychlá řeč je nesrozumitelná, příliš pomalá nudí. Hlasitost "
                  "přizpůsobíme prostoru a počtu posluchačů. Barva hlasu prozradí naše emoce, třeba radost, nejistotu "
                  "nebo únavu. Pomáhá zřetelná artikulace a klidné dýchání."),
        dict(nadpis="ŘEČ TĚLA", podnadpis="(NEVERBÁLNÍ PROSTŘEDKY)",
             definice="Mimika, gesta, oční kontakt, postoj a vzdálenost.",
             zvyraznit=["Mimika,", "gesta,", "oční", "kontakt,"],
             priklady=[("Pohled do očí posluchačů", "do očí"), ("Gesta slova doprovázejí", "doprovázejí"),
                       ("Tělo říká totéž co slova", "totéž")],
             obrazek="obrazky/gesta.webp",
             hlas="Mluvíme i celým tělem. Neverbální prostředky jsou mimika, gesta, oční kontakt, postoj těla "
                  "a vzdálenost mezi lidmi. Úsměv a pohled do očí posluchačů navazují kontakt. Gesta mají slova "
                  "doprovázet, ne je přehlušit. Ruce v kapsách nebo zkřížené na prsou působí uzavřeně. Řeč těla by "
                  "měla odpovídat tomu, co říkáme slovy. Jinak nám posluchači přestanou věřit."),
        dict(nadpis="MONOLOG", podnadpis="(MLUVÍ JEDEN)",
             definice="Referát, výklad, proslov.\nPotřebuje přípravu a jasnou stavbu.",
             zvyraznit=["přípravu"],
             priklady=[("úvod – jádro – závěr", "úvod – jádro – závěr"), ("spisovná a srozumitelná slova", "srozumitelná"),
                       ("bez „ehm“, „jako“, „prostě“", "bez")],
             obrazek="obrazky/monolog.webp",
             hlas="Při monologu mluví jeden a ostatní poslouchají. Může to být referát, výklad nebo proslov. "
                  "Takový projev je třeba připravit: promyslet, co chceme sdělit, a sestavit osnovu s úvodem, jádrem "
                  "a závěrem. Stejně důležité jsou verbální prostředky, tedy volba slov. Volíme slova spisovná "
                  "a srozumitelná a vyhýbáme se vycpávkám jako ehm, jako nebo prostě. A hlídáme si čas."),
        dict(nadpis="DIALOG", podnadpis="(MLUVČÍ SE STŘÍDAJÍ)",
             definice="Rozhovor stojí na střídání replik a naslouchání.",
             zvyraznit=["naslouchání."],
             priklady=[("Nechám druhého domluvit.", "domluvit."), ("Reaguji na to, co řekl.", "Reaguji"),
                       ("Když nerozumím, zeptám se.", "zeptám se.")],
             obrazek="obrazky/dialog.webp",
             hlas="V dialogu se mluvčí střídají v replikách a kultivovaný rozhovor stojí na naslouchání. Druhého "
                  "necháme domluvit a neskáčeme mu do řeči. Reagujeme na to, co řekl, a když něčemu nerozumíme, "
                  "zeptáme se. Střídání replik řídí i drobné signály: pohled, pokývnutí nebo krátká pauza. Dobrý partner "
                  "v rozhovoru nemluví nejvíc, ale nejvíc vnímá."),
        dict(nadpis="HODNOCENÍ", podnadpis="(PROJEV ŽÁKŮ VE ŠKOLE)",
             definice="Kritéria předem: obsah, stavba, jazyk,\nvýslovnost a řeč těla.",
             zvyraznit=["Kritéria", "předem:"],
             priklady=[("Nejdřív ocenit, co se povedlo.", "ocenit,"), ("Konkrétní rada: „V závěru zpomal.“", "Konkrétní rada:"),
                       ("Sebehodnocení i hodnocení spolužáky", "Sebehodnocení")],
             obrazek="obrazky/hodnoceni.webp",
             hlas="Ve škole se mluvený projev žáků rozvíjí a hodnotí. Kritéria je dobré znát předem: obsah, stavba, "
                  "jazyk, výslovnost i řeč těla. Zpětná vazba začíná tím, co se povedlo, a pokračuje konkrétní radou, "
                  "třeba: v závěru zpomal. Pomáhá i sebehodnocení a hodnocení spolužáky. Žáci se tak učí, že dobrý "
                  "projev není jen talent, ale dovednost, kterou lze trénovat."),
    ],
    "hlas_zaver": "Zapamatujme si: kultivovaný projev je srozumitelný, spisovně vyslovený a přiměřený situaci. "
                  "Tvoří ho slova, hlas i tělo. A stejně jako Ema to zvládne každý, kdo se na projev připraví "
                  "a trénuje.",
    "e_bezpeci": None,
    "styl_nadpisu": "obdelnik",
    "tloustka_okraje": 10,   # tučný okraj barevných obdélníků (Kamil, 3. 12.)
    "zdroje": ["Okruhy SZZ ČJL (Bc.): Zvuková rovina jazyka a mluvený projev"],
}
# =======================================================================================

prvky, zabery = [], []


def nbsp(t):
    """Jednopísmenné předložky a spojky nenechávat na konci řádku."""
    import re
    return re.sub(r"(?<![\w])([vzksouaiVZKSOUAI]) ", "\\1\u00a0", t)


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
RX, RY = 2450, 1350   # mřížka 4 × 3 (Kamil chce víc místa mezi kapitolami)
SX, SY = 1500, 1300
MRIZKA = [(0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (2, 2), (1, 2), (0, 2), (0, 1)]  # po směru hodin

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
    gc, gr = MRIZKA[i]
    x, y = CX + (gc - 1.5) * SX, CY + (gr - 1) * SY
    vyska_bloku = 105 + 34 * 1.35 * len(c["definice"].split("\n")) + 20 + len(c.get("priklady", [])) * 48 * 1.35 + (330 if c.get("obrazek") else 0)
    # horní kapitoly celým blokem nad elipsu (šipka míří na spodní okraj), dolní nadpisem pod ni
    x, y = round(x), round(y - vyska_bloku / 2 + 60)
    barva = c.get("barva") or BARVY[i % len(BARVY)]
    k = f"k{i + 1}"
    if TEMA.get("styl_nadpisu", "obdelnik") == "obdelnik":
        sir = max(sirka_ramecku(c["nadpis"], 50), sirka_ramecku(c.get("podnadpis") or "", 31))
        ids = [add(id=f"{k}-nadpis", typ="pruh", text=c["nadpis"], podtext=c.get("podnadpis") or None, x=x,
                   y=y + (12 if c.get("podnadpis") else 0), sirka=sir, vyska=124 if c.get("podnadpis") else 100, vel=50,
                   barva=barva, tloustka=TEMA.get("tloustka_okraje"))]
        yy = y + 105 + (24 if c.get("podnadpis") else 0) + 34 * 1.35
    else:
        ids = [add(id=f"{k}-nadpis", typ="ramecek", text=c["nadpis"], x=x, y=y, sirka=sirka_ramecku(c["nadpis"]),
                   vyska=100, vel=54, barva=barva, tloustka=4)]
        yy = y + 105 + 34 * 1.35
    for r, radek in enumerate(c["definice"].split("\n")):
        if r:
            yy += 34 * 1.35
        d = dict(id=f"{k}-def" + (f"{r + 1}" if r else ""), typ="text", text=nbsp(radek), x=x, y=round(yy),
                 pismo="text", vel=34, barva=INK)
        if c.get("zvyraznit"):
            d.update(zvyrazni=c["zvyraznit"], barva_zvyrazneni="#d91b26", zvyrazneni_tucne=True)
        ids.append(add(**d))
    yy += 20
    for j, (veta, podtrh) in enumerate(c.get("priklady", [])):
        yy += 48 * 1.35
        ids.append(add(id=f"{k}-p{j + 1}", typ="text", text=nbsp(veta), x=x, y=round(yy), pismo="pacifico", vel=44, barva=barva))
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
    sx, sy = CX + ux * 900, CY + uy * 260   # start mimo široký hlavní nadpis
    mx, my = (sx + ex) / 2 - uy * 90, (sy + ey) / 2 + ux * 90
    add(id=f"{k}-sipka", typ="sipka", d=f"M{sx:.0f} {sy:.0f} Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}", tloustka=10, barva=INK)
    zabery.append({"id": f"{k}-sipka", "kamera": PREHLED, "prvky": [f"{k}-sipka"], "pauza": 0.3})
    zabery.append({"id": k, "hlas": hlas(i + 1, k, c["hlas"]), "kamera": kam(x, (y - 80 + yy + 20) / 2, max(1250, round((yy - y + 180) * 16 / 9))), "prvky": ids})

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
