#!/usr/bin/env python3
"""Namluví texty přes ElevenLabs.

Pro každý soubor projekty/<projekt>/hlas/*.txt vytvoří vedle něj:
  <nazev>.mp3            zvuk
  <nazev>.timing.json    časy jednotlivých znaků (pro synchronizaci psaní textu s hlasem)

Klíč se čte z proměnné prostředí ELEVENLABS_API_KEY (GitHub secret nebo lokální .env),
nikdy ne ze souboru v repozitáři.

Použití: python3 tools/tts.py [--projekt=nazev] [--useky=id1,id2] [--force] [cesta/k/souboru.txt ...]   (bez argumentů: všechny .txt bez .mp3)
Namlouvá se jen na vyžádání, po schválení animace.
Volba --force přegeneruje i existující.
"""
import base64, json, os, sys, urllib.request, urllib.error
from pathlib import Path

DEFAULT_VOICE = "4wpciNAsk7ENssuc9Vbo"  # Kamilův hlas (není tajné)
ROOT = Path(__file__).resolve().parent.parent


def load_dotenv():
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


def synth(text, key, voice, model):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_128"
    body = json.dumps({
        "text": text,
        "model_id": model,
        "voice_settings": {"stability": float(os.environ.get("ELEVENLABS_STABILITY") or 0.35), "similarity_boost": 0.75,
                           "style": float(os.environ.get("ELEVENLABS_STYLE") or 0.4), "use_speaker_boost": True},
    }).encode()
    req = urllib.request.Request(url, data=body, method="POST", headers={
        "xi-api-key": key, "Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.load(r)


def list_voices(key):
    req = urllib.request.Request("https://api.elevenlabs.io/v1/voices", headers={"xi-api-key": key})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            for v in json.load(r).get("voices", []):
                print(f"  {v.get('voice_id')}  {v.get('name')}  ({(v.get('labels') or {}).get('language', '')})")
    except urllib.error.HTTPError as e:
        print(f"::warning::ElevenLabs odmítl klíč (HTTP {e.code}): {e.read().decode(errors='replace')[:300]}")


def vyslovnost(text):
    """Přepis slov, která ElevenLabs čte špatně (assets/vyslovnost.json, např. deixe -> dejkse)."""
    import re
    f = ROOT / "assets" / "vyslovnost.json"
    if not f.exists():
        return text
    for z, na in json.loads(f.read_text(encoding="utf-8")).items():
        if z.startswith("_"):
            continue
        text = re.sub(r"\b" + re.escape(z), lambda m: (na[0].upper() + na[1:]) if m.group(0)[0].isupper() else na,
                      text, flags=re.IGNORECASE)
    return text


def main(argv):
    load_dotenv()
    key = os.environ.get("ELEVENLABS_API_KEY")
    voice = os.environ.get("ELEVENLABS_VOICE_ID") or DEFAULT_VOICE
    model = os.environ.get("ELEVENLABS_MODEL_ID") or "eleven_v4"
    if not key:
        msg = "Chybí ELEVENLABS_API_KEY (Settings → Secrets and variables → Actions → Secrets)."
        if os.environ.get("GITHUB_ACTIONS"):
            print(f"::warning::{msg} Nic se nenamlouvá.")
            return
        sys.exit(msg)
    if not voice:
        print("::warning::Klíč je v pořádku, ale chybí ELEVENLABS_VOICE_ID. Dostupné hlasy na účtu:")
        list_voices(key)
        return

    force = "--force" in argv
    projekt = next((a.split("=", 1)[1] for a in argv if a.startswith("--projekt=")), "*") or "*"
    useky = next((a.split("=", 1)[1] for a in argv if a.startswith("--useky=")), "")
    paths = [Path(a) for a in argv if not a.startswith("--")]
    if useky and projekt != "*":
        paths = [ROOT / "projekty" / projekt / "hlas" / f"{u.strip()}.txt" for u in useky.split(",") if u.strip()]
    if not paths:
        paths = sorted(ROOT.glob(f"projekty/{projekt}/hlas/*.txt"))
    done = 0
    for p in paths:
        mp3 = p.with_suffix(".mp3")
        if mp3.exists() and not force:
            continue
        text = p.read_text(encoding="utf-8").strip()
        if not text:
            continue
        text = vyslovnost(text)
        print(f"Namlouvám {p.relative_to(ROOT)} ({len(text)} znaků)…")
        try:
            res = synth(text, key, voice, model)
        except urllib.error.HTTPError as e:
            sys.exit(f"ElevenLabs vrátil chybu {e.code}: {e.read().decode(errors='replace')[:500]}")
        mp3.write_bytes(base64.b64decode(res["audio_base64"]))
        p.with_suffix(".timing.json").write_text(
            json.dumps(res.get("alignment"), ensure_ascii=False), encoding="utf-8")
        done += 1
    print(f"Hotovo, nově namluveno: {done}")


if __name__ == "__main__":
    main(sys.argv[1:])
