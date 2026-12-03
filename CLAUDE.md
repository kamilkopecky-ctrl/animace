# Projekt Animace: pokyny pro Claude

Vlastní vzdělávací animace (bez programu VideoScribe) pro Kamila Kopeckého (youtube.com/kopeckyk).
Komunikace česky.

## Co animace obsahuje
Text psaný tužkou, obrázky „kreslené“ tužkou (realistická ruka: `assets/ruka-tuzka.png` nebo `assets/ruka-fix.png`, hroty v `assets/ruky.json`), posuny a zoom kamery
po plátně, hlas z ElevenLabs a hudba ze Suno. Obrázky připravuje Kamil v ChatGPT.

## Než začneš
Přečti `styl/STYL.md` (grafický styl převzatý z Kamilových animací) a `README.md`.

## Pravidla
- Klíč ElevenLabs je jen v GitHub secret `ELEVENLABS_API_KEY`; nikdy ho nezapisuj do souborů ani nevypisuj.
  Hlas generuje workflow `.github/workflows/hlas.yml` z `projekty/*/hlas/*.txt`.
- **Model hlasu: Eleven v4** (`eleven_v4`, Kamil 3. 12.; dřív Multilingual v2 pletl otázky a oznamovací věty).
  **Hlas může mít emoce:** `stability` 0,35, `style` 0,4, speaker boost (`tools/tts.py`, přepsatelné
  `ELEVENLABS_STABILITY`/`ELEVENLABS_STYLE`). Model jde zvolit i ve workflow (`inputs[model]`). v4 vrací časy písmen.
- **Výslovnost:** slova, která ElevenLabs čte špatně, patří do `assets/vyslovnost.json` (např. deixe → dejkse, Kamil 3. 12.);
  `tools/tts.py` je přepíše až při namlouvání, texty v `hlas/*.txt` zůstávají pravopisně správně.
- **Mluvené slovo negenerovat hned.** Namlouvá se jen na Kamilovo vyžádání po schválení animace (workflow se
  spouští ručně: `gh api -X POST repos/kamilkopecky-ctrl/animace/actions/workflows/hlas.yml/dispatches -f ref=main
  -f 'inputs[projekt]=<nazev>'`). Do té doby náhled odhaduje délku záběrů z textu (~0,42 s/slovo).
- **Dostatek obrázků, ne jen text.** Každá kapitola má aspoň jednu ilustraci, příklady doprovázet malými obrázky,
  úvod má výraznou ústřední ilustraci. Při návrhu scénáře rovnou sepsat seznam potřebných obrázků
  (nejdřív hledat v databance na Drive, zbytek zadat Kamilovi do ChatGPT).
- **Délka animace aspoň 5 minut** (Kamil, 3. 12.). Pro plán: cca 650–750 slov mluveného slova,
  6–10 kapitol, 80–150 prvků (jako Kamilovy animace 5–8 min). Editor ukazuje celkovou délku a varuje pod 5:00.
  Témata **rozepsat**, ať vydají na 5 minut: víc kapitol a podkapitol, víc příkladů, podrobnější vysvětlení –
  ale jen z obsahu zdroje. Když zdroj na 5 minut nestačí, říct to Kamilovi a požádat o další materiál (nevymýšlet).
- Obsah ber jen ze zadaného zdroje; nic nevymýšlej. Zkracovat smíš, přidávat ne.
- Videa pro E-Bezpečí: v závěru hlavní odkaz tématu a pracoviště („E-Bezpečí, pracoviště Institutu výzkumu
  a vzdělávání v oblasti digitálních technologií a kyberbezpečnosti, Pedagogická fakulta Univerzity Palackého
  v Olomouci“ + INSTITUT.UPOL.CZ).
- Postup každé animace:
  1. **Scénář**: texty kapitol + mluvené slovo (`hlas/*.txt`, zatím jen text) + seznam obrázků.
  2. **Interaktivní plátno**: všechny prvky (texty, obrázky, šipky, pruhy) rozmístěné na plátně, Kamil je
     posouvá a upravuje v editoru; uložení = `projekty/<nazev>/scena.json`.
  3. **Animace**: pořadí kreslení, záběry kamery, časy navázané na hlas; náhled přehrávání.
  4. **Výroba MP4** až po odsouhlasení náhledu. `./tools/nahled.sh <nazev> <slozka>` → `python3 tools/video.py <slozka>
     projekty/<nazev>/video/<nazev>.mp4` (běží na pozadí, cca 1,5× délka videa; Kamilovi poslat soubor).
