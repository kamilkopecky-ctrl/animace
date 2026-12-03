# Pragmatika češtiny

- **Stav:** rozpracováno – rozšířená verze (cca 9–10 min podle odhadu editoru), čeká na Kamilovy úpravy plátna
  a schválení; **hlas zatím nenamluven** (namluvit až po schválení, 18 úseků v `hlas/`).
- **Zdroj obsahu:** Lucie Saicová Římalová, Pragmatika (Karolinum 2014),
  https://ucjtk.ff.cuni.cz/wp-content/uploads/sites/57/2015/11/pragmatika.pdf
  – příručka je jen **inspirace** (Kamil, 3. 12.): nemusíme se jí držet doslova, příklady (výlet třídy) jsou naše vlastní.
- **Zadání (Kamil, 3. 12.):** dějová nit = třída plánuje školní výlet (Tereza, Ondra, Marek, Ema, paní učitelka);
  osnova: úvod („Je tu zima“), jak spolu mluvíme, záměr mluvčího, perspektiva a strategie, přesvědčování
  a argumentace, manipulace a asertivita, presupozice, reference a deixe, závěr.
- **Náhled:** https://claude.ai/artifact/TvPSTGDADjMkTEiNFJmdGp
- **Rozvržení:** mřížka 3 × 3 – uprostřed úvod, kolem 7 kapitol a „Zapamatujme si“; každá kapitola má dva záběry
  (A, B) a dva úseky hlasu (`NNa-…`, `NNb-…`).

| Soubor | Co to je |
|---|---|
| `navrh.py` | návrh plátna a texty hlasu → `scena.json` + `hlas/*.txt` |
| `scena.json` | scéna pro editor a přehrávač |
| `TEXTY.md` | přehled textů po záběrech |
| `hlas/` | texty k namluvení (18 úseků) |
| `obrazky/` | 14 komiksových obrázků z Drive (`pragmatika-*.png`), oříznuté do WebP, + tahy ruky `.tahy.json` |
| `video/` | hotové MP4 (zatím žádné) |
