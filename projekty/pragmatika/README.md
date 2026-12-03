# Pragmatika češtiny

- **Stav:** rozpracováno – rozšířená verze (cca 10–11 min), čeká na Kamilovo schválení; **hlas namluven**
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
| `video/` | hotové MP4 (zatím žádné) |
