#!/usr/bin/env python3
"""Návrh plátna: PRAGMATIKA ČEŠTINY (rozšířená verze, cca 8 minut) -> scena.json + hlas/*.txt

Zdroj: Lucie Saicová Římalová, Pragmatika (Karolinum 2014),
https://ucjtk.ff.cuni.cz/wp-content/uploads/sites/57/2015/11/pragmatika.pdf
Dějová nit (zadání Kamila): třída plánuje školní výlet – Tereza, Ondra, Marek, Ema, paní učitelka.

Rozvržení: mřížka 3 × 3, uprostřed úvod, kolem dokola 7 kapitol + závěr (po směru hodin od levého horního).
Každá kapitola má dvě poloviny (A, B) = dva záběry kamery a dva úseky mluveného slova.
Další úpravy dělá Kamil v editoru; po nich se scena.json už negeneruje znovu z tohoto souboru.
"""
import json
import math
from pathlib import Path

from PIL import Image

DIR = Path(__file__).resolve().parent
INK = "#1a1a1a"
ORANZ, MODRA, ZELENA, RUZOVA, FIALOVA, CERVENA, TYRKYS, HNEDA = (
    "#f15a29", "#507dbf", "#2e8b2e", "#ee3483", "#4f2b83", "#d91b26", "#0f8b8d", "#8a5a2b")

prvky, zabery = [], []
HLAS = {}


def add(**p):
    prvky.append(p)
    return p["id"]


def kam(cx, cy, w):
    return {"x": round(cx - w / 2), "y": round(cy - w * 9 / 32), "w": round(w)}


def kam_box(b, minw=1150, okraj=1.12, nahore=False):
    """Záběr na box; nahore=True: horní okraj boxu kousek pod horním okrajem záběru (nevidět obsah nad ním)."""
    x0, y0, x1, y1 = b
    w = max(minw, (x1 - x0) * okraj, (y1 - y0) * okraj * 16 / 9)
    cy = y0 - 40 + w * 9 / 32 if nahore else (y0 + y1) / 2
    return kam((x0 + x1) / 2, cy, w)


SIRKA_ZNAKU = {"text": 0.54, "psane": 0.44, "nadpis": 0.64}


def zalom(text, vel, maxw, pismo):
    """Ruční zalomení textu do řádků (přehrávač píše jen jednořádkové texty)."""
    na_radek = max(8, int(maxw / (vel * SIRKA_ZNAKU[pismo])))
    radky, r = [], ""
    for slovo in text.split():
        if r and len(r) + 1 + len(slovo) > na_radek:
            # jednopísmenné předložky a spojky (v, z, k, s, o, u, a, i) nenechávat na konci řádku
            *zbytek, posl = r.split(" ")
            if zbytek and len(posl) == 1 and posl.lower() in "vzksouai":
                radky.append(" ".join(zbytek))
                r = f"{posl} {slovo}"
            else:
                radky.append(r)
                r = slovo
        else:
            r = f"{r} {slovo}".strip()
    if r:
        radky.append(r)
    return radky


def velikost_obrazku(soubor, maxw, maxh):
    w, h = Image.open(DIR / soubor).size
    k = min(maxw / w, maxh / h)
    return round(w * k), round(h * k)


# styly řádků: (písmo, velikost, barva None = barva kapitoly)
STYL = {
    "def": ("text", 44, INK),      # krátká definice / vysvětlení
    "tx": ("text", 50, INK),       # důležitý text
    "pr": ("psane", 64, None),     # příklad (replika postavy) psacím písmem
    "lbl": ("nadpis", 48, None),   # štítek VERZÁLKAMI
}


def blok_textu(pref, polozky, x, y, maxw, barva):
    """Vypíše položky pod sebe od y. polozka = (styl, text[, podtržená část]). Vrací (ids, spodní y, šířka)."""
    ids, sirka = [], 0
    for i, pol in enumerate(polozky):
        st, text = pol[0], pol[1]
        podtrh = pol[2] if len(pol) > 2 else None
        barva_podtrhu = pol[3] if len(pol) > 3 else barva
        pismo, vel, b = STYL[st]
        b = (pol[4] if len(pol) > 4 else None) or b or barva
        y += vel * 1.0
        for j, radek in enumerate(zalom(text, vel, maxw, pismo)):
            if j:
                y += vel * 1.25
            pid = add(id=f"{pref}-t{i + 1}{'' if not j else '-' + str(j + 1)}", typ="text", text=radek, x=round(x),
                      y=round(y), pismo=pismo, vel=vel, barva=b)
            ids.append(pid)
            sirka = max(sirka, len(radek) * vel * SIRKA_ZNAKU[pismo])
            if podtrh and podtrh in radek:
                ids.append(add(id=f"{pid}-podtrh", typ="podtrzeni", k=pid, cast=podtrh, barva=barva_podtrhu))
                podtrh = None
        y += vel * 0.45
    return ids, y, sirka


