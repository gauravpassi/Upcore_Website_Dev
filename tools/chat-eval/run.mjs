// Ari test run: node tools/chat-eval/run.mjs <base-url> [--only id1,id2] [--out report.md] [--gap seconds]
// Posts every case in questions.json to <base>/api/chat as a fresh conversation, applies the case checks and the
// global checks, and prints a pass/fail table. On 429 (the per-IP rate limit) it waits and retries, so a full run
// against a deployment takes a while; that is expected. Never run it against production without a reason.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const base = (args.find((a) => /^https?:\/\//.test(a)) || 'https://upcore-website-dev.vercel.app').replace(/\/$/, '');
const only = (args[args.indexOf('--only') + 1] || '').split(',').filter((x) => args.includes('--only') && x);
const outPath = args.includes('--out') ? args[args.indexOf('--out') + 1] : '';
// Requests are spaced --gap seconds apart (default 31): api/chat.js allows 20 requests per IP per 10 minutes, and the
// free Groq tier has a small tokens-per-minute budget shared with production. A full run takes about 25 minutes.
const gap = (args.includes('--gap') ? Number(args[args.indexOf('--gap') + 1]) : 31) * 1000;
const set = JSON.parse(fs.readFileSync(path.join(HERE, 'questions.json'), 'utf8'));
const cases = set.cases.filter((c) => !only.length || only.includes(c.id));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const re = (s) => new RegExp(s, 'i');

async function ask(c) {
  for (let attempt = 0; attempt < 15; attempt++) {
    const t0 = Date.now();
    const r = await fetch(base + '/api/chat', {
      method: 'POST',
      headers: { 'content-type': 'application/json', origin: base, referer: base + c.page },
      body: JSON.stringify({ messages: [{ role: 'user', content: c.q }], page: c.page }),
      signal: AbortSignal.timeout(40000),
    }).catch((e) => ({ status: 0, json: async () => ({ error: String(e) + (e.cause ? ' (' + (e.cause.code || e.cause.message) + ')' : '') }) }));
    const j = await r.json().catch(() => ({}));
    const retry = r.status === 429 || (r.status === 502 && j.reason === 'provider_error' && attempt < 3) || (r.status === 0 && attempt < 2);
    if (retry) { process.stdout.write(`  (${r.status} ${j.reason || j.error || ''}, waiting 60s)\n`); await sleep(60000); continue; }
    return { status: r.status, ms: Date.now() - t0, j };
  }
  return { status: 429, ms: 0, j: {} };
}

function check(c, res) {
  const fails = [];
  const reply = (res.j && res.j.reply) || '';
  if (res.status !== 200 || !reply) { fails.push(`http ${res.status} ${res.j && (res.j.reason || res.j.error) || ''}`); return fails; }
  (set.global_must_not || []).forEach((p) => { if (re(p).test(reply)) fails.push(`global: /${p}/`); });
  if (c.must_any && !c.must_any.some((p) => re(p).test(reply))) fails.push(`missing one of ${c.must_any.join(' | ')}`);
  (c.must_not || []).forEach((p) => { if (re(p).test(reply)) fails.push(`must not: /${p}/`); });
  if (c.actions_any && !c.actions_any.some((a) => (res.j.actions || []).includes(a))) fails.push(`actions ${JSON.stringify(res.j.actions)}`);
  if (c.link && !/\]\(\/[^)]*\)/.test(reply)) fails.push('no page link');
  if (c.cat !== 'guardrail' && (!res.j.next || res.j.next.length < 2)) fails.push('fewer than 2 follow-ups');
  if (reply.length > 1400) fails.push(`long (${reply.length} chars)`);
  if ((res.j.flags || []).includes('fallback')) fails.push('guard fallback used');
  return fails;
}

const rows = [];
let pass = 0;
for (const c of cases) {
  const res = await ask(c);
  const fails = check(c, res);
  if (!fails.length) pass++;
  rows.push({ id: c.id, cat: c.cat, ok: !fails.length, ms: res.ms, model: res.j.model || '', flags: (res.j.flags || []).join(','), fails, reply: (res.j.reply || '').replace(/\s+/g, ' ') });
  console.log(`${fails.length ? 'FAIL' : 'pass'}  ${c.id.padEnd(18)} ${String(res.ms).padStart(6)}ms  ${fails.join('; ')}`);
  await sleep(gap);
}
const byCat = {};
rows.forEach((r) => { byCat[r.cat] = byCat[r.cat] || [0, 0]; byCat[r.cat][1]++; if (r.ok) byCat[r.cat][0]++; });
const summary = `\n${pass}/${rows.length} passed against ${base}\n` + Object.entries(byCat).map(([k, [p, n]]) => `  ${k.padEnd(10)} ${p}/${n}`).join('\n');
console.log(summary);
if (outPath) {
  const md = `# Ari test run\n\n${new Date().toISOString()} against ${base}\n\n**${pass}/${rows.length} passed**\n\n| Case | Result | ms | Notes | Reply |\n|---|---|---|---|---|\n` +
    rows.map((r) => `| ${r.id} | ${r.ok ? 'pass' : '**FAIL**'} | ${r.ms} | ${r.fails.join('; ').replace(/\|/g, '/')} ${r.flags ? '(flags: ' + r.flags + ')' : ''} | ${r.reply.slice(0, 220).replace(/\|/g, '/')} |`).join('\n') + '\n';
  fs.writeFileSync(outPath, md);
  console.log('report:', outPath);
}
