# Vzdělávací animace

Krátké vzdělávací animace: text psaný tužkou, obrázky „kreslené“ tužkou, posuny a zoom po plátně,
mluvené slovo (ElevenLabs) a hudba v pozadí (Suno). Obrázky připravuje ChatGPT.

## Struktura
| Cesta | Co to je |
|---|---|
| `styl/STYL.md` | grafický styl (převzatý z Kamilových animací) |
| `assets/ruka-tuzka.png`, `assets/ruka-fix.png` | realistické ruce (tužka / fix), hroty v `assets/ruky.json` |
| `projekty/<nazev>/hlas/*.txt` | texty k namluvení, jeden soubor = jeden úsek |
| `projekty/<nazev>/hlas/*.mp3` | hotové nahrávky (vytváří GitHub Actions) |
| `projekty/<nazev>/hlas/*.timing.json` | časy znaků pro synchronizaci textu s hlasem |
| `tools/tts.py` | namluvení textů přes ElevenLabs |
| `.github/workflows/hlas.yml` | automatické namlouvání na GitHubu |

## Klíč pro ElevenLabs (jednorázové nastavení)
Klíč se **nikdy neukládá do souborů v repozitáři**. Patří do tajných proměnných GitHubu:

1. Na GitHubu otevřete repozitář → **Settings** → **Secrets and variables** → **Actions**.
2. Záložka **Secrets** → **New repository secret**
   - Name: `ELEVENLABS_API_KEY`
   - Secret: váš klíč z elevenlabs.io (Profile → API Keys)
3. Záložka **Variables** → **New repository variable**
   - `ELEVENLABS_VOICE_ID` jen pokud chcete jiný hlas než výchozí `4wpciNAsk7ENssuc9Vbo` (zapsaný v `tools/tts.py`)
   - volitelně `ELEVENLABS_MODEL_ID` (výchozí `eleven_multilingual_v2`, umí česky)

Hodnotu tajemství po uložení už nikdo neuvidí, ani Claude; workflow ho jen použije při volání ElevenLabs.

## Jak se namlouvá
- Stačí přidat nebo změnit `.txt` v `projekty/*/hlas/` a pushnout. Workflow vygeneruje `.mp3`
  a `.timing.json` a sám je commitne.
- Ručně: záložka **Actions** → „Namluvit texty (ElevenLabs)“ → **Run workflow** (volba přegenerovat vše).
- Lokálně na vlastním počítači: zkopírovat `.env.example` na `.env`, doplnit klíč a spustit
  `python3 tools/tts.py`.