def polovina(pref, x0, y0, barva, texty, obrazek=None, rozlozeni="vedle", sirka_textu=760):
    """Polovina kapitoly: texty vlevo a obrázek vpravo ("vedle"), nebo obrázek pod texty ("pod")."""
    ids = []
    if rozlozeni == "vedle" and obrazek:
        tx0 = x0 - 300 - (sirka_textu - 760) / 2
        t_ids, ty, _ = blok_textu(pref, texty, tx0, y0, sirka_textu, barva)
        ow, oh = velikost_obrazku(obrazek, 500, 480)
        oy = y0 + max(oh / 2 + 10, (ty - y0) / 2)
        ids = t_ids + [add(id=f"{pref}-obr", typ="obrazek", soubor=obrazek, x=x0 + 400, y=round(oy), sirka=ow, vyska=oh)]
        spodek = max(ty, oy + oh / 2)
        box = (tx0 - sirka_textu / 2 - 40, y0 - 20, x0 + 400 + max(ow, 300) / 2 + 40, spodek + 30)
    else:
        t_ids, ty, sirka = blok_textu(pref, texty, x0, y0, 1000, barva)
        ids = t_ids
        spodek = ty
        ow = 0
        if obrazek:
            ow, oh = velikost_obrazku(obrazek, 1300, 440)
            ids.append(add(id=f"{pref}-obr", typ="obrazek", soubor=obrazek, x=x0, y=round(ty + 20 + oh / 2), sirka=ow, vyska=oh))
            spodek = ty + 20 + oh
        pul = max(sirka, ow) / 2 + 50
        box = (x0 - pul, y0 - 20, x0 + pul, spodek + 30)
    return ids, spodek, box


