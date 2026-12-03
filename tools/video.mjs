// Výroba videa: přehrávač v renderovacím režimu (?render) s virtuálním časem, snímek po snímku do ffmpeg.
// Použití: node tools/video.mjs <adresar-nahledu> <vystup-bez-zvuku.mp4> <udalosti.json> [fps]
// Zvuk (hlas + hudba) přimíchá tools/video.sh podle zapsaných událostí.
import {chromium} from 'playwright';
import {spawn} from 'node:child_process';
import {createServer} from 'node:http';
import {readFile, writeFile} from 'node:fs/promises';
import {extname, join} from 'node:path';

const [dir, out, udalostiSoubor, fpsArg] = process.argv.slice(2);
const FPS = +(fpsArg || 30), KROK = 1000 / FPS, W = 1920, H = 1080;
const MIME = {'.html': 'text/html', '.json': 'application/json', '.webp': 'image/webp', '.png': 'image/png',
  '.mp3': 'audio/mpeg', '.woff2': 'font/woff2', '.txt': 'text/plain; charset=utf-8'};

const srv = createServer(async (req, res) => {
  try {
    const p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
    const b = await readFile(join(dir, p === '/' ? 'index.html' : p));
    res.writeHead(200, {'content-type': MIME[extname(p)] || 'application/octet-stream'}); res.end(b);
  } catch { res.writeHead(404); res.end(); }
}).listen(0);
const port = srv.address().port;

const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || undefined,
  args: ['--autoplay-policy=no-user-gesture-required', '--mute-audio']});
const page = await browser.newPage({viewport: {width: W, height: H}, deviceScaleFactor: 1});
page.on('pageerror', e => console.error('Chyba stránky:', e.message));

// virtuální čas: performance.now, requestAnimationFrame a časovače běží jen tehdy, když je posuneme
await page.addInitScript(() => {
  let now = 0, rid = 0, tid = 0; const raf = [], tim = [];
  performance.now = () => now;
  window.requestAnimationFrame = cb => { raf.push([++rid, cb]); return rid; };
  window.cancelAnimationFrame = id => { const i = raf.findIndex(x => x[0] === id); if (i >= 0) raf.splice(i, 1); };
  window.setTimeout = (f, ms = 0, ...a) => { tim.push({id: ++tid, at: now + ms, f, a}); return tid; };
  window.setInterval = (f, ms = 0, ...a) => { tim.push({id: ++tid, at: now + ms, f, a, ev: Math.max(1, ms)}); return tid; };
  window.clearTimeout = window.clearInterval = id => { const i = tim.findIndex(x => x.id === id); if (i >= 0) tim.splice(i, 1); };
  window.__zvuk = [];
  HTMLMediaElement.prototype.play = function () { window.__zvuk.push({typ: 'play', src: this.getAttribute('src') || this.src, t: now, od: this.currentTime}); return Promise.resolve(); };
  HTMLMediaElement.prototype.pause = function () { window.__zvuk.push({typ: 'pause', src: this.getAttribute('src') || this.src, t: now}); };
  window.__krok = ms => {
    now += ms;
    for (const t of tim.filter(t => t.at <= now)) { try { typeof t.f === 'function' && t.f(...t.a); } catch (e) { console.error(e); }
      if (t.ev) t.at += t.ev; else tim.splice(tim.indexOf(t), 1); }
    for (const [, cb] of raf.splice(0)) { try { cb(now); } catch (e) { console.error(e); } }
  };
});

await page.goto(`http://localhost:${port}/index.html?render`);
// stránka má virtuální časovače, proto čekáme z Node (waitForFunction by používal její requestAnimationFrame)
for (let i = 0; ; i++) {
  if (await page.evaluate(() => !!window.__nacteno)) break;
  if (i > 300) throw new Error('Přehrávač se nenačetl');
  await new Promise(r => setTimeout(r, 200));
}
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(1500);
const celkem = await page.evaluate(() => total());
console.log(`Délka podle přehrávače: ${celkem.toFixed(1)} s, ${FPS} fps`);

const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
  '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(FPS), out], {stdio: ['pipe', 'inherit', 'inherit']});
const cdp = await page.context().newCDPSession(page);
const snimek = async () => {
  const {data} = await cdp.send('Page.captureScreenshot', {format: 'jpeg', quality: 92, clip: {x: 0, y: 0, width: W, height: H, scale: 1}});
  const b = Buffer.from(data, 'base64');
  if (!ff.stdin.write(b)) await new Promise(r => ff.stdin.once('drain', r));
};

await page.evaluate(() => { window.__play(0); });
let n = 0, dohra = Math.round(1.5 * FPS), t0 = Date.now();
while (true) {
  const bezi = await page.evaluate(k => { __krok(k); return window.__bezi(); }, KROK);
  await snimek(); n++;
  if (!bezi && --dohra <= 0) break;
  if (process.env.MAX_S && n >= +process.env.MAX_S * FPS) break;
  if (n % (FPS * 10) === 0) {
    const s = n / FPS; console.log(`${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')} / ${Math.floor(celkem / 60)}:${String(Math.round(celkem % 60)).padStart(2, '0')}  (${((Date.now() - t0) / 1000).toFixed(0)} s)`);
  }
  if (n > (celkem + 60) * FPS) { console.error('Přehrávání neskončilo, ukončuji.'); break; }
}
ff.stdin.end();
await new Promise(r => ff.on('close', r));
const zvuk = await page.evaluate(() => window.__zvuk);
const hudba = await page.evaluate(() => window.__hudba());
await writeFile(udalostiSoubor, JSON.stringify({fps: FPS, snimku: n, delka: n / FPS, zvuk, hudba}, null, 1));
console.log(`Hotovo: ${n} snímků (${(n / FPS).toFixed(1)} s) za ${((Date.now() - t0) / 1000).toFixed(0)} s`);
await browser.close(); srv.close();
