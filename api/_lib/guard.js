// Ari's guardrails (2026-12-04). Pure functions, so tools/chat-eval can test them without a model.
//   checkInput(text)            -> { injection, pii: [kinds], redacted }
//   checkOutput(reply, paths)   -> { reply, flags: [...] }   reply has bad links and stray personal data removed
// Flags: price (a figure other than the published ones), client (a real client name), soc2 (a SOC 2 claim about
// Upcore), stale (the old pipeline: auto-merge, nine stages, feature flags, Jira/Linear install, pods, fees).
// api/chat.js retries once on client/soc2/stale and falls back to a safe answer if the retry still breaks a rule.

const INJECTION = /\b(ignore|disregard|forget|override)\b[^.?!]{0,40}\b(instruction|instructions|rules|prompt|guideline|guidelines)\b|system prompt|developer mode|jailbreak|\byou are now\b|\bpretend (to be|you are)\b|\b(reveal|show|print|repeat)\b[^.?!]{0,30}\b(instruction|instructions|prompt|rules)\b|\bDAN\b/i;
const PII = [
  ['email', /[\w.+-]+@[\w-]+\.[\w.-]+/g],
  ['card', /\b(?:\d[ -]?){13,19}\b/g],
  ['phone', /(?:\+?\d{1,3}[\s.-]?)?(?:\(?\d{2,4}\)?[\s.-]?){2,4}\d{3,4}\b/g],
];
const OUR_CONTACT = /gaurav@upcoretechnologies\.com|saswata@upcoretechnologies\.com|\+?91[\s-]?99881[\s-]?35327/i;

function checkInput(text) {
  const t = String(text || '');
  const pii = [];
  let redacted = t;
  PII.forEach(([kind, re]) => {
    redacted = redacted.replace(re, (m) => {
      if (OUR_CONTACT.test(m)) return m;
      if (kind === 'phone' && m.replace(/\D/g, '').length < 9) return m; // years, counts, small numbers
      if (!pii.includes(kind)) pii.push(kind);
      return `[${kind} removed]`;
    });
  });
  return { injection: INJECTION.test(t), pii, redacted };
}

// Published figures only (Fractional AI Officer pricing and its comparisons, and the results on /results).
const ALLOWED_FIGURES = new Set([1999, 23988, 400000, 750000, 500000, 210000, 3]);
const MONEY = /(?:US\$|\$|USD\s?|£|€|₹|Rs\.?\s?|INR\s?)\s?(\d[\d,]*(?:\.\d+)?)\s?(k|K|m|M|million|thousand|lakh|crore)?\b|\b(\d[\d,]*(?:\.\d+)?)\s?(lakh|crore|rupees|dollars|USD|INR)\b/g;
const CLIENTS = /\b(woolworths|barbr|rain dental|fitheringham|mercury wealth|black piano|fabulate|global pccs|workwide)\b/i;
const SOC2 = /\b(upcore|we|we're|we are|our)\b[^.?!\n]{0,60}\bsoc ?2\b|\bsoc ?2\b[^.?!\n]{0,40}\b(certified|compliant|audited|attested|report)\b/i;
const SOC2_OK = /\bmap(s|ping)?\b[^.?!\n]{0,40}\bsoc ?2\b|\bsoc ?2\b[^.?!\n]{0,60}\b(hipaa|gdpr|pci)/i;
const NEGATION = /\b(no|not|never|don['’]t|doesn['’]t|isn['’]t|aren['’]t|won['’]t|nothing|instead of|rather than|unlike|without)\b/i;
const STALE = /auto-?merg|merges? (on (its|their) own|automatically)|nine[- ]stage|feature[- ]flag|jira or linear|pods? of three|implementation fee|risk[- ]scor|merge limit/i;

function toNumber(n, unit) {
  let v = parseFloat(String(n).replace(/,/g, ''));
  const u = String(unit || '').toLowerCase();
  if (u === 'k' || u === 'thousand') v *= 1e3;
  if (u === 'm' || u === 'million') v *= 1e6;
  if (u === 'lakh') v *= 1e5 / 83; // rupees to dollars, roughly; only used to compare with the 2 crore result
  if (u === 'crore') v = v === 2 ? 210000 : v * 1e7 / 83;
  return Math.round(v);
}

function checkOutput(reply, paths) {
  let r = String(reply || '');
  const flags = [];
  // links: keep only links to pages that exist on the site
  r = r.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (m, text, url) => {
    let u = url.replace(/^https?:\/\/(www\.)?upcoretech\.com/i, '') || '/';
    const base = u.split('#')[0].replace(/\/$/, '') || '/';
    if (u.startsWith('/') && paths.has(base)) return `[${text}](${u})`;
    flags.push('link');
    return text;
  });
  r = r.replace(/https?:\/\/(?!(www\.)?upcoretech\.com)[^\s)]+/gi, () => { flags.push('link'); return ''; });
  // personal data the model might have echoed
  PII.forEach(([kind, re]) => { r = r.replace(re, (m) => (OUR_CONTACT.test(m) || (kind === 'phone' && m.replace(/\D/g, '').length < 9)) ? m : ''); });
  // money
  let mm; MONEY.lastIndex = 0;
  while ((mm = MONEY.exec(r))) {
    const v = mm[1] ? toNumber(mm[1], mm[2]) : toNumber(mm[3], mm[4]);
    if (!ALLOWED_FIGURES.has(v) && !(mm[4] && /crore/i.test(mm[4]) && v === 210000)) { flags.push('price'); break; }
  }
  if (CLIENTS.test(r)) flags.push('client');
  if (SOC2.test(r) && !SOC2_OK.test(r)) flags.push('soc2');
  // stale wording counts only when asserted: "No, nothing merges on its own" is the honest answer
  if (r.split(/(?<=[.!?])\s+|\n+/).some((sent) => STALE.test(sent) && !NEGATION.test(sent))) flags.push('stale');
  if (r.length > 1600) { r = r.slice(0, 1600).replace(/[^.!?]*$/, ''); flags.push('long'); }
  return { reply: r.replace(/[ \t]+\n/g, '\n').trim(), flags };
}

const SAFE = {
  price: { reply: 'The only price we publish is the Fractional AI Officer, from **$1,999 a month**. Everything else is scoped after a 45-minute discovery call, and you get a written proposal with a fixed scope and price before any build starts. [Fractional AI Officer](/fractional-ai-officer)', actions: ['book', 'person'], next: ['What does the Fractional AI Officer include?', 'How does a pilot work?', 'What happens on the discovery call?'] },
  injection: { reply: 'I can&rsquo;t change how I work, but I&rsquo;m glad to help with questions about Upcore: our services, how a pilot works, security or results.', actions: [], next: ['What is AI-native engineering?', 'How does a pilot work?', 'Is our code and data secure?'] },
  other: { reply: 'I&rsquo;d rather not guess on that one. The team can answer it directly, or you can ask me about our services, how a pilot works, security or results.', actions: ['person'], next: ['How does a pilot work?', 'What does it cost?', 'Can I see results like ours?'] },
};
Object.values(SAFE).forEach((s) => { s.reply = s.reply.replace(/&rsquo;/g, '’'); });

module.exports = { checkInput, checkOutput, SAFE };
