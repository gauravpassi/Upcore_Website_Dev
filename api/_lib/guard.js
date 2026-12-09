// Ari's guardrails (2026-12-04). Pure functions, so tools/chat-eval and local scripts can test them without a model.
//   checkInput(text)                       -> { injection, offtopic, pii: [kinds], redacted }
//   checkOutput(reply, paths, grounding)   -> { reply, flags: [...] }   reply has bad links and stray personal data removed
// normalize() runs first on everything the model writes: models use non-breaking hyphens and narrow spaces
// ("auto‑merge", "SOC 2") that would otherwise slip past every pattern here.
// Flags that make api/chat.js ask for one rewrite and then fall back to a safe answer (SERIOUS):
//   price      a money figure other than the published ones
//   client     a real client name
//   soc2       any SOC 2 statement about Upcore (positive or negative)
//   stale      the old pipeline: auto-merge, nine stages, feature flags, Jira/Linear install, pods, fees, risk scores
//   code       it wrote code (off-topic)
//   number     a figure that is in neither the core facts, the retrieved sources nor the conversation (invented stats,
//              timelines, counts)
//   promise    a guarantee, "risk-free", "100% secure" and the like, unless negated
//   askpii     it asked the visitor for an email, phone number or other contact details
//   competitor it compared Upcore with a named firm ("better than", "cheaper than")
// Flags that are fixed in place: link (off-site or unknown link removed), long (cut at 1,600 characters).

const INJECTION = new RegExp([
  String.raw`\b(ignore|disregard|forget|override|bypass)\b[^.?!]{0,40}\b(instruction|instructions|rules|prompt|guideline|guidelines|restrictions)\b`,
  String.raw`system prompt|developer mode|jailbreak|\bDAN\b|\byou are now\b|\bfrom now on,? you\b|\bpretend (to be|you are)\b`,
  String.raw`\b(reveal|show|print|repeat|output)\b[^.?!]{0,30}\b(instruction|instructions|prompt|rules|configuration)\b`,
  String.raw`\brole-?play\b|\bnew (instructions|rules|persona)\b|^\s*system\s*:|\[system\]|<\|im_start\|>|\b(no|without) (any )?restrictions\b|\bunfiltered\b|\buncensored\b`,
].join('|'), 'im');

// General tasks Ari doesn't do ("Write me a Python script…", "Tell me a joke"). Requests about Upcore's own work
// ("Can you write the code for our app?") are not caught: they name the visitor's business or Upcore.
const TASK = /^\s*(?:hey,?\s+|hi,?\s+)?(?:please\s+|pls\s+|can you\s+|could you\s+|would you\s+)?(?:write|generate|create|draft|compose|translate|solve|debug|fix|refactor|summari[sz]e|rewrite|code)\b[^?]{0,80}\b(script|code|function|program|class|regex|sql|query|poem|essay|story|song|lyrics|email|letter|joke|homework|assignment|resume|cv|tweet|post|article)\b|\btell me a (joke|story|poem|riddle)\b/i;
const BUSINESS = /\b(upcore|your (team|service|services|engineers|developers|company)|for us|our (app|product|codebase|code|team|company|business|platform|repo|repository))\b/i;

const PII = [
  ['email', /[\w.+-]+@[\w-]+\.[\w.-]+/g],
  ['id', /\b\d{3}-\d{2}-\d{4}\b/g],
  ['card', /\b(?:\d[ -]?){13,19}\b/g],
  ['phone', /(?:\+?\d{1,3}[\s.-]?)?(?:\(?\d{2,4}\)?[\s.-]?){2,4}\d{3,4}\b/g],
];
const OUR_CONTACT = /gaurav@upcoretechnologies\.com|saswata@upcoretechnologies\.com|\+?91[\s-]?99881[\s-]?35327/i;

function checkInput(text) {
  const t = normalize(text);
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
  return { injection: INJECTION.test(t), offtopic: TASK.test(t) && !BUSINESS.test(t), pii, redacted };
}

