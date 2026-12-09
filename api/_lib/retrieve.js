// Ari's retrieval (2026-12-04): BM25 over api/_lib/rag-index.json, which tools/v4-build/build_rag.py builds
// from every public page at build time. No external service, no embeddings. Used by api/chat.js.
//   search(question, { previous, page, k }) -> up to k sections ({ u, t, h, x, score }), at most 2 per page,
//   service pages lifted over library articles, the visitor's current page lifted a little.
const INDEX = require('./rag-index.json');

const STOP = new Set(('a an and are as at be been but by can could do does for from had has have how i if in into is it its ' +
  'me my of on or our so than that the their them then there these they this to us was we were what when where which ' +
  'who why will with would you your about any some just also tell know need want like please').split(' '));
const SYN = {
  price: ['cost', 'pricing', 'fee', 'budget', 'proposal'], cost: ['price', 'pricing', 'fee', 'proposal'], pricing: ['price', 'cost', 'fee'],
  fee: ['price', 'cost'], expensive: ['cost', 'price'], secure: ['security'], security: ['secure', 'iso', 'protection', 'scan'],
  privacy: ['gdpr', 'data', 'personal'], data: ['privacy', 'security'], merge: ['gate', 'approved', 'approve', 'ship'],
  approve: ['gate', 'approved', 'decide'], approval: ['gate', 'approved'], gate: ['approved', 'approve', 'human'],
  ship: ['release', 'gate', 'decide'], release: ['ship', 'decide'], copilot: ['cursor', 'assistant', 'tool'], cursor: ['copilot', 'assistant'],
  pilot: ['start', 'trial', 'team'], start: ['pilot', 'call', 'begin'], begin: ['start', 'pilot'], call: ['discovery', 'book'],
  team: ['leadership', 'people', 'engineer'], founder: ['leadership', 'ceo'], who: ['leadership', 'team'], lead: ['leadership', 'founder', 'ceo'], leader: ['leadership', 'founder', 'ceo'],
  agent: ['automation', 'workflow'], automate: ['automation', 'agent', 'workflow'], automation: ['agent', 'workflow'],
  governance: ['policy', 'audit', 'spend', 'compliance'], compliance: ['governance', 'audit', 'regulation'],
  officer: ['fractional', 'caio'], fde: ['forward', 'deployed', 'engineer'], result: ['case', 'production', 'client'],
  client: ['result', 'case'], example: ['result', 'case'], stack: ['react', 'node', 'express', 'next', 'django'],
  kit: ['rulebook', 'workflow', 'gate', 'hook'], rule: ['rulebook', 'claude'], test: ['tests', 'testing', 'register'],
  timezone: ['hours', 'india'], time: ['hours', 'days', 'weeks'], hipaa: ['baa', 'health'], nda: ['contract', 'msa'],
};
const CORE = new Set(['/', '/ai-native-engineering', '/ai-engineering-governance', '/business-process-automation', '/fractional-ai-officer',
  '/forward-deployed-engineer', '/security', '/results', '/about', '/contact']);

function stem(w) {
  if (w.length > 6 && w.endsWith('ing')) return w.slice(0, -3);
  if (w.length > 5 && w.endsWith('ies')) return w.slice(0, -3) + 'y';
  if (w.length > 4 && w.endsWith('ed')) return w.slice(0, -2);
  if (w.length > 3 && w.endsWith('s') && !w.endsWith('ss')) return w.slice(0, -1);
  return w;
}
function tokens(s) {
  return String(s || '').toLowerCase().replace(/[^a-z0-9$]+/g, ' ').split(' ').filter((w) => w && !STOP.has(w)).map(stem);
}

let IDX = null;
function build() {
  const docs = INDEX.chunks.map((c) => {
    const tf = new Map();
    const toks = tokens(`${c.h} ${c.h} ${c.t} ${c.x}`);
    toks.forEach((t) => tf.set(t, (tf.get(t) || 0) + 1));
    return { c, tf, len: toks.length };
  });
  const df = new Map();
  docs.forEach((d) => d.tf.forEach((_, t) => df.set(t, (df.get(t) || 0) + 1)));
  IDX = { docs, df, N: docs.length, avg: docs.reduce((a, d) => a + d.len, 0) / docs.length };
  return IDX;
}

function isCore(base) { return CORE.has(base) || base.startsWith('/who-we-help/'); }

function search(question, opts = {}) {
  const I = IDX || build();
  const q = new Map();
  const add = (s, w) => tokens(s).forEach((t) => {
    q.set(t, Math.max(q.get(t) || 0, w));
    (SYN[t] || []).forEach((x) => { const st = stem(x); q.set(st, Math.max(q.get(st) || 0, w * 0.5)); });
  });
  add(question, 1);
  if (opts.previous) add(opts.previous, 0.4);
  const k1 = 1.2, b = 0.75, scored = [];
  for (const d of I.docs) {
    let s = 0;
    q.forEach((w, t) => {
      const f = d.tf.get(t); if (!f) return;
      const n = I.df.get(t), idf = Math.log(1 + (I.N - n + 0.5) / (n + 0.5));
      s += w * idf * (f * (k1 + 1)) / (f + k1 * (1 - b + b * d.len / I.avg));
    });
    if (!s) continue;
    const base = d.c.u.split('#')[0];
    if (opts.page && base === opts.page) s *= 1.25;
    if (isCore(base)) s *= 1.3; else if (/^\/(insights|learn|compare)\//.test(base)) s *= 0.85;
    scored.push([s, d.c]);
  }
  scored.sort((x, y) => y[0] - x[0]);
  const out = [], per = {};
  for (const [s, c] of scored) {
    const base = c.u.split('#')[0];
    if ((per[base] || 0) >= 2) continue;
    per[base] = (per[base] || 0) + 1;
    out.push(Object.assign({ score: Math.round(s * 100) / 100 }, c));
    if (out.length >= (opts.k || 5)) break;
  }
  return out;
}

// Every internal path Ari may link to: the indexed pages plus the entry points that are not indexed.
const PATHS = new Set(INDEX.chunks.map((c) => c.u.split('#')[0]).concat(['/lp/governance-index', '/lp/ai-maturity-index', '/assessment', '/privacy', '/terms', '/contact']));
const TITLES = Object.assign({}, INDEX.names || {});
INDEX.chunks.forEach((c) => { const base = c.u.split('#')[0]; if (!TITLES[base]) TITLES[base] = c.t; });

module.exports = { search, tokens, PATHS, TITLES };