# ============================== OBSAH (scénář) ==============================
KAPITOLY = [
    dict(k="mluvime", nadpis="JAK SPOLU MLUVÍME", barva=ORANZ,
         a=dict(texty=[("tx", "Každé sdělení má obsahovou a vztahovou stránku."),
                       ("def", "Obsah: co říkáme. Vztah: jak to máme brát a jaký k sobě máme vztah."),
                       ("pr", "„No, to jsi dorazil brzo.“", "brzo"),
                       ("def", "Marek to myslí ironicky, Ondra to vezme doslova.")],
                obrazek="obrazky/pozde.webp"),
         b=dict(texty=[("tx", "Působí i tón hlasu, mimika, gesta, pohled a vzdálenost."),
                       ("def", "I mlčení nebo odvrácený pohled si ostatní mohou nějak vyložit."),
                       ("lbl", "VŽDY ROZHODUJE SITUACE")],
                obrazek="obrazky/odvraceny-pohled.webp"),
         hlas_a="Když spolu mluvíme, nepředáváme si jen informace. Každé sdělení má stránku obsahovou, tedy co "
                "říkáme, a stránku vztahovou, která napovídá, jak to máme brát a jaký k sobě máme vztah. Ondra přijde "
                "pozdě a Marek prohodí: No, to jsi dorazil brzo! Ondra odpoví: Díky, spěchal jsem. Marek to myslel "
                "ironicky, ale Ondra to vzal doslova. Obsah slyšel, ale vztahovou rovinu přeslechl.",
         hlas_b="Vedle slov přitom působí i tón hlasu, mimika, gesta, pohled nebo vzdálenost mezi lidmi. Někdy "
                "promluví i mlčení: když Ema na návrh jen odvrátí pohled, ostatní si to mohou vyložit jako nesouhlas. "
                "Může to ale znamenat i něco úplně jiného. Vždycky rozhoduje situace."),
    dict(k="zamer", nadpis="ZÁMĚR MLUVČÍHO", barva=MODRA,
         a=dict(texty=[("tx", "Mluvením nejen popisujeme svět, ale také jednáme."),
                       ("pr", "„Slibuji, že zjistím ceny vlaku.“", "Slibuji"),
                       ("tx", "1. Co se doslova říká?", "doslova říká", ORANZ),
                       ("tx", "2. Co tím mluvčí zamýšlí?", "zamýšlí", MODRA),
                       ("tx", "3. Jak to zapůsobí?", "zapůsobí", RUZOVA),
                       ("lbl", "CO ŘÍKÁM × CO TÍM DĚLÁM")],
                obrazek="obrazky/tereza-slib.webp"),
         b=dict(texty=[("pr", "„Můžeš mi poslat odkaz?“"),
                       ("def", "Gramaticky otázka, ve skutečnosti žádost."),
                       ("pr", "„To je krásné počasí na výlet.“"),
                       ("def", "Řečeno při lijáku: ironie."),
                       ("tx", "Posluchač musí záměr odhadnout", "odhadnout", MODRA, MODRA),
                       ("tx", "– a může se splést!", "může se splést", ORANZ, MODRA)],
                obrazek="obrazky/lijak.webp", sirka_textu=900),
         hlas_a="Další otázka zní: co mluvčí svou větou dělá? Mluvením totiž nejen popisujeme svět, ale také jednáme. "
                "Když Tereza řekne: Slibuji, že zjistím ceny vlaku, tím slib přímo dává. U každé výpovědi můžeme "
                "rozlišit, co se doslova říká, co tím mluvčí zamýšlí a jak to na posluchače zapůsobí.",
         hlas_b="Ondra napíše do skupiny: Můžeš mi poslat odkaz? Gramaticky je to otázka, ale ve skutečnosti žádost. "
                "Nikdo mu neodpoví jen ano, můžu. A když Marek při lijáku utrousí: To je krásné počasí na výlet, je to "
                "ironie. Při plánování zazní i varování: Pozor, poslední vlak jede v šest. Ozve se omluva i poděkování. "
                "Posluchač musí záměr odhadnout, a někdy se splete."),
    dict(k="perspektiva", nadpis="PERSPEKTIVA A STRATEGIE", barva=ZELENA,
         a=dict(texty=[("tx", "Mluvčí volí slova podle toho, komu je řeč určena."),
                       ("pr", "„Lidi, potřebuju odpověď do pátku.“"),
                       ("pr", "„Paní učitelko, mohla byste nám schválit termín?“", "Paní učitelko"),
                       ("pr", "„Mami, dáš mi pět stovek?“")],
                rozlozeni="pod"),
         a2=dict(texty=[("lbl", "ORGANIZÁTORKA · ŽÁKYNĚ · DCERA", None, None, ORANZ),
                        ("def", "Sebestylizace: jak mluvčí ztvárňuje sám sebe."),
                        ("def", "Tebestylizace: jak ztvárňuje adresáta – tykání, vykání, oslovení.")],
                 obrazek="obrazky/tri-role.webp", rozlozeni="pod"),
         b=dict(texty=[("pr", "„jen pět set“ × „celých pět set“", "jen"),
                       ("def", "Komunikační perspektiva: úhel pohledu, ze kterého o věci mluvíme."),
                       ("tx", "Strategie: postup, kterým mluvčí míří k cíli.", None, None, ZELENA),
                       ("def", "Cílem je například získat souhlas, uklidnit spor nebo se vyhnout odpovědi. Záleží na cíli a způsobu.")],
                obrazek="obrazky/cenovky.webp", sirka_textu=940),
         hlas_a="V každém rozhovoru je někdo, kdo mluví, a někdo, komu je řeč určena. Oba mají své role a vztahy a podle "
                "nich mluvčí volí slova. Podívejme se na Terezu. Před třídou se staví do role organizátorky: Lidi, "
                "potřebuju od vás do pátku odpověď. U paní učitelky je v roli žákyně, která o něco zdvořile žádá: Paní "
                "učitelko, mohla byste nám prosím schválit termín? A doma u večeře je dcerou, která s mámou mluví "
                "uvolněně: Mami, jedeme na výlet, dáš mi pět stovek?",
         hlas_a2="Je to pořád stejná Tereza, ale pokaždé se představuje jinak. Tomu, jak mluvčí ztvárňuje sám sebe, se "
                 "říká sebestylizace. Zároveň Tereza ztvárňuje i toho, s kým mluví: spolužákům říká lidi, učitelce vyká "
                 "a oslovuje ji paní učitelko, mámě tyká. Tomu se říká tebestylizace.",
         hlas_b="Důležitá je také komunikační perspektiva, tedy úhel pohledu, ze kterého o věci mluvíme. Výlet stojí "
                "jen pět set zní jinak než výlet stojí celých pět set, přestože cena je stejná. A komunikační strategie "
                "je postup, kterým mluvčí míří ke svému cíli: chce získat souhlas, uklidnit spor, nebo se vyhnout "
                "odpovědi. Strategie sama o sobě není nic nečestného. Záleží na cíli a na způsobu."),
    dict(k="presvedcovani", nadpis="PŘESVĚDČOVÁNÍ A ARGUMENTACE", barva=RUZOVA,
         a=dict(texty=[("tx", "Přesvědčování: ovlivnit rozhodnutí, ale tak, aby se druzí rozhodli sami."),
                       ("def", "Argumentace: uvádím důvody."),
                       ("pr", "„Navrhuju Olomouc, protože tam můžeme do muzea a vlak jede přímo.“", "protože")],
                obrazek="obrazky/mapa-olomouc.webp"),
         b=dict(texty=[("pr", "„A kolik stojí jízdenka?“"),
                       ("tx", "Dobrý argument souvisí s tvrzením a dá se ověřit."),
                       ("lbl", "HLASITOST NENÍ DŮKAZ"),
                       ("def", "Chybné argumenty: citové vydírání, falešná autorita, urážka.")],
                obrazek="obrazky/vahy.webp"),
         hlas_a="Teď se rozhoduje, kam se pojede. Ondra se snaží ostatní přesvědčit, tedy ovlivnit, jak se rozhodnou, "
                "ale tak, aby se rozhodli sami a dobrovolně. Pomáhá si argumentací, to znamená, že uvádí důvody: "
                "Navrhuju Olomouc, protože tam můžeme do muzea a vlak jede přímo.",
         hlas_b="Ema se zeptá: A kolik stojí jízdenka? A jak dlouho jede vlak? A dělá dobře. Dobrý argument souvisí s tím, "
                "co tvrdíme, a dá se ověřit: cena, čas jízdy, otevírací doba. To, že někdo mluví nahlas nebo velmi "
                "sebejistě, ještě nic nedokazuje. Chybné jsou naopak argumenty, které místo důvodů nabízejí citové "
                "vydírání, falešnou autoritu nebo urážku."),
    dict(k="manipulace", nadpis="MANIPULACE A ASERTIVITA", barva=FIALOVA,
         a=dict(texty=[("pr", "„Jestli s námi nepojedeš, všem zkazíš výlet.“", "všem zkazíš výlet"),
                       ("tx", "Manipulace: skrytý nátlak místo důvodů."),
                       ("def", "Přesvědčování hraje otevřeně: druhý se rozhodne sám. Manipulace mu volbu bere.")],
                obrazek="obrazky/marek-natlak.webp"),
         a2=dict(texty=[("lbl", "JAK SE BRÁNIT MANIPULACI?"),
                        ("tx", "Nejdřív manipulaci poznat.", "poznat"),
                        ("def", "Pak máme na výběr:"),
                        ("tx", "– doptat se, co je podstatné,", "doptat se"),
                        ("tx", "– nevšímat si jí,", "nevšímat si"),
                        ("tx", "– nebo odpovědět asertivně.", "asertivně")],
                 rozlozeni="pod"),
         b=dict(texty=[("lbl", "AGRESE"), ("pr", "„Ty jsi ale sobec!“"),
                       ("lbl", "PASIVITA"), ("pr", "„No… tak dobře, jak chceš.“"),
                       ("lbl", "ASERTIVITA"), ("pr", "„Ráda pojedu, ale pojďme porovnat možnosti.“", "porovnat možnosti")],
                obrazek="obrazky/tri-odpovedi.webp"),
         hlas_a="Marek chce jet jinam a sáhne po jiné zbrani: Jestli s námi nepojedeš, všem zkazíš výlet. Tohle není "
                "argument. Neříká nic o tom, které místo je lepší, jen tlačí na pocit viny. To je manipulace. Mluvčí "
                "skrývá svůj záměr a snaží se druhého ovlivnit, často i proti jeho zájmu. Přesvědčování hraje otevřeně: "
                "druhý ví, o co jde, a rozhodne se sám. Manipulace mu tuhle volbu bere.",
         hlas_a2="Jak se tedy manipulaci bránit? Nejdřív ji musíme poznat. Pak máme na výběr: můžeme se doptat a oddělit "
                 "podstatné od nepodstatného, můžeme si jí nevšímat, nebo můžeme odpovědět asertivně. Jak taková "
                 "odpověď zní, ukáže Ema.",
         hlas_b="Asertivita znamená prosadit svůj názor přiměřeně a bez útoku na druhé. Ema řekne: Ráda pojedu, ale "
                "nechci, abys rozhodoval za všechny. Pojďme porovnat možnosti. Srovnejte to s agresivní odpovědí: Ty jsi "
                "ale sobec! Nebo s pasivní: No, tak dobře, jak chceš. Jen asertivní odpověď jasně říká, co Ema chce, a "
                "přitom nikoho neuráží."),
    dict(k="presupozice", nadpis="PRESUPOZICE", barva=CERVENA,
         a=dict(texty=[("pr", "„Kdy konečně přestaneš měnit místo výletu?“", "přestaneš"),
                       ("tx", "Presupozice: skrytý předpoklad, který věta podává jako samozřejmý."),
                       ("def", "Tady: že Ondra místo už několikrát měnil.")],
                obrazek="obrazky/krabice.webp"),
         b=dict(texty=[("def", "Test: předpoklad platí, i když větu popřeme."),
                       ("pr", "„Nepřestal jsi měnit místo.“"),
                       ("def", "Spouštějí ji slova jako „přestat“ nebo „znovu“."),
                       ("pr", "„Místo jsem změnil jen jednou.“", "jen jednou"),
                       ("tx", "Předpoklad lze vytáhnout na světlo a odmítnout.")]),
         hlas_a="Marek to nevzdá a zeptá se Ondry: Kdy konečně přestaneš měnit místo výletu? Na takovou otázku se nedá "
                "dobře odpovědět, protože v sobě nese skrytý předpoklad: že Ondra místo už několikrát měnil. Takovému "
                "předpokladu se říká presupozice. Je to něco, co věta podává jako samozřejmé, aniž to řekne přímo.",
         hlas_b="Poznáte ji tak, že platí, i když větu popřeme. Nepřestal jsi měnit místo pořád předpokládá, že jsi ho "
                "měnil. Presupozice často spouštějí určitá slova, třeba přestat nebo znovu. Ondra se může ohradit: Místo "
                "jsem změnil jen jednou. Tím skrytý předpoklad vytáhne na světlo a může ho odmítnout."),
    dict(k="deixe", nadpis="REFERENCE A DEIXE", barva=TYRKYS,
         a=dict(texty=[("pr", "„Jízdenky na ten vlak už mám.“", "ten vlak"),
                       ("tx", "Reference: slovy odkazujeme na věci, lidi a místa."),
                       ("def", "Funguje, jen když posluchač pozná, o který vlak jde."),
                       ("pr", "„Sejdeme se tady zítra v osm.“", "tady zítra"),
                       ("def", "Deixe: význam slov jako já, tady, zítra se mění podle toho, kdo, kde a kdy mluví.")],
                obrazek="obrazky/kalendar-hodiny.webp"),
         b=dict(texty=[("tx", "Středem deixe bývá mluvčí, v našem příkladu Tereza."),
                       ("def", "„tady“ = místo, kde je Tereza"),
                       ("def", "„zítra“ = den po tom, co zprávu napsala"),
                       ("def", "Patří sem i tykání, vykání a oslovení."),
                       ("pr", "„Tam se sejdeme.“", "Tam"),
                       ("tx", "Ondra čeká u nádraží, Ema u školy. Kde tedy?")],
                obrazek="obrazky/dve-mista.webp", rozlozeni="pod"),
         hlas_a="Výlet je domluvený a ve skupině třídy padají poslední zprávy před odjezdem. Ondra napíše: Jízdenky na "
                "ten vlak už mám. Slovy ten vlak odkazuje na konkrétní věc ve světě. Tomu se říká reference. Funguje ale "
                "jen tehdy, když posluchač pozná, o který vlak jde. Tady to všichni vědí: o ten do Olomouce. Tereza "
                "pak napíše: Sejdeme se tady zítra v osm. Slova jako já, tady nebo zítra mění význam podle toho, kdo, kde a kdy mluví. Říká se "
                "jim deiktické výrazy.",
         hlas_b="Jejich středem bývá mluvčí, v našem příkladu Tereza. Tady je místo, kde je Tereza, když zprávu píše, a "
                "zítra je den po tom, co ji napsala. Kdo si zprávu přečte až druhý den, může přijít o den později. Do deixe patří i to, jak vyjadřujeme "
                "vztahy: tykání, vykání nebo oslovení paní učitelko. A k nedorozumění stačí málo. Marek napíše: Tam se sejdeme. Ondra "
                "čeká u nádraží, Ema u školy. Kde tedy?"),
]

