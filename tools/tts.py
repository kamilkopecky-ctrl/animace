#!/usr/bin/env python3
"""Namluví texty přes ElevenLabs.

Pro každý soubor projekty/<projekt>/hlas/*.txt vytvoří vedle něj:
  <nazev>.mp3            zvuk
  <nazev>.timing.json    časy jednotlivých znaků (pro synchronizaci psaní textu s hlasem)

Klíč se čte z proměnné prostředí ELEVENLABS_API_KEY (GitHub secret nebo lokální .env),
nikdy ne ze souboru v repozitáři.

Použití: python3 tools/tts.py [cesta/k/souboru.txt ...]   (bez argumentů: všechny .txt bez .mp3)
Volba --force přegeneruje i existující.
"""
import base64, json, os, sys, urllib.request, urllib.error
from pathlib import Path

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
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.75},
    }).encode()
    req = urllib.request.Request(url, data=body, method="POST", headers={
        "xi-api-key": key, "Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.load(r)


def main(argv):
    load_dotenv()
    key = os.environ.get("ELEVENLABS_API_KEY")
    voice = os.environ.get("ELEVENLABS_VOICE_ID")
    model = os.environ.get("ELEVENLABS_MODEL_ID") or "eleven_multilingual_v2"
    if not key or not voice:
        msg = "Chybí ELEVENLABS_API_KEY nebo ELEVENLABS_VOICE_ID (viz README)."
        if os.environ.get("GITHUB_ACTIONS"):
            print(f"::warning::{msg} Nic se nenamlouvá.")
            return
        sys.exit(msg)

    force = "--force" in argv
    paths = [Path(a) for a in argv if not a.startswith("--")]
    if not paths:
        paths = sorted(ROOT.glob("projekty/*/hlas/*.txt"))
    done = 0
    for p in paths:
        mp3 = p.with_suffix(".mp3")
        if mp3.exists() and not force:
            continue
        text = p.read_text(encoding="utf-8").strip()
        if not text:
            continue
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
