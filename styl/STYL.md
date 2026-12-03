# Grafický styl (podle Kamilových animací, youtube.com/kopeckyk)

Převzato z rozboru 9 Kamilových projektů (repozitář Videoscribe, `docs/STYLE.md`).

## Plátno a kamera
- **Bílé pozadí** (`#FFFFFF`), případně velmi světlé tematické pozadí.
- **Jedno velké plátno = myšlenková mapa tématu.** Uprostřed nadpis s ilustrací, šipky vedou ke kapitolám,
  kamera mezi nimi jezdí a zoomuje. Na konci se oddálí na celou mapu.
- Rozvržení: hvězdice (mind-map), strom (klasifikace), galerie osobností, dva sloupce (srovnání).

## Ruka
- **Cíl (jako ve VideoScribe):** ruka na výšku s celým předloktím až k lokti, tak velká, že předloktí vždy
  odchází spodním okrajem obrazu – konec ruky nesmí být nikdy vidět. Ruka se nikdy nenatahuje ani nedokresluje.
- Ruce z knihovny VideoScribe (Rosie, Matt) nepoužívat – licence platí jen pro VideoScribe.
- Při kreslení se ruka maličko třese (chvění kolem hrotu, čára zůstává čistá); síla `chveni_ruky` ve scéně, výchozí 1. Při psaní textu je chvění i pohyb pera po písmenech tlumené (Kamil 3. 12.: „hrozně moc se klepe“), obrázky se kreslí hrubším pohybem.
- **Výchozí ruka: `assets/ruka-pero2.png`** (bílé pero, předloktí končí spodním okrajem obrázku), velikost
  `velikost_ruky` 0.54 (šířka obrázku jako podíl šířky obrazu) = předloktí odchází spodem, i když hrot je u horního okraje.
- Stejně stavěná tužka `assets/ruka-tuzka2.png` a fix `assets/ruka-fix2.png` (stejná velikost 0.54; u fixu je hrot uprostřed zaobleného konce plsti).
- Starší ruce (fix, tužka, pero) jsou na šířku a končí zápěstím; jen pro zkoušky.
- Dvě realistické ruce (průhledné pozadí): s tužkou `assets/ruka-tuzka.png` a s černým fixem `assets/ruka-fix.png`; hroty v `assets/ruky.json`. Ve videu se používá vždy jedna (výchozí: fix, odpovídá tlusté černé lince).
- Ruka přichází zprava dole a její oříznutý okraj musí být vždy mimo záběr.

## Písma (Google Fonts, s češtinou)
- Nadpisy: **Baloo Da 2 ExtraBold** (nebo Rubik Black), u pruhů VERZÁLKAMI.
- Text: **Baloo Da 2 Medium** (500), černě.
- Ukázkové „psané“ věty: Caveat. Podpis „KK“: Atma.

## Barvy
- Text a obrysy černé.
- Akcenty, každá kapitola jiná barva: oranžová `#f15a29` (nejčastější), modrá `#507dbf`,
  zelená `#5fbb46`, růžová `#ee3483`, červená `#d91b26`, fialová `#4f2b83`.

## Blok kapitoly (podle Kamilových ukázek, 3. 12.)
- **Nadpis kapitoly v bílém rámečku s tenkou černou linkou**, text VERZÁLKAMI Baloo Da 2 ExtraBold v barvě kapitoly
  (prvek `ramecek`). Hlavní nadpis tématu: černý text v černém rámečku uprostřed.
- Pod nadpisem **malým písmem definice** (1–2 řádky, černě), pod ní **větší příklady**; podstatná část příkladu
  podtržená barvou kapitoly. Obrázek (barevná ilustrace) pod příklady nebo vedle.
- Seznamy (typy, kategorie): řádky s **čárkovaným rámečkem** vlevo (`cara: "carkovana"`), věta s podtržením,
  malý obrázek, vpravo vysvětlení černě a otázka VERZÁLKAMI oranžově. Skupinu lze sevřít šedou složenou závorkou.
- Šipky výrazné: tloušťka cca 10 px, délka cca 300–400 px na plátně (Kamil 3. 12.: „šipky obecně větší“), černé,
  s otevřeným hrotem, zakřivené od středu ke kapitolám.
- Varianta z E-Bezpečí (9. 10.): obrázek nahoře → barevný pruh s bílým nadpisem (`pruh`) → popis; použít, jen když to Kamil řekne.

## Šipky
Velké, tlusté, černé, ručně kreslené (zakřivené / rovné / čárkované). Délka zhruba čtvrtina až třetina
vzdálenosti střed → kapitola. Každá šipka musí být při kreslení celá v záběru.

## Příklady
- **Příklady se píšou psacím písmem** (jako v Kamilových videích). Přesné písmo Kamil dohledá;
  do té doby Caveat (`pismo: "psane"` ve scéně), barvou kapitoly.

## Čáry a podtržení
- **Podtržení** (podle Kamilovy ukázky): čára cca 11 % velikosti písma v akcentové barvě (oranžová nebo barva kapitoly),
  rovná jen mírně zvlněná, kulaté konce, těsně pod konkrétními slovy. Prvek `podtrzeni` (k = id textu, cast = podtržená slova)
  – drží se slov, posouvá se s textem.