HLAS_UVOD_A = ("Představte si třídu, která plánuje společný školní výlet. Tereza, Ondra, Marek a Ema sedí v lavicích a "
               "otevřeným oknem dovnitř fouká. Tereza řekne: Je tu zima. Je to jen poznámka o teplotě? Nebo tím Tereza "
               "vlastně prosí, ať někdo okno zavře?")
HLAS_UVOD_B = ("Slova jsou pořád stejná, co ale znamenají, to záleží na konkrétní situaci. A právě tím se zabývá "
               "pragmatika. Zkoumá jazyk při jeho používání: kdo mluví, komu co říká, kde a kdy promluva probíhá, čeho "
               "chce mluvčí dosáhnout a jak mu rozumí posluchač. Věta je to, co je napsané na papíře. Výpověď je táž věta "
               "ve chvíli, kdy ji někdo opravdu řekne, v konkrétní situaci a s konkrétním záměrem.")
HLAS_ZAVER_A = ("Vraťme se do třídy, kde Tereza řekla: Je tu zima. Teď už víme, že taková věta může popisovat počasí, "
                "být prosbou, nebo třeba ironickou poznámkou. Rozhoduje situace, vztah mezi mluvčími a jejich záměr.")
HLAS_ZAVER_B = ("Pragmatika nám pomáhá rozumět nejen slovům, ale i tomu, co jimi lidé dělají a jak spolu význam "
                "vytvářejí. Až příště uslyšíte nějakou větu, zkuste si všimnout nejen toho, co říká, ale také kdo ji "
                "říká, komu, kdy a proč.")