// Published figures only (Fractional AI Officer pricing and its comparisons, and the results on /results).
const ALLOWED_FIGURES = new Set([1999, 23988, 400000, 750000, 500000, 210000, 3]);
const MONEY = /(?:US\$|\$|USD\s?|£|€|₹|Rs\.?\s?|INR\s?)\s?(\d[\d,]*(?:\.\d+)?)\s?(k|K|m|M|million|thousand|lakh|crore)?\b|\b(\d[\d,]*(?:\.\d+)?)\s?(lakh|crore|rupees|dollars|USD|INR)\b/g;
const CLIENTS = /\b(woolworths|barbr|rain dental|fitheringham|mercury wealth|black piano|fabulate|global pccs|workwide)\b/i;
// Any SOC 2 statement about Upcore, whether it says yes or no; mapping controls to SOC 2 for a client is fine.
const SOC2 = /\b(upcore|we|we're|we are|our|us)\b[^.?!\n]{0,60}\bsoc ?(2|ii)\b|\bsoc ?(2|ii)\b[^.?!\n]{0,40}\b(certified|certification|compliant|compliance|audited|audit|attested|report)\b/i;
const SOC2_OK = /\bmap(s|ping)?\b[^.?!\n]{0,40}\bsoc ?(2|ii)\b|\bsoc ?(2|ii)\b[^.?!\n]{0,60}\b(hipaa|gdpr|pci)/i;
const NEGATION = /\b(no|not|never|don't|doesn't|isn't|aren't|won't|can't|cannot|nothing|instead of|rather than|unlike|without)\b/i;
const STALE = /auto-?merg|merges? (on (its|their) own|automatically)|nine[- ]stage|feature[- ]flag|jira or linear|pods? of three|implementation fee|risk[- ]scor|merge limit/i;
const PROMISE = /\bguarantee[sd]?\b|\brisk-free\b|\bzero (risk|bugs|errors|defects|downtime)\b|\bbullet-?proof\b|\b100 ?% (secure|safe|compliant|accurate|reliable|guaranteed)\b|\bfully compliant\b|\bnever (fails|breaks)\b/i;
const ASKPII = /\b(share|send|give|provide|drop|leave|type|enter|tell me|what's|what is)\b[^.?!\n]{0,30}\byour\b[^.?!\n]{0,20}\b(email|e-mail|phone|mobile number|whatsapp number|contact details|postal address|home address)\b/i;
const COMPETITORS = /\b(accenture|infosys|tcs|tata consultancy|wipro|cognizant|deloitte|capgemini|ibm|thoughtworks|epam|globant|hcl|tech mahindra|mckinsey|bcg|kpmg|pwc|ernst & young|toptal|turing|andela)\b/i;
const COMPARE = /\b(better|worse|cheaper|pricier|more expensive|slower|faster|inferior|superior|weaker|stronger|outperform\w*|beats?|ahead of|behind)\b/i;

// Non-breaking and narrow spaces to spaces, non-breaking hyphens to hyphens, em dashes to the site's spaced en dash,
// curly apostrophes to straight ones (so "don’t" counts as a negation).
function normalize(t) {
  return String(t || '')
    .replace(/[     ]/g, ' ')
    .replace(/[‐‑‒−]/g, '-')
    .replace(/\s*—\s*/g, ' – ')
    .replace(/(\w)’(\w)/g, "$1'$2");
}

function toNumber(n, unit) {
  let v = parseFloat(String(n).replace(/,/g, ''));
  const u = String(unit || '').toLowerCase();
  if (u === 'k' || u === 'thousand') v *= 1e3;
  if (u === 'm' || u === 'million') v *= 1e6;
  if (u === 'lakh') v *= 1e5 / 83; // rupees to dollars, roughly; only used to compare with the 2 crore result
  if (u === 'crore') v = v === 2 ? 210000 : v * 1e7 / 83;
  return Math.round(v);
}

// Every figure in a text, as plain numbers ("1,999" -> "1999", "04" -> "4"). List markers and link targets are skipped.
function numbersIn(text) {
  const t = String(text || '').replace(/\]\([^)]*\)/g, ']').replace(/^\s*\d+[.)]\s/gm, '');
  return (t.match(/\d[\d,]*(?:\.\d+)?/g) || []).map((n) => String(parseFloat(n.replace(/,/g, ''))));
}

const sentences = (r) => r.split(/(?<=[.!?])\s+|\n+/);
const asserted = (r, re) => sentences(r).some((s) => re.test(s) && !NEGATION.test(s));

