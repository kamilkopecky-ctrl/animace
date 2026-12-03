# Vzdělávací animace

Krátké vzdělávací animace: text psaný tužkou, obrázky „kreslené“ tužkou, posuny a zoom po plátně,
mluvené slovo (ElevenLabs) a hudba v pozadí (Suno). Obrázky připravuje ChatGPT.

## Struktura
| Cesta | Co to je |
|---|---|
| `styl/STYL.md` | grafický styl (převzatý z Kamilových animací) |
| `assets/ruka-tuzka.png`, `assets/ruka-fix.png` | realistické ruce (tužka / fix), hroty v `assets/ruky.json` |
| `projekty/<nazev>/` | jedna animace = jeden adresář (README, navrh.py, scena.json, hlas/, obrazky/, video/) |
| `projekty/<nazev>/hlas/*.txt` | texty k namluvení, jeden soubor = jeden úsek |
| `projekty/<nazev>/hlas/*.mp3` | hotové nahrávky (vytváří GitHub Actions) |
| `projekty/<nazev>/hlas/*.timing.json` | časy znaků pro synchronizaci textu s hlasem |
| `sablona/` + `tools/nova_animace.sh <nazev>` | šablona nové animace (navrh.py s automatickou mapou, README se seznamem obrázků) |
| `assets/hudba/` | hudba na pozadí (Suno), ve scéně klíč `hudba` (soubor, hlasitost, pod_hlasem) |
| `tools/tts.py` | namluvení textů přes ElevenLabs |
| `tools/video.py` | výroba MP4 z náhledu: `./tools/nahled.sh <p> <slozka>` → `python3 tools/video.py <slozka> projekty/<p>/video/<p>.mp4` (virtuální čas, snímek po snímku, hlas + hudba se ztišením; 11 min videa ≈ 17 min) |
| `tools/prehled_textu.py` | přehled textů animace po záběrech → `projekty/<nazev>/TEXTY.md` (v editoru tlačítko Texty) |
| `.github/workflows/hlas.yml` | automatické namlouvání na GitHubu |

## Klíč pro ElevenLabs (jednorázové nastavení)
Klíč se **nikdy neukládá do souborů v repozitáři**. Patří do tajných proměnných GitHubu:

1. Na GitHubu otevřete repozitář → **Settings** → **Secrets and variables** → **Actions**.
2. Záložka **Secrets** → **New repository secret**
   - Name: `ELEVENLABS_API_KEY`
   - Secret: váš klíč z elevenlabs.io (Profile → API Keys)
3. Záložka **Variables** → **New repository variable**
   - `ELEVENLABS_VOICE_ID` jen pokud chcete jiný hlas než výchozí `4wpciNAsk7ENssuc9Vbo` (zapsaný v `tools/tts.py`)
   - volitelně `ELEVENLABS_MODEL_ID` (výchozí `eleven_v4`, umí česky; dřív `eleven_multilingual_v2`)

Hodnotu tajemství po uložení už nikdo neuvidí, ani Claude; workflow ho jen použije při volání ElevenLabs.

## Jak se namlouvá (jen na vyžádání, po schválení animace)
- Nic se nenamlouvá automaticky. Záložka **Actions** → „Namluvit texty (ElevenLabs)“ → **Run workflow**,
  do pole *projekt* napsat název adresáře (např. `silne-heslo`). Workflow vytvoří `.mp3` a `.timing.json` a commitne je.
- Do té doby přehrávač odhaduje délku záběrů z textů (v seznamu záběrů označeno ~).
- Lokálně na vlastním počítači: zkopírovat `.env.example` na `.env`, doplnit klíč a spustit
  `python3 tools/tts.py`.

## Plátno a přehrávač
- `tools/prehravac/index.html` = editor plátna i přehrávač v jednom (režimy **Plátno** a **Přehrát**).
- Náhled projektu: `./tools/nahled.sh <projekt> [slozka]` přibalí `scena.json`, hlas a ruce; pak
  `python3 -m http.server -d <slozka>` a otevřít v prohlížeči. Claude ho zveřejňuje jako artifact.
- V editoru: tažení prvků a rámečků záběrů (roh = velikost), kolečko = zoom, tažení pozadí = posun,
  Ctrl+Z = zpět, dvojklik na text = přepsání přímo na plátně (Enter potvrdí, Esc zruší). Upravenou scénu zkopírujte tlačítkem **Kopírovat scena.json** a vložte do chatu.

### Formát `scena.json`
- `prvky`: `text` (text, x, y, pismo: nadpis/text/psane/podpis, vel, barva; volitelně `zvyrazni` = seznam slov-příkladů a `barva_zvyrazneni` – ta slova se vypíšou jinou barvou), `pruh` (text, x, y, sirka, vyska, vel, barva),
  `kresba` (x, y, mer, cary: [{d, barva}]), `sipka` (d, tloustka, barva, hrot, posun x/y), `podtrzeni` (k = id textu, cast = podtržená slova, barva), `ramecek` (text, x, y, sirka, vyska, vel, barva textu, tloustka, cara: plna/carkovana), `ohnostroj` (x, y, sirka, vyska = oblast, kde vybuchuje; pocet výbuchů, polomer, barvy; kreslí se sám bez ruky a hraje dál až do konce), `obrazek` (soubor = cesta v projektu, např. `obrazky/uvod.webp`, x, y = střed, sirka, vyska; ruka vede tahy po obrysech z `obrazky/<jmeno>.tahy.json` a obrázek se pod ní odkrývá; tahy počítá jednou `tools/obrysy.py`, automaticky v `nahled.sh`).
- hlavička: `ruka` (fix/tuzka/pero), `velikost_ruky` (podíl šířky obrazu), `chveni_ruky` (0 = klidná, 1 = jemné chvění), `odkaz`, `prejezd` (s).
- `zabery`: `kamera` {x, y, w} (16:9), `prvky` = co se v záběru nakreslí (v tomto pořadí), `hlas` = soubor
  z `hlas/` (kreslení se roztáhne na délku nahrávky), `pauza` v sekundách.