# ============================== ROZVRŽENÍ ==============================
CX, CY = 3200, 2400
DX, DY = 2150, 2450
SLOTY = [(-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]   # po směru hodin, poslední = závěr


def hlas(hid, text):
    HLAS[hid] = text.strip()
    return hid


# --- střed: úvod ---
ow, oh = velikost_obrazku("obrazky/trida-okno.webp", 680, 680)
uvod_a = [add(id="uvod-obr", typ="obrazek", soubor="obrazky/trida-okno.webp", x=CX, y=CY - 440, sirka=ow, vyska=oh),
          add(id="nadpis", typ="ramecek", text="PRAGMATIKA ČEŠTINY", x=CX, y=CY + 10, sirka=1260, vyska=170, vel=100,
              barva=INK, tloustka=5),
          add(id="podnadpis", typ="text", text="Jak jazyk používáme v kontextu", x=CX, y=CY + 150, pismo="text", vel=44,
              barva=INK)]
# padající vločky v Terezině bublině (bublina v obrázku: střed cca 40 % šířky, 17 % výšky)
def vlocka(cx, cy, r):
    d = ""
    for i in range(6):
        a = math.pi / 2 + i * math.pi / 3
        d += f"M{cx:.0f} {cy:.0f} L{cx + r * math.cos(a):.1f} {cy - r * math.sin(a):.1f} "
        mx, my = cx + 0.6 * r * math.cos(a), cy - 0.6 * r * math.sin(a)
        for s in (-1, 1):
            b = a + s * 0.6
            d += f"M{mx:.1f} {my:.1f} L{mx + 0.32 * r * math.cos(b):.1f} {my - 0.32 * r * math.sin(b):.1f} "
    return d.strip()


uvod_a.insert(1, add(id="uvod-vlocky", typ="kresba", pohyb={"typ": "snezeni", "draha": 46, "rychlost": 14}, x=round(CX - ow / 2 + ow * 0.399), y=round(CY - 440 - oh / 2 + oh * 0.2),
                     mer=1, cary=[{"d": vlocka(x, y, r), "barva": MODRA, "sirka": 4}
                                  for x, y, r in [(-75, -20, 21), (0, -34, 16), (70, -16, 22), (-30, 26, 18), (48, 30, 15)]]))
uvod_b = [add(id="uvod-zima", typ="text", text="„Je tu zima.“", x=CX, y=CY + 300, pismo="psane", vel=76, barva=ORANZ),
          add(id="uvod-s1", typ="sipka", d=f"M{CX - 150} {CY + 330} Q{CX - 300} {CY + 350} {CX - 400} {CY + 400}",
              tloustka=6, barva=INK),
          add(id="uvod-s2", typ="sipka", d=f"M{CX + 150} {CY + 330} Q{CX + 300} {CY + 350} {CX + 400} {CY + 400}",
              tloustka=6, barva=INK),
          add(id="uvod-l1", typ="text", text="konstatování?", x=CX - 480, y=CY + 470, pismo="text", vel=44, barva=INK),
          add(id="uvod-l2", typ="text", text="prosba?", x=CX + 480, y=CY + 470, pismo="text", vel=44, barva=INK),
          add(id="uvod-veta", typ="text", text="VĚTA = co je napsáno", x=CX, y=CY + 780, pismo="nadpis", vel=46, barva=ORANZ),
          add(id="uvod-vyp", typ="text", text="VÝPOVĚĎ = věta řečená v konkrétní situaci", x=CX, y=CY + 855, pismo="nadpis",
              vel=46, barva=ORANZ)]
uvod_b.insert(1, add(id="uvod-zima-vlocky", typ="kresba", pohyb={"typ": "snezeni", "draha": 110, "rychlost": 26}, x=CX, y=CY + 280, mer=1,
                    cary=[{"d": vlocka(x, y, r), "barva": MODRA, "sirka": 4} for x, y, r in
                          [(-400, -35, 22), (-320, 20, 16), (-450, 35, 13), (330, -30, 20), (410, 15, 16), (355, 55, 12)]]))
pw, ph = velikost_obrazku("obrazky/promrzla.webp", 260, 360)
uvod_b.insert(2, add(id="uvod-promrzla", typ="obrazek", soubor="obrazky/promrzla.webp", x=CX, y=round(CY + 345 + ph / 2),
                     sirka=pw, vyska=ph))
uvod_b.append(add(id="uvod-vyp-podtrh", typ="podtrzeni", k="uvod-vyp", cast="v konkrétní situaci", barva=ORANZ))
STRED_BOX = (CX - 700, CY - 440 - oh / 2, CX + 700, CY + 890)
zabery.append({"id": "uvod", "hlas": hlas("00a-uvod", HLAS_UVOD_A), "kamera": kam_box((CX - 650, CY - 800, CX + 650, CY + 190)),
               "prvky": uvod_a})
zabery.append({"id": "uvod-2", "hlas": hlas("00b-uvod", HLAS_UVOD_B), "kamera": kam_box((CX - 650, CY - 40, CX + 650, CY + 900)),
               "prvky": uvod_b})


def sipka_mezi(pid, a, b):
    """Zakřivená šipka od okraje boxu a k okraji boxu b."""
    acx, acy = (a[0] + a[2]) / 2, (a[1] + a[3]) / 2
    bcx, bcy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    dx, dy = bcx - acx, bcy - acy
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L

    def kraj(box, cx, cy, sx, sy):
        t = min(abs((box[2] - cx) / sx) if sx else 9e9, abs((box[3] - cy) / sy) if sy else 9e9)
        return cx + sx * t, cy + sy * t

    sx, sy = kraj(a, acx, acy, ux, uy)
    ex, ey = kraj(b, bcx, bcy, -ux, -uy)
    sx, sy, ex, ey = sx + ux * 50, sy + uy * 50, ex - ux * 70, ey - uy * 70
    mx, my = (sx + ex) / 2 - uy * 70, (sy + ey) / 2 + ux * 70
    return add(id=pid, typ="sipka", d=f"M{sx:.0f} {sy:.0f} Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}", tloustka=12, barva=INK)


boxy = [STRED_BOX]
for n, c in enumerate(KAPITOLY, 1):
    gx, gy = SLOTY[n - 1]
    x0, y0 = CX + gx * DX, CY + gy * DY - 600
    k = c["k"]
    nad = add(id=f"{k}-nadpis", typ="ramecek", text=c["nadpis"], x=x0, y=y0,
              sirka=round(len(c["nadpis"]) * 62 * 0.66 + 130), vyska=112, vel=62, barva=c["barva"], tloustka=4)
    a_ids, a_spodek, a_box = polovina(f"{k}-a", x0, y0 + 115, c["barva"], c["a"]["texty"], c["a"].get("obrazek"),
                                      c["a"].get("rozlozeni", "vedle"))
    a2 = None
    if c.get("a2"):
        a2_ids, a_spodek, a2_box = polovina(f"{k}-a2", x0, a_spodek + 60, c["barva"], c["a2"]["texty"],
                                            c["a2"].get("obrazek"), c["a2"].get("rozlozeni", "vedle"))
        a2 = (a2_ids, a2_box)
    b_ids, b_spodek, b_box = polovina(f"{k}-b", x0, a_spodek + 60, c["barva"], c["b"]["texty"], c["b"].get("obrazek"),
                                      c["b"].get("rozlozeni", "vedle"), c["b"].get("sirka_textu", 760))
    box = (min(a_box[0], b_box[0]), y0 - 60, max(a_box[2], b_box[2]), b_spodek + 30)
    boxy.append(box)
    s = sipka_mezi(f"{k}-sipka", STRED_BOX, box)
    a_box = (a_box[0], y0 - 70, a_box[2], a_box[3])
    zabery.append({"id": f"{k}-sipka", "kamera": kam_box((min(STRED_BOX[0], box[0]), min(STRED_BOX[1], box[1]),
                                                          max(STRED_BOX[2], box[2]), max(STRED_BOX[3], box[3])), okraj=1.05),
                   "prvky": [s], "pauza": 0.3})
    zabery.append({"id": k, "hlas": hlas(f"{n:02d}a-{k}", c["hlas_a"]), "kamera": kam_box(a_box), "prvky": [nad] + a_ids})
    if a2:
        zabery.append({"id": f"{k}-1b", "hlas": hlas(f"{n:02d}a2-{k}", c["hlas_a2"]), "kamera": kam_box(a2[1], nahore=True),
                       "prvky": a2[0]})
    zabery.append({"id": f"{k}-2", "hlas": hlas(f"{n:02d}b-{k}", c["hlas_b"]), "kamera": kam_box(b_box, nahore=True), "prvky": b_ids})

# --- Záměr mluvčího: oblouková šipka od slibu k Tereze ---
_P = {p["id"]: p for p in prvky}
_t, _o = _P["zamer-a-t2"], _P["zamer-a-obr"]
_sx, _sy = _t["x"] + len(_t["text"]) * _t["vel"] * SIRKA_ZNAKU["psane"] / 2 + 30, _t["y"] - _t["vel"] * 0.45
_ex, _ey = _o["x"] - _o["sirka"] / 2 - 15, _o["y"] - _o["vyska"] * 0.22
add(id="zamer-a-sipka-slib", typ="sipka", d=f"M{_sx:.0f} {_sy:.0f} Q{(_sx + _ex) / 2:.0f} {min(_sy, _ey) - 150:.0f} {_ex:.0f} {_ey:.0f}",
    tloustka=6, barva=MODRA)
for _z in zabery:
    if _z["id"] == "zamer":
        _z["prvky"].insert(_z["prvky"].index("zamer-a-obr"), "zamer-a-sipka-slib")

# --- závěr: návrat do třídy, pak poslední pole mapy ---
zabery.append({"id": "zaver", "hlas": hlas("08a-zaver", HLAS_ZAVER_A),
               "kamera": kam(CX, CY + 398, 1212),  # velký zoom na „Je tu zima.“ uprostřed obrazovky
               "prvky": [add(id="zaver-podtrh", typ="podtrzeni", k="uvod-zima", cast="zima", barva=ORANZ)]})
gx, gy = SLOTY[7]
zx, zy = CX + gx * DX, CY + gy * DY
zaver = [add(id="zaver-nadpis", typ="ramecek", text="ZAPAMATUJME SI", x=zx, y=zy - 380, sirka=660, vyska=100, vel=54,
             barva=HNEDA, tloustka=4)]
for i, (slovo, barva) in enumerate([("KDO?", ORANZ), ("KOMU?", MODRA), ("KDY?", ZELENA), ("PROČ?", RUZOVA)]):
    zaver.append(add(id=f"zaver-{i + 1}", typ="text", text=slovo, x=zx - 450 + (i % 2) * 900, y=zy - 140 + (i // 2) * 170,
                     pismo="nadpis", vel=110, barva=barva))
tw_, th_ = velikost_obrazku("obrazky/tereza-prezentuje.webp", 520, 440)
zaver.insert(2, add(id="zaver-tereza", typ="obrazek", soubor="obrazky/tereza-prezentuje.webp", x=zx, y=zy - 40, sirka=tw_,
                    vyska=th_))
zaver.append(add(id="zaver-veta", typ="text", text="Všímejte si nejen toho, co věta říká,", x=zx, y=zy + 230,
                 pismo="text", vel=44, barva=INK))
zaver.append(add(id="zaver-veta2", typ="text", text="ale i kdo ji říká, komu, kdy a proč.", x=zx, y=zy + 295,
                 pismo="text", vel=44, barva=INK))
zbox = (zx - 650, zy - 450, zx + 650, zy + 340)
zaver.insert(0, sipka_mezi("zaver-sipka", STRED_BOX, zbox))
zabery.append({"id": "zaver-2", "hlas": hlas("08b-zaver", HLAS_ZAVER_B), "kamera": kam_box(zbox), "prvky": zaver})

boxy.append(zbox)
mx0, my0 = min(b[0] for b in boxy), min(b[1] for b in boxy)
mx1, my1 = max(b[2] for b in boxy), max(b[3] for b in boxy)
zabery.append({"id": "prehled", "kamera": kam_box((mx0, my0, mx1, my1), okraj=1.03), "prvky": [], "pauza": 4})

# --- poděkování ---
KX = mx1 + 1600
kw, kh = velikost_obrazku("obrazky/kamil.webp", 600, 330)
konec = [add(id="konec-ohen-l", typ="ohnostroj", x=KX - 570, y=CY - 60, sirka=340, vyska=640, pocet=3, polomer=140),
         add(id="konec-ohen-p", typ="ohnostroj", x=KX + 570, y=CY - 60, sirka=340, vyska=640, pocet=3, polomer=140),
         add(id="konec-diky", typ="text", text="Děkuji za pozornost", x=KX, y=CY - 270, pismo="nadpis", vel=96, barva=INK),
         add(id="konec-kamil", typ="obrazek", soubor="obrazky/kamil.webp", x=KX, y=round(CY - 200 + kh / 2), sirka=kw,
             vyska=kh),
         add(id="konec-yt1", typ="text", text="Další vzdělávací videa najdete na:", x=KX, y=round(CY - 200 + kh + 80), pismo="text", vel=44,
             barva=INK),
         add(id="konec-yt", typ="text", text="youtube.com/kopeckyk", x=KX, y=round(CY - 200 + kh + 150), pismo="nadpis",
             vel=56, barva=ORANZ),
         add(id="konec-zdroj", typ="text",
             text="Zdroje: Lucie Saicová Římalová: Pragmatika · Milada Hirschová: Pragmatika v češtině", x=KX,
             y=CY + 395, pismo="text", vel=30, barva=INK)]
zabery.append({"id": "konec", "kamera": kam(KX, CY + 40, 1500), "prvky": konec, "pauza": 6})

# --- zápis ---
hd = DIR / "hlas"
hd.mkdir(exist_ok=True)
for hid, text in HLAS.items():
    (hd / f"{hid}.txt").write_text(text + "\n", encoding="utf-8")

# --- Deixe: příklady slov (já, tady, zítra) barevně, ať je jasné, že jde o příklady ---
for _p in prvky:
    if _p["id"].startswith(("deixe-a-t5", "deixe-b-t2", "deixe-b-t3")):
        _z = [w for w in ("já", "tady", "zítra") if w in _p["text"]]
        if _z:
            _p.update(zvyrazni=_z, barva_zvyrazneni=TYRKYS)

scena = {
    "nazev": "Pragmatika češtiny",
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
slov = sum(len(t.split()) for t in HLAS.values())
print(f"{len(prvky)} prvků, {len(zabery)} záběrů, {slov} slov hlasu (~{slov * 0.42 / 60:.1f} min)")
