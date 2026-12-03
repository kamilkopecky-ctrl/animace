# Projekt Animace: pokyny pro Claude

Vlastní krátké vzdělávací animace (bez programu VideoScribe) pro Kamila Kopeckého (youtube.com/kopeckyk).
Komunikace česky.

## Co animace obsahuje
Text psaný tužkou, obrázky „kreslené“ tužkou (realistická ruka `assets/ruka.png`), posuny a zoom kamery
po plátně, hlas z ElevenLabs a hudba ze Suno. Obrázky připravuje Kamil v ChatGPT.

## Než začneš
Přečti `styl/STYL.md` (grafický styl převzatý z Kamilových animací) a `README.md`.

## Pravidla
- Klíč ElevenLabs je jen v GitHub secret `ELEVENLABS_API_KEY`; nikdy ho nezapisuj do souborů ani nevypisuj.
  Hlas generuje workflow `.github/workflows/hlas.yml` z `projekty/*/hlas/*.txt`.
- Obsah ber jen ze zadaného zdroje; nic nevymýšlej. Zkracovat smíš, přidávat ne.
- Videa pro E-Bezpečí: v závěru hlavní odkaz tématu a pracoviště („E-Bezpečí, pracoviště Institutu výzkumu
  a vzdělávání v oblasti digitálních technologií a kyberbezpečnosti, Pedagogická fakulta Univerzity Palackého
  v Olomouci“ + INSTITUT.UPOL.CZ).
- Nejdřív se doladí plátno a scénář (náhled), teprve potom výroba videa.
- Každý projekt v `projekty/<nazev>/`.