- Spojnice rovné, jen mírně zvlněné, ne do oblouku (`vlnka(x1, y, x2)` v `navrh.py`).

## Délka
**Animace aspoň 5 minut** (Kamil, 3. 12.) – téma rozepsat do hloubky: víc kapitol (6–10), víc příkladů,
podrobnější vysvětlení. Orientačně 650–750 slov mluveného slova, 80–150 prvků.

## Hudba na pozadí (Kamil, 3. 12.)
- Jen **jemně v pozadí**: mezi větami hlasitost 0,25 (cca −12 dB pod hlasem), **pod hlasem se ztiší** na 0,11
  (cca −19 dB; Kamil 3. 12.: 0,18/0,08 bylo skoro neslyšet), na začátku plynulé zesílení, na konci zeslabení. Ve scéně `hudba: {soubor, hlasitost, pod_hlasem}`,
  v editoru posuvník Hudba. Hudba ze Suno ve sdílené složce `assets/hudba/`: výchozí `learning-together.mp3` (8:00, Kamil 3. 12.: delší),
  další `exploring-the-unknown.mp3` (5:02).
- Při exportu MP4 stejné chování přes ffmpeg (`sidechaincompress` hudby podle hlasu, `afade`, `alimiter`).

## Časování (orientačně)
| Prvek | kreslení | pauza |
|---|---|---|
| nadpis kapitoly | 3–3,5 s | 0,5 s |
| vysvětlení | cca 0,4 s / slovo | 0,5 s |
| šipka | 1 s | 0,5 s |
| ilustrace | 2–3 s | 0,5 s |
| konec záběru | – | 2–4 s |
| přejezd kamery | 1 s | |
U nás se časování navíc řídí hlasem (ElevenLabs vrací časy slov).

**Tempo musí umožnit pohodlné čtení** (Kamil, 3. 12.): text se nepíše rychleji, než je přirozené
(kreslení se při hlasu nezrychlí pod 0,8× běžné rychlosti), a po dopsání záběru obraz stojí aspoň
0,3 s na každé slovo v záběru (minimálně 2 s), i když hlas už skončil. Teprve pak kamera jede dál.

## Obrázky
**Preferovat dostatek obrázků – animace nesmí být jen textová.** Každá kapitola aspoň jedna ilustrace,
příklady s malými obrázky, výrazná ústřední ilustrace v úvodu (jako v Kamilových mapách).
Všechny obrázky se kreslí rukou. Úvodní ilustrace bývá barevná (akvarelový dojem), ikony v kapitolách
jednoduché. Kreslení obrázku (Kamil, 3. 12.): ruka sleduje kontury objektu (tahy z `obrazky/<jmeno>.tahy.json`,
počítá jednou `tools/obrysy.py`) a obrázek se pod ní postupně odkrývá rovnou v barvě. Preferovat jednodušší
komiksové obrázky s výraznými černými obrysy.

### Zadání pro ChatGPT
Ikony a kresby do kapitol:
> Simple hand-drawn illustration of [OBJEKT], bold black ink outline, minimal flat colour,
> no text, pure white background, centered with generous margin, educational whiteboard style.

Úvodní ilustrace:
> Watercolour illustration of [SCÉNA], soft colours, clean black outlines, isolated on pure white
> background, no text, educational explainer style.

## Odkaz na web (v každém videu)
Malý text **www.kopeckykamil.cz** vpravo dole po celou dobu videa. Je pevně v obraze (nehýbe se s kamerou
ani nezoomuje), písmo Rubik, cca 1,6 % výšky obrazu (17 px při 1080p), šedá `#8a8a8a`,
okraj od pravého a dolního kraje cca 2,5 % výšky. Nesmí ho zakrýt ruka; když jde ruka přes něj, je nad ním.

## Zakončení
Samostatný záběr: obrázek nahoře, pod ním odkazy (u E-Bezpečí hlavní odkaz tématu a pracoviště),
případně „další videa na youtube.com/kopeckyk“ a podpis KK.

## Vyplněné barevné obdélníky (Kamil, 3. 12. – používat v dalších animacích)
Podle Kamilovy ukázky (apel na autoritu / generalizace / argumentace v kruhu):
- **Nadpis kapitoly ve vyplněném obdélníku** v barvě kapitoly (i černý, hnědý, fialový), tmavší okraj,
  **bílý text VERZÁLKAMI** Baloo Da 2 ExtraBold, pod ním menší řádek, např. anglický termín v závorce
  (`pruh` s `podtext`; okraj se dopočítá sám, `okraj: false` bez okraje, `barva_textu` jiná barva písma).
- Pod obdélníkem vycentrovaný popis Baloo Da 2 Medium; **klíčová slova červeně a tučně** (#d91b26;
  u textu `zvyrazni` + `barva_zvyrazneni` + `zvyrazneni_tucne: true`).
- Pod tím příklady psacím písmem v barvě kapitoly. Obrázek nad obdélníkem.
- V šabloně: `TEMA["styl_nadpisu"] = "obdelnik"` (výchozí) nebo `"ramecek"` (bílý rámeček), u kapitoly
  `podnadpis` a `zvyraznit`.
- Písmo **Pacifico** (`pismo: "pacifico"`) – potvrzené psací písmo Kamilových příkladů ve VideoScribe (snímek vlastností textu, 3. 12.); možnost vedle Caveat.
