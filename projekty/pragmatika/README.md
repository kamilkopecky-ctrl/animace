# Pragmatika češtiny

- **Stav:** rozpracováno – rozšířená verze (cca 10–11 min), **schváleno, video hotové** (`video/pragmatika-cestiny.mp4`, 11:21, finální: písma z assets/fonty, interpunkce, odkaz nad rukou), popis pro YouTube v `youtube-popis.md`; **hlas namluven**
  (20 úseků, Eleven v4, cca 8 min mluveného slova), hudba Learning Together.
- **Zdroj obsahu:** Lucie Saicová Římalová, Pragmatika (Karolinum 2014),
  https://ucjtk.ff.cuni.cz/wp-content/uploads/sites/57/2015/11/pragmatika.pdf
  – příručka je jen **inspirace** (Kamil, 3. 12.): nemusíme se jí držet doslova, příklady (výlet třídy) jsou naše vlastní.
- **Zadání (Kamil, 3. 12.):** dějová nit = třída plánuje školní výlet (Tereza, Ondra, Marek, Ema, paní učitelka);
  osnova: úvod („Je tu zima“), jak spolu mluvíme, záměr mluvčího, perspektiva a strategie, přesvědčování
  a argumentace, manipulace a asertivita, presupozice, reference a deixe, závěr.
- **Náhled:** https://claude.ai/artifact/TvPSTGDADjMkTEiNFJmdGp
- **Rozvržení:** mřížka 3 × 3 – uprostřed úvod, kolem 7 kapitol a „Zapamatujme si“; každá kapitola má dva záběry
  (A, B) a dva úseky hlasu (`NNa-…`, `NNb-…`), Perspektiva a Manipulace mají navíc prostřední záběr (`NNa2-…`).
  Závěr: zoom na „Je tu zima.“, slajd Zapamatujme si s Terezou, poděkování s Kamilem, oběma zdroji a ohňostrojem.

| Soubor | Co to je |
|---|---|
| `navrh.py` | návrh plátna a texty hlasu → `scena.json` + `hlas/*.txt` |
| `scena.json` | scéna pro editor a přehrávač |
| `TEXTY.md` | přehled textů po záběrech |
| `hlas/` | texty k namluvení + nahrávky (20 úseků) |
| `obrazky/` | komiksové obrázky z Drive (`pragmatika-*.png`) a Kamilova fotka, oříznuté do WebP, + tahy ruky `.tahy.json` |
| `video/` | hotové MP4 |
| `youtube-popis.md` | název, popis s kapitolami, zdroje a štítky pro YouTube |

## Změny 3. 12. večer (Kamil je omylem zadával v obecném chatu – přeneseno sem)
- Mapa (slajd 14): špendlík Olomouce přesunut z Čech na Moravu (`obrazky/mapa-olomouc.webp`, na Drive zůstal původní).
- Manipulace: na plátně i v hlase „Přesvědčování hraje otevřeně: druhý se rozhodne sám. Manipulace mu volbu bere.“
  (dřív nepřesné „přesvědčování dává důvody“ – důvody dává argumentace); obrana před manipulací má vlastní záběr
  `manipulace-1b` (slajd 18) + nový úsek hlasu `05a2-manipulace`.
- Deixe (slajd 24): začíná zprávami ve skupině, „Jízdenky na ten vlak už mám“ (místo autobusu); já/tady/zítra barevně.
- Deixe (slajd 25): „Středem deixe bývá mluvčí, v našem příkladu Tereza“, „tady“ = místo, kde je Tereza,
  „zítra“ = den po tom, co zprávu napsala; oslovení „paní učitelko“.
- Výslovnost deixe → [dejkse] přes `assets/vyslovnost.json`; úseky 05a, 05a2, 07a, 07b přemluveny (v4).
- Slajd 26: velký zoom na „Je tu zima.“; slajd 27: nadpis „ZAPAMATUJME SI“, uprostřed Tereza s rozpaženýma rukama
  (`obrazky/tereza-prezentuje.webp`, Drive: pragmatika-tereza-prezentuje.png).
- Poslední slajd: Děkuji za pozornost, obrázek Kamila, „Další vzdělávací videa najdete na:“ + youtube.com/kopeckyk,
  zdroje dole (Saicová Římalová: Pragmatika · Hirschová: Pragmatika v češtině), ohňostroj.
- Jednopísmenné předložky se nezalamují na konec řádku (`zalom()` v navrh.py).
- **Otevřené:** Kamil chce otestovat hotové MP4 (`./tools/video.sh pragmatika`) a **popis videa na YouTube**
  (sem patří i nakladatelství a rok zdrojů: Saicová Římalová, Pragmatika, Karolinum 2014; Hirschová, Pragmatika
  v češtině – nakladatelství a rok ověřit).
