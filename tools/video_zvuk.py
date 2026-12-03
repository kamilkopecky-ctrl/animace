#!/usr/bin/env python3
"""Přimíchá k obrazu z tools/video.mjs hlas a hudbu.

Použití: python3 tools/video_zvuk.py <udalosti.json> <adresar-nahledu> <obraz.mp4> <vystup.mp4>

Hlas: každý úsek začíná v čase, kdy ho přehrávač spustil (záznam v udalosti.json).
Hudba: hlasitost podle scény (hudba.hlasitost), pod hlasem se plynule ztiší na hudba.pod_hlasem,
na konci 2,5 s doznívá.
"""
import json
import subprocess
import sys
from pathlib import Path


def delka(soubor):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(soubor)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def main(udalosti, adresar, obraz, vystup):
    U = json.loads(Path(udalosti).read_text(encoding="utf-8"))
    adresar = Path(adresar)
    konec = U["delka"]
    hlasy, hudba_t = [], None
    for e in U["zvuk"]:
        if e["typ"] != "play":
            continue
        src = e["src"].split("?")[0]
        if src.startswith("hlas/"):
            hlasy.append((e["t"] / 1000, adresar / src))
        elif src.startswith("hudba/") and hudba_t is None:
            hudba_t = e["t"] / 1000

    vstupy = ["-i", str(obraz)]
    filtry, stopy = [], []
    useky = []
    for i, (t, f) in enumerate(hlasy, 1):
        vstupy += ["-i", str(f)]
        ms = round(t * 1000)
        filtry.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={ms}|{ms}[h{i}]")
        stopy.append(f"[h{i}]")
        useky.append((t, t + delka(f)))

    h = U.get("hudba") or {}
    if h.get("soubor") and (h.get("hlasitost") or 0) > 0 and hudba_t is not None:
        n = len(hlasy) + 1
        vstupy += ["-stream_loop", "-1", "-i", str(adresar / "hudba" / h["soubor"])]
        hl, pod = h.get("hlasitost", 0.25), h.get("pod_hlasem", 0.11)
        # plynulé ztišení: 0,3 s náběh před hlasem, 0,5 s návrat po něm
        cleny = [f"clip((t-{a - 0.3:.2f})/0.3,0,1)*clip(({b + 0.5:.2f}-t)/0.5,0,1)" for a, b in useky] or ["0"]
        obalka = f"{hl}-{hl - pod:.3f}*min(1,{'+'.join(cleny)})"
        ms = round(hudba_t * 1000)
        filtry.append(f"[{n}:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:{konec - hudba_t:.3f},"
                      f"volume='{obalka}':eval=frame,afade=t=out:st={max(0, konec - hudba_t - 2.5):.3f}:d=2.5,"
                      f"adelay={ms}|{ms}[hud]")
        stopy.append("[hud]")

    if not stopy:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(obraz), "-c", "copy", str(vystup)], check=True)
        return
    filtry.append(f"{''.join(stopy)}amix=inputs={len(stopy)}:normalize=0:duration=longest,"
                  f"atrim=0:{konec:.3f},alimiter=limit=0.95[a]")
    skript = Path(vystup).with_suffix(".filtry.txt")
    skript.write_text(";\n".join(filtry), encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *vstupy, "-filter_complex_script", str(skript),
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", str(vystup)], check=True)
    skript.unlink()
    print(f"Video: {vystup} ({delka(vystup):.1f} s, {len(hlasy)} úseků hlasu)")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
