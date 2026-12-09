// Social preview images, one per indexed page (2026-12-04).
// Reads the page list from sitemap.xml, takes each page's h1 (screen-reader-only text removed) and renders a
// 1200x630 card in the brand (petrol navy, one cyan beam through four panes, Geist) with headless Chrome.
// Output: images/og/pages/<slug>.jpg, where <slug> is the URL path with "/" as "__" ("home" for "/").
// chrome.py's write() uses a page's card when the file exists and falls back to images/og/upcore-v4.png.
// No dependencies (Node 22+, Chrome). Run from the repo root after build_all.py, then run build_all.py again
// so new pages pick up their card:   node tools/v4-build/build_og.mjs [--only /path,/path]
import http from 'node:http';
import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const OUT = path.join(ROOT, 'images', 'og', 'pages');
const CHROME = process.env.CHROME_PATH || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const only = (process.argv.find(a => a.startsWith('--only=')) || '').slice(7).split(',').filter(Boolean);
fs.mkdirSync(OUT, { recursive: true });

const KICK = [[/^\/$/, 'AI-Native Engineering'], [/^\/ai-native-engineering$/, 'AI-Native Engineering'],
  [/^\/ai-engineering-governance$/, 'AI Governance'], [/^\/(platform|business-process-automation)$/, 'Business Process Automation'],
  [/^\/fractional-ai-officer$/, 'Fractional AI Officer'], [/^\/forward-deployed-engineer$/, 'Fractional FDE'],
  [/^\/who-we-help\//, 'Who we help'], [/^\/results$/, 'Results'], [/^\/about$/, 'About Upcore'], [/^\/security$/, 'Security'],
  [/^\/contact$/, 'Contact'], [/^\/insights$/, 'Insights'], [/^\/insights\//, 'Insights'], [/^\/learn\//, 'Guide'],
  [/^\/compare\//, 'Comparison']];
const kicker = p => (KICK.find(([re]) => re.test(p)) || [0, 'Upcore Technologies'])[1];
const slug = p => p.replace(/^\/|\/$/g, '').replace(/\//g, '__') || 'home';
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const decode = s => s.replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&rsquo;|&#8217;/g, '’').replace(/&lsquo;/g, '‘')
  .replace(/&ldquo;/g, '“').replace(/&rdquo;/g, '”').replace(/&ndash;/g, '–').replace(/&mdash;/g, '—').replace(/&middot;/g, '·')
  .replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>');

function h1Of(file) {
  const html = fs.readFileSync(file, 'utf8');
  const m = html.match(/<h1\b[^>]*>([\s\S]*?)<\/h1>/i); if (!m) return null;
  let h = m[1].replace(/<span class="(?:sr|kit-sr)">[\s\S]*?<\/span>/g, '');
  return decode(h.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim()).replace(/\s+([.,:;?!])/g, '$1');
}

const pages = [...fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8').matchAll(/<loc>https?:\/\/[^/]+(\/[^<]*)<\/loc>/g)].map(m => m[1])
  .filter(p => !only.length || only.includes(p))
  .map(p => { const flat = path.join(ROOT, p === '/' ? 'index.html' : p.replace(/^\//, '') + '.html');
    return { p, file: fs.existsSync(flat) ? flat : path.join(ROOT, p.replace(/^\//, ''), 'index.html') }; })
  .filter(x => fs.existsSync(x.file)).map(x => ({ ...x, title: h1Of(x.file) })).filter(x => x.title);

const card = (k, t) => `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Geist;src:url(/fonts/geist-latin.woff2) format('woff2');font-weight:100 900;}
@font-face{font-family:GeistMono;src:url(/fonts/geist-mono-latin.woff2) format('woff2');font-weight:100 900;}
html,body{margin:0;width:1200px;height:630px;}
body{position:relative;overflow:hidden;color:#fff;font-family:Geist,sans-serif;background:radial-gradient(110% 95% at 88% 30%,#0C2D3D 0,#061A26 48%,#020D14 100%);}
.logo{position:absolute;left:72px;top:62px;height:42px;}
.k{position:absolute;left:72px;top:156px;display:flex;align-items:center;gap:16px;font:500 22px/1 GeistMono,monospace;color:#5EE3F5;}
.k i{width:10px;height:10px;border-radius:50%;background:#21D2ED;box-shadow:0 0 0 6px rgba(33,210,237,.18);}
h1{position:absolute;left:72px;top:212px;width:770px;margin:0;font-size:62px;line-height:1.06;letter-spacing:-.035em;font-weight:600;}
.beam{position:absolute;left:0;right:0;top:446px;height:2px;background:linear-gradient(90deg,rgba(33,210,237,0) 0,rgba(33,210,237,.18) 40%,#21D2ED 74%,#B5F5FC 100%);box-shadow:0 0 16px rgba(33,210,237,.6);}
.panes{position:absolute;right:86px;top:318px;display:flex;gap:48px;}
.panes span{width:20px;height:250px;border:1.5px solid rgba(125,230,246,.6);border-radius:3px;background:linear-gradient(180deg,rgba(125,230,246,.16),rgba(125,230,246,.02));transform:skewY(-9deg);}
.f{position:absolute;left:72px;bottom:58px;display:flex;gap:30px;font:500 20px/1 GeistMono,monospace;color:#8FA6B0;}
.f b{font-weight:500;color:#fff;}
</style></head><body><img class="logo" src="/images/upcore-logo-light-306.png" alt=""><p class="k"><i></i>${esc(k)}</p>
<h1>${esc(t)}</h1><div class="panes"><span></span><span></span><span></span><span></span></div><div class="beam"></div>
<p class="f"><b>upcoretech.com</b><span>ISO 27001 · ISO 9001 · CMMI Level 3</span></p></body></html>`;

// Static server for /fonts and /images (and a blank page to render on).
const MIME = { '.woff2': 'font/woff2', '.png': 'image/png', '.html': 'text/html' };
const srv = http.createServer((req, res) => {
  const f = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
  if (req.url === '/__blank') { res.writeHead(200, { 'content-type': 'text/html' }); return res.end('<!doctype html><title>og</title>'); }
  if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res);
});
await new Promise(r => srv.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${srv.address().port}`;

const port = 9300 + Math.floor(Math.random() * 500);
const ud = fs.mkdtempSync(path.join(os.tmpdir(), 'og-'));
const chrome = spawn(CHROME, ['--headless=new', '--hide-scrollbars', `--remote-debugging-port=${port}`, `--user-data-dir=${ud}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let tabs; for (let i = 0; i < 60; i++) { try { tabs = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json(); if (tabs.length) break; } catch {} await sleep(200); }
const ws = new WebSocket(tabs.find(x => x.type === 'page').webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const pend = new Map();
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } };
const send = (method, params = {}) => new Promise(r => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async x => (await send('Runtime.evaluate', { expression: x, returnByValue: true, awaitPromise: true })).result?.result?.value;

await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', { width: 1200, height: 630, deviceScaleFactor: 1, mobile: false });
await send('Page.navigate', { url: base + '/__blank' }); await sleep(500);
const frame = (await send('Page.getFrameTree')).result.frameTree.frame.id;
let n = 0;
for (const pg of pages) {
  await send('Page.setDocumentContent', { frameId: frame, html: card(kicker(pg.p), pg.title) });
  // Wait for fonts and the logo, then shrink long titles until they fit in three lines.
  await ev(`(async()=>{await document.fonts.ready;const i=document.querySelector('img');if(!i.complete)await new Promise(r=>{i.onload=i.onerror=r});
    const h=document.querySelector('h1');let s=62;while(h.scrollHeight>205&&s>38){s-=2;h.style.fontSize=s+'px';}return s})()`);
  const r = await send('Page.captureScreenshot', { format: 'jpeg', quality: 86, clip: { x: 0, y: 0, width: 1200, height: 630, scale: 1 } });
  fs.writeFileSync(path.join(OUT, slug(pg.p) + '.jpg'), Buffer.from(r.result.data, 'base64')); n++;
}
console.log(`og: ${n} cards in images/og/pages`);
ws.close(); chrome.kill(); srv.close();