- **Nová animace ze šablony:** `./tools/nova_animace.sh <nazev>` zkopíruje `sablona/` (README se seznamem obrázků,
  `navrh.py` se slovníkem `TEMA` a automatickým rozvržením mapy pro 2–10 kapitol, ustálený styl, závěr i varianta
  E-Bezpečí). Vyplnit `TEMA` (jen ze zdroje) → `python3 projekty/<nazev>/navrh.py` → `./tools/nahled.sh <nazev>`.
  Šablonou pro všechny animace je i společný editor/přehrávač `tools/prehravac/index.html` – vylepšení dělat tam.
- **Tlačítko „🎙 Vygenerovat hlas“ v editoru:** Kamil upraví texty hlasu v panelu Texty a pošle do chatu žádost
  („Vygeneruj hlas pro animaci <nazev>“ + upravené texty `hlas_upravy` + scena.json). Postup: texty z `hlas_upravy`
  zapsat do `projekty/<nazev>/hlas/<id>.txt`, klíč `hlas_upravy` ze scény odstranit, uložit `scena.json`, commit
  + push, spustit workflow s `-f 'inputs[projekt]=<nazev>' -f 'inputs[force]=true'`, počkat, `git pull`,
  přestavět a zveřejnit náhled.
- **Jednotlivé úseky hlasu:** v panelu Texty má každý úsek ▶ Přehrát a ↻ Přegenerovat/Namluvit úsek. Žádost
  „Přegeneruj hlas pro animaci <nazev>, úsek <id>“ + nový text: text zapsat do `projekty/<nazev>/hlas/<id>.txt`
  (a odstranit `<id>` z `hlas_upravy` ve scéně, pokud tam je), commit + push, workflow s
  `-f 'inputs[projekt]=<nazev>' -f 'inputs[useky]=<id>' -f 'inputs[force]=true'` (víc úseků oddělit čárkou),
  počkat, `git pull`, přestavět a zveřejnit náhled. Platí i tady: jen na Kamilovo vyžádání.
- **Závěrečný slajd je ve všech animacích stejný** (Kamil, 3. 12.): „Děkuji za pozornost“, obrázek Kamila
  (`assets/kamil.webp`), „Další vzdělávací videa najdete na:“ + **youtube.com/kopeckyk** na samostatném řádku
  (u E-Bezpečí místo toho odkaz tématu + pracoviště), úplně dole zdroje jen ve tvaru „Autor: Název“ (nakladatelství
  a rok až do popisku videa), po stranách ohňostroj. Mění se jen zdroje (`TEMA["zdroje"]` v šabloně).
- **Výroba MP4:** `./tools/video.sh <nazev> [vystup.mp4]` – přehrávač v režimu `?render` s virtuálním časem
  (Playwright + Chromium) vykreslí snímky, `tools/video_zvuk.py` přimíchá hlas a hudbu (ztišení pod hlasem,
  doznění na konci). Trvá zhruba dvojnásobek délky videa. Písma jsou v `assets/fonty/` (náhled je nepotřebuje stahovat).
- **Česká typografie:** jednopísmenné předložky a spojky (v, z, k, s, o, u, a, i) nenechávat na konci řádku.
- **Každá animace = samostatný adresář `projekty/<nazev>/`** (krátký název bez diakritiky, např. `silne-heslo`):
  - `README.md` – téma, zdroj obsahu, stav (rozpracováno / hotovo), odkaz na náhled
  - `navrh.py` – první návrh plátna, `scena.json` – aktuální scéna (po Kamilových úpravách)
  - `hlas/` – texty k namluvení + vygenerované `.mp3` a `.timing.json`
  - `obrazky/` – obrázky použité v animaci (z databanky na Drive nebo na míru)
  - `video/` – hotové MP4 (po schválení)
  - `TEXTY.md` – **přehled všech textů po záběrech** (na obrazovce + mluvené slovo); generuje
    `python3 tools/prehled_textu.py <nazev>` (automaticky v `tools/nahled.sh`), po každé změně scény přegenerovat
  Nic z jedné animace nepatří do jiné; sdílené věci (ruce, nástroje, styl) jsou mimo `projekty/`.
