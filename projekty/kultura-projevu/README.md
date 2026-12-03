# Kultura mluveného projevu

- **Stav:** rozpracováno – scénář a plátno k připomínkám (hlas zatím nenamluven)
- **Zdroj obsahu (Kamil, 3. 12.):** okruh SZZ 1 „Zvuková rovina jazyka a mluvený projev“
  (`Okruhy_SZZ_CJL_Bc_obor_a_didaktika.docx` na Drive): suprasegmentální jevy (přízvuk, takt, intonace, pauza),
  ortoepická norma, zásady monologického a dialogického projevu, verbální, neverbální a paraverbální prostředky,
  rozvíjení a hodnocení mluveného projevu žáků. Výklad doplněn věcně správně podle běžné české ortoepie a stylistiky.
- **Dějová nit:** Ema (žákyně 8.–9. třídy) se chystá přednést referát před třídou; provází všemi kapitolami.
- **Náhled:** https://claude.ai/artifact/R3Ds1i5WVeKctKSFof515c
- **Délka:** odhad ~6:20 (10 kapitol, cca 680 slov mluveného slova)
- **Rozvržení:** mřížka 4 × 3 – uprostřed úvod, kolem dokola 10 kapitol po směru hodin, každá s vyplněným
  barevným obdélníkem s **tučným okrajem** (`TEMA["tloustka_okraje"] = 10`, Kamil 3. 12.), definice s červeně
  zvýrazněnými klíčovými slovy, příklady písmem Pacifico v barvě kapitoly s podtržením, obrázek.

| Soubor | Co to je |
|---|---|
| `navrh.py` | návrh plátna (`TEMA`) → `scena.json` + `hlas/*.txt` |
| `scena.json` | scéna pro editor a přehrávač |
| `TEXTY.md` | přehled textů po záběrech |
| `hlas/` | texty k namluvení (00-uvod … 11-zaver); `.mp3` až po schválení |
| `obrazky/` | zatím **dočasné** obrázky z databanky na Drive; nahradí je vlastní tematické (níže) |

## Seznam obrázků – vlastní tematické (Kamil, 3. 12.: „vytvoříme vlastní tematické obrázky“)
Jedna postava napříč videem: **Ema** – dívka kolem 14 let, hnědé vlasy do culíku, žlutá mikina, džíny.
Společný začátek každého zadání pro ChatGPT:
> Simple comic-style illustration, bold black ink outlines, minimal flat colours, no text, pure white background,
> centered with generous margin. Recurring character Ema: a 14-year-old girl with brown hair in a ponytail,
> yellow hoodie and jeans.

| Soubor | Kapitola | Co má být na obrázku (doplnit za společný začátek) | Dočasně z Drive |
|---|---|---|---|
| `uvod.webp` | úvod | Ema stands in front of her class holding note cards, classmates at desks watching, teacher at the side, she looks slightly nervous but determined (watercolour feel allowed) | 08_kultivovany_projev.png |
| `ortoepie.webp` | Výslovnost | Ema at a desk with an open pronunciation dictionary, practising words in front of a small mirror | fon-k-l09-prirucky.png |
| `prizvuk.webp` | Přízvuk a takt | Ema tapping a rhythm on the desk with a pencil while reading a word aloud, small accent mark above the first syllable shown as a simple shape (no letters) | fon-k-l10-takt.png |
| `duraz.webp` | Důraz | Ema speaking and leaning forward, one big bold speech bubble among small ones (empty bubbles, no text) | fon-k-l12-emfaze.png |
| `intonace.webp` | Intonace | Two speech bubbles side by side: one with a falling line, one with a rising line; Ema beside them | 07_intonace.png |
| `pauza.webp` | Pauza | Ema pausing with a calm breath, finger raised, an empty thought cloud above her | fon-k-l10-pauzy.png |
| `hlas.webp` | Hlas | Ema with a volume slider and a metronome next to her, sound waves coming from her mouth | fon-k-l12-barva.png |
| `gesta.webp` | Řeč těla | Ema standing upright, open gesture with one hand, smiling and looking at the audience | Muž ukazuje.png |
| `monolog.webp` | Monolog | Ema giving her presentation at the front of the classroom, three note cards in hand | fon-k-l09-styly.png |
| `dialog.webp` | Dialog | Ema and a classmate (boy, green T-shirt) talking face to face, she is listening attentively and nodding | Žena a muž mluví s dítětem.png |
| `hodnoceni.webp` | Hodnocení | Teacher giving Ema friendly feedback after the presentation, classmates clapping in the background | fon-k-l09-projev.png |

Postup po dodání: PNG z ChatGPT na Drive → oříznout okraje, max. 900 px do WebP, téměř bílé pixely na bílou
→ `obrazky/<soubor>` (stejný název) → `./tools/nahled.sh kultura-projevu` (tahy ruky se přepočítají).
