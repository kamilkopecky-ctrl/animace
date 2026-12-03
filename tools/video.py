#!/usr/bin/env python3
"""Výroba MP4 z náhledu animace (snímek po snímku, s hlasem a hudbou).

Použití:
  ./tools/nahled.sh <projekt> <slozka>
  python3 tools/video.py <slozka> projekty/<projekt>/video/<projekt>.mp4 [--fps 30] [--max-s 20]

Jak to funguje: přehrávač (tools/prehravac/index.html) běží v Chromiu bez obrazovky s virtuálním časem.
Každý snímek se posune čas o 1/fps s, proběhnou animační kroky a pořídí se snímek plátna 1920×1080.
Spuštění hlasových nahrávek se zaznamená a zvuk se pak smíchá v ffmpeg: hlas + hudba ze scény,
hudba se pod hlasem ztiší (stejné hodnoty jako v přehrávači) a na konci se ztlumí.
"""
import argparse
import functools
import http.server
import json
import subprocess
import sys
import threading
import time
from pathlib import Path
from urllib.parse import unquote, urlparse

from playwright.sync_api import sync_playwright

W, H = 1920, 1080

VIRTUALNI_CAS = """
(() => {
  let T = 0; const q = [];
  performance.now = () => T;
  window.requestAnimationFrame = cb => { q.push(cb); return q.length; };
  window.cancelAnimationFrame = () => {};
  window.__krok = ms => { T += ms; const c = q.splice(0); for (const f of c) { try { f(T); } catch (e) { console.error(e); } } };
  window.__zvuk = [];
  const P = HTMLMediaElement.prototype;
  P.play = function () { window.__zvuk.push({src: this.src, t: T / 1000, od: this.currentTime || 0}); return Promise.resolve(); };
  P.pause = function () {};
})();
"""

CSS = """
html,body{margin:0!important;overflow:hidden!important;background:#fff!important}
#stage{position:fixed!important;left:0!important;top:0!important;width:1920px!important;height:1080px!important;
 aspect-ratio:auto!important;border-radius:0!important;box-shadow:none!important;z-index:2147483000!important}
"""


def server(slozka):
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(slozka))
    http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def natoc(slozka, mp4_bez_zvuku, fps, max_s):
    srv = server(slozka)
    url = f"http://127.0.0.1:{srv.server_address[1]}/"
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg",
                           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                           str(mp4_bez_zvuku)], stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg.on("pageerror", lambda e: print("CHYBA STRÁNKY:", e, file=sys.stderr))
        pg.add_init_script(VIRTUALNI_CAS)
        pg.goto(url)
        pg.wait_for_function("window.__S && window.__S() && document.fonts.status === 'loaded'", timeout=60000)
        time.sleep(3)                                     # obrázky, hlasy, ruka
        pg.add_style_tag(content=CSS)
        pg.evaluate("window.dispatchEvent(new Event('resize'))")
        celkem = pg.evaluate("total()")
        print(f"Délka podle přehrávače: {celkem:.1f} s, {fps} fps")
        cdp = pg.context.new_cdp_session(pg)
        pg.evaluate("() => { document.getElementById('bPlay').click(); }")
        krok = 1000 / fps
        n, dohra, t0 = 0, round(1.5 * fps), time.time()
        while True:
            bezi = pg.evaluate(f"(() => {{ __krok({krok}); return !document.getElementById('bStop').disabled; }})()")
            img = cdp.send("Page.captureScreenshot", {"format": "jpeg", "quality": 92,
                                                      "clip": {"x": 0, "y": 0, "width": W, "height": H, "scale": 1}})
            import base64
            ff.stdin.write(base64.b64decode(img["data"]))
            n += 1
            if not bezi:
                dohra -= 1
                if dohra <= 0:
                    break
            if max_s and n >= max_s * fps:
                break
            if n > (celkem + 60) * fps:
                print("Přehrávání neskončilo, ukončuji.", file=sys.stderr)
                break
            if n % (fps * 15) == 0:
                s = n / fps
                print(f"  {int(s // 60)}:{int(s % 60):02d} / {int(celkem // 60)}:{int(celkem % 60):02d}"
                      f"  ({time.time() - t0:.0f} s)", flush=True)
        zvuk = pg.evaluate("window.__zvuk")
        hudba = pg.evaluate("hudbaCfg()")
        b.close()
    ff.stdin.close()
    ff.wait()
    srv.shutdown()
    return n / fps, zvuk, hudba


def smichej(slozka, video, vystup, delka, zvuk, hudba):
    hlasy, rec = [], []
    for z in zvuk:
        path = unquote(urlparse(z["src"]).path).lstrip("/")
        if path.startswith("hlas/"):
            hlasy.append((slozka / path, z["t"]))
    vstupy = ["-i", str(video)]
    filtr = []
    mix = []
    k = 1
    if hudba.get("soubor"):
        hd = slozka / "hudba" / hudba["soubor"]
        vstupy += ["-stream_loop", "-1", "-i", str(hd)]
        hl, pod, R = hudba.get("hlasitost", 0.25), hudba.get("pod_hlasem", 0.11), 0.35
        # ztišení pod hlasem: lichoběžník kolem každé nahrávky (plynulý náběh a doběh)
        delky = []
        for f, t in hlasy:
            d = float(json.loads((f.with_suffix(".timing.json")).read_text())["character_end_times_seconds"][-1])
            delky.append((t, t + d))
        tr = "+".join(f"clip(min((t-{a - R:.2f})/{R},({b + R:.2f}-t)/{R}),0,1)" for a, b in delky) or "0"
        filtr.append(f"[1:a]atrim=0:{delka:.2f},asetpts=PTS-STARTPTS,"
                     f"volume='{hl}-({hl - pod})*min(1,{tr})':eval=frame,"
                     f"afade=t=out:st={max(0, delka - 3):.2f}:d=3[m]")
        mix.append("[m]")
        k = 2
    for i, (f, t) in enumerate(hlasy):
        vstupy += ["-i", str(f)]
        ms = round(t * 1000)
        filtr.append(f"[{k + i}:a]adelay={ms}|{ms}[v{i}]")
        mix.append(f"[v{i}]")
    filtr.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{delka:.2f}[a]")
    cmd = ["ffmpeg", "-loglevel", "error", "-y", *vstupy, "-filter_complex", ";".join(filtr),
           "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
           str(vystup)]
    subprocess.run(cmd, check=True)
    return len(hlasy)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slozka")
    ap.add_argument("vystup")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--max-s", type=float, default=0)
    a = ap.parse_args()
    slozka, vystup = Path(a.slozka).resolve(), Path(a.vystup).resolve()
    vystup.parent.mkdir(parents=True, exist_ok=True)
    tmp = vystup.with_suffix(".bez-zvuku.mp4")
    t0 = time.time()
    delka, zvuk, hudba = natoc(slozka, tmp, a.fps, a.max_s)
    n = smichej(slozka, tmp, vystup, delka, zvuk, hudba)
    tmp.unlink()
    print(f"Hotovo: {vystup} ({delka:.1f} s, {n} nahrávek hlasu) za {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