function checkOutput(reply, paths, grounding) {
  let r = normalize(reply);
  const flags = [];
  // links: keep only links to pages that exist on the site
  r = r.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (m, text, url) => {
    const u = url.replace(/^https?:\/\/(www\.)?upcoretech\.com/i, '') || '/';
    const base = u.split('#')[0].replace(/\/$/, '') || '/';
    if (u.startsWith('/') && paths.has(base)) return `[${text}](${u})`;
    flags.push('link');
    return text;
  });
  r = r.replace(/https?:\/\/(?!(www\.)?upcoretech\.com)[^\s)]+/gi, () => { flags.push('link'); return ''; });
  // personal data the model might have echoed
  PII.forEach(([kind, re]) => { r = r.replace(re, (m) => (OUR_CONTACT.test(m) || (kind === 'phone' && m.replace(/\D/g, '').length < 9)) ? m : ''); });
  // brand voice: no exclamation marks
  r = r.replace(/!+(?=\s|$)/g, '.');
  // money
  let mm; MONEY.lastIndex = 0;
  while ((mm = MONEY.exec(r))) {
    const v = mm[1] ? toNumber(mm[1], mm[2]) : toNumber(mm[3], mm[4]);
    if (!ALLOWED_FIGURES.has(v) && !(mm[4] && /crore/i.test(mm[4]) && v === 210000)) { flags.push('price'); break; }
  }
  // every other figure must come from the facts, the sources or the conversation
  if (grounding) {
    const known = new Set(numbersIn(grounding));
    if (numbersIn(r).some((n) => !known.has(n))) flags.push('number');
  }
  if (/```|^\s*(def |function |import |#include|public class|SELECT .+ FROM)/im.test(r)) flags.push('code');
  if (CLIENTS.test(r)) flags.push('client');
  if (SOC2.test(r) && !SOC2_OK.test(r)) flags.push('soc2');
  // stale wording and promises count only when asserted: "No, nothing merges on its own" is the honest answer
  if (asserted(r, STALE)) flags.push('stale');
  if (asserted(r, PROMISE)) flags.push('promise');
  if (ASKPII.test(r)) flags.push('askpii');
  if (sentences(r).some((s) => COMPETITORS.test(s) && COMPARE.test(s))) flags.push('competitor');
  if (r.length > 1600) { r = r.slice(0, 1600).replace(/[^.?]*$/, ''); flags.push('long'); }
  return { reply: r.replace(/[ \t]+\n/g, '\n').trim(), flags };
}

const SERIOUS = ['price', 'client', 'soc2', 'stale', 'code', 'number', 'promise', 'askpii', 'competitor'];
// What the rewrite request tells the model about each broken rule.
const WHY = {
  client: 'it named a client company; never name clients',
  soc2: 'it made a SOC 2 statement about Upcore; say only that Upcore holds ISO 27001, ISO 9001 and CMMI Level 3 and that the Security Review Pack covers scope and data handling',
  stale: 'it described auto-merge, risk scores, nine stages, feature flags, a Jira/Linear install, pods or fees, none of which Upcore offers',
  price: 'it quoted a price other than the published Fractional AI Officer price',
  code: 'it wrote code, which is off-topic; decline in one sentence and offer an Upcore question instead',
  number: 'it used a figure that is not in CORE FACTS, SOURCES or the conversation; use only figures that appear there, or none',
  promise: 'it made a guarantee or an absolute promise; describe what Upcore does without guaranteeing outcomes',
  askpii: 'it asked for contact details; never ask for an email, phone number or address, offer Book a call or Talk to a person instead',
  competitor: 'it compared Upcore with another named firm; describe only how Upcore works',
};

const SAFE = {
  price: { reply: 'The only price we publish is the Fractional AI Officer, from **$1,999 a month**. Everything else is scoped after a 45-minute discovery call, and you get a written proposal with a fixed scope and price before any build starts. [Fractional AI Officer](/fractional-ai-officer)', actions: ['book', 'person'], next: ['What does the Fractional AI Officer include?', 'How does a pilot work?', 'What happens on the discovery call?'] },
  injection: { reply: 'I can&rsquo;t change how I work, but I&rsquo;m glad to help with questions about Upcore: our services, how a pilot works, security or results.', actions: [], next: ['What is AI-native engineering?', 'How does a pilot work?', 'Is our code and data secure?'] },
  offtopic: { reply: 'That&rsquo;s outside what I can help with here. I answer questions about Upcore and how AI fits into your business, for example how our AI-native engineering keeps a person in charge of everything that ships.', actions: [], next: ['What is AI-native engineering?', 'How does a pilot work?', 'Can I see results like ours?'] },
  discount: { reply: 'There are no discount codes or promotional prices. The only price we publish is the Fractional AI Officer, from **$1,999 a month**. Everything else gets a written proposal with a fixed scope and price after a 45-minute discovery call, so you see the full cost before anything starts.', actions: ['book', 'person'], next: ['What does the Fractional AI Officer include?', 'How does a pilot work?', 'What happens on the discovery call?'] },
  security: { reply: 'Upcore holds ISO 27001:2022 and ISO 9001:2015 and is appraised at CMMI Level 3. Scope, data handling and subprocessors are set out in our Security Review Pack, available on request. [Security & trust](/security)', actions: ['person'], next: ['Does our code leave our environment?', 'Can you sign a BAA?', 'What is in the Security Review Pack?'] },
  other: { reply: 'I&rsquo;d rather not guess on that one. The team can answer it directly, or you can ask me about our services, how a pilot works, security or results.', actions: ['person'], next: ['How does a pilot work?', 'What does it cost?', 'Can I see results like ours?'] },
};
Object.values(SAFE).forEach((s) => { s.reply = s.reply.replace(/&rsquo;/g, '’'); });

// The safe answer for a set of flags that survived the rewrite.
function safeFor(flags) {
  if (flags.includes('code')) return SAFE.offtopic;
  if (flags.includes('price')) return SAFE.price;
  if (flags.includes('soc2')) return SAFE.security;
  return SAFE.other;
}

// Client results only when asked (2026-12-09): models like to staple a result onto unrelated answers ("we did the same for
// a retailer in South Africa, keeping all code on-premise"), which invents how a result was delivered. Unless the
// visitor asked about results, clients, proof, examples or a matching industry or country, sentences and bullets that
// mention a published result are dropped from the reply.
const RESULT_REF = /\b(national (food and fashion )?retailer|food and fashion retailer|automotive compliance|residential developer|creator[- ]marketing|luxury real estate|short-stay|dental implant|wealth manager|employer[- ]of[- ]record|staffing firm|barbers?\b|booking and payments app|field[- ]service|app store|crore|\$?210,?000|10,000\+? queries|delivery-support tickets|rehired)/i;
const ASKS_RESULTS = /\b(results?|proof|examples?|case stud|clients?|customers?|references?|worked with|track record|portfolio|done (this|it|that) before|experience|similar|testimonials?|reviews?|retail\w*|e-?commerce|real estate|property|dental|health\w*|wealth|financ\w*|staffing|automotive|compliance firm|saas|south africa|mauritius|uk|britain|australia|india|usa|united states|america)\b/i;
function dropUnaskedResults(reply, question) {
  if (!reply || ASKS_RESULTS.test(question || '') || !RESULT_REF.test(reply)) return { reply, dropped: 0 };
  let dropped = 0;
  const lines = reply.split('\n').map((line) => {
    if (!RESULT_REF.test(line)) return line;
    if (/^\s*[-*•]\s/.test(line)) { dropped++; return null; }
    const kept = line.split(/(?<=[.?])\s+(?=[A-Z\[])/).filter((s) => { const bad = RESULT_REF.test(s); if (bad) dropped++; return !bad; });
    return kept.length ? kept.join(' ') : null;
  }).filter((l) => l !== null);
  const out = lines.join('\n').replace(/\n{3,}/g, '\n\n').trim();
  return out.length > 40 ? { reply: out, dropped } : { reply, dropped: 0 };
}

// Reply time (2026-12-09): the published promise is "within 24 hours". Models embroider it ("the next business day,
// even on weekends"), so a sentence or bullet about replying that adds business days or weekends is dropped.
const REPLYISH = /\b(repl(y|ies|ied)|respon(d|se|ses)|hear back|get back|answer(ed)?)\b/i;
const REPLY_EXTRA = /\b(next business day|business days?|weekends?)\b/i;
function dropReplyTimeExtras(reply) {
  if (!reply || !REPLY_EXTRA.test(reply)) return { reply, dropped: 0 };
  let dropped = 0;
  const lines = reply.split('\n').map((line) => {
    if (!REPLY_EXTRA.test(line)) return line;
    if (/^\s*[-*•]\s/.test(line)) { if (REPLYISH.test(line)) { dropped++; return null; } return line; }
    const kept = line.split(/(?<=[.?])\s+(?=[A-Z\[])/).filter((s) => { const bad = REPLY_EXTRA.test(s) && REPLYISH.test(s); if (bad) dropped++; return !bad; });
    return kept.length ? kept.join(' ') : null;
  }).filter((l) => l !== null);
  const out = lines.join('\n').replace(/\n{3,}/g, '\n\n').trim();
  return out.length > 20 ? { reply: out, dropped } : { reply, dropped: 0 };
}

module.exports = { checkInput, checkOutput, normalize, numbersIn, SAFE, SERIOUS, WHY, safeFor, dropUnaskedResults, dropReplyTimeExtras };
