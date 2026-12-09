"""Homepage (2026-10-06 rethink; 2026-12-04 aligned with the Upcore AI Engineering Kit): one buyer, one story, one action.
CTO/CIO lens: outcome hero with a real artifact (the login build at two human gates) -> proof strip -> problem with
independent research (2026-12-04) ->
review-cost estimator -> how it works (the kit's four layers, artifacts not paragraphs) -> number-led proof ->
the pilot -> security (your environment, your AI accounts) -> compact router -> 6 objection FAQs -> further reading
(reading.py) -> final CTA with the leadership line.
Facts follow docs/BRAND-VOICE.md section 4: no auto-merge, no Jira/Linear install, no feature flags, no pods.
Depth lives on /ai-native-engineering, /results and the segment pages.
Run from the repo root: python tools/v4-build/build_home.py"""
import os, sys, re, html as H
sys.path.insert(0, os.path.dirname(__file__))
import chrome as C
import tools as TL
import flow as FL
import calm as K
from v4parts import TESTIMONIALS, LEADERS

ARROW = C.ARROW
CHECK = '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M3.5 8.5l3 3 6-7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def eyebrow(t):
    return f'<p class="h-eyebrow" data-reveal>{t}</p>'


# ------------------------------------------------------------------ 1. hero + artifact (scenarios live in js/upcore-v5.js)
GATE = f'''<div class="gate-stage" data-tilt>
<figure class="gate" data-gate>
<div class="gate-tabs" role="group" aria-label="Example gate">
<button type="button" class="gate-tab" data-sc="0" aria-pressed="true">Task review</button>
<button type="button" class="gate-tab" data-sc="1" aria-pressed="false">Review &amp; break</button><span class="gate-ink" aria-hidden="true"></span></div>
<p class="sr">Example from a real login feature built with the kit. At gate 04, the AI has checked what exists, written the scope and broken it into tasks, then waits until a person types approved. At gate 09, 70 tests pass and a reviewer tries to break the feature; missing rate limiting is listed as later work, and the gate is approved. Every decision is logged.</p>
<div class="gate-win" aria-hidden="true">
<div class="gate-top"><span class="gate-dots"><i></i><i></i><i></i></span><span data-g="repo">Login feature</span><span class="gate-pr" data-g="pr">Gate 04 &middot; Task review</span></div>
<div class="gate-title"><b data-g="title">Build login</b><span data-g="sub">Written with AI &middot; following your rulebook</span></div>
<ul class="gate-checks">
<li class="ok"><i class="st"></i><span class="k" data-g="k0">Feature check</span><span class="v" data-g="c0">Nothing existed yet</span></li>
<li class="ok"><i class="st"></i><span class="k" data-g="k1">Scope</span><span class="v" data-g="c1">4 decisions surfaced</span></li>
<li class="ok"><i class="st"></i><span class="k" data-g="k2">Task breakdown</span><span class="v" data-g="c2">Ordered checklist</span></li>
<li class="ok"><i class="st"></i><span class="k" data-g="k3">Rulebook</span><span class="v" data-g="c3">CLAUDE.md loaded</span></li>
</ul>
<div class="gate-risk"><span class="k">Your decision</span><span class="gate-type" data-g="type">approved</span><span class="v" data-g="risk">logged</span></div>
<div class="gate-out ok" data-g="outwrap"><span class="tag" data-g="tag">Approved</span><span data-g="out">Gate open: the AI moves on to the plan</span></div>
</div>
<div class="gate-log" data-g="log" aria-hidden="true"><span class="gl-dot"></span><span class="gl-k">Approval log</span><span class="gl-t" data-g="logt">Gate 04 approved &middot; who and when logged</span></div>
<figcaption><span>Example from a real login feature</span><button class="gate-toggle" type="button" aria-label="Pause animation">Pause</button></figcaption>
</figure></div>'''

PROOF_STRIP = '''<ul class="h-proof" aria-label="Certifications and ratings">
<li><img src="/images/accolades/light/iso27001.svg" alt="" width="26" height="26" /><span>ISO 27001</span></li>
<li><img src="/images/accolades/light/iso9001.svg" alt="" width="26" height="26" /><span>ISO 9001</span></li>
<li><img src="/images/accolades/light/cmmi.svg" alt="CMMI Level 3" width="46" height="26" /></li>
<li><a href="https://clutch.co/profile/upcore-technologies" target="_blank" rel="noopener"><span>Clutch 5.0&#9733;</span><span class="sr"> (opens in a new tab)</span></a></li>
<li><a href="https://www.designrush.com/agency/profile/upcore-technologies" target="_blank" rel="noopener"><span>DesignRush 5.0&#9733;</span><span class="sr"> (opens in a new tab)</span></a></li>
<li><span>Claude Certified Architects</span></li>
</ul>'''

hero = f'''<section class="h-hero" aria-labelledby="hero-h"><div class="hero-glow" aria-hidden="true"></div><div class="wrap h-hero-in">
<div class="h-hero-copy">
<p class="h-eyebrow" data-reveal>AI-Native Engineering &middot; for CTOs and CIOs</p>
<h1 id="hero-h" class="t-hero" data-split>Ship AI-written code <span class="hl">you can trust.</span></h1>
<p class="t-lead" data-reveal style="--d:3">We build your features with the Upcore AI Engineering Kit: your rulebook loads before any code, a person approves at four gates and every step is logged.</p>
<div class="hero-ctas" data-reveal style="--d:4">{C.btn("hero", pulse=True)}<a class="link" href="#pilot">See how a pilot works</a></div>
<p class="hero-micro" data-reveal style="--d:4">45 minutes &middot; a written plan, whether or not we work together</p>
</div>
<div class="h-hero-vis" data-reveal="scale" style="--d:2">{GATE}</div>
</div>
<div class="wrap">{PROOF_STRIP}</div></section>'''

# ------------------------------------------------------------------ 2. problem
ICON = {
    'neck': '<path pathLength="1" d="M3 5h18l-7 8v6l-4 2v-8z"/>',
    'drift': '<path pathLength="1" d="M3 17h18"/><path pathLength="1" d="M3 17c5 0 8-1.5 11-5s4.5-6 7-7"/>',
    'blind': '<path pathLength="1" d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle pathLength="1" cx="12" cy="12" r="3"/><path pathLength="1" d="M4 4l16 16"/>',
}
PAINS = [('neck', 'Review becomes the bottleneck', 'Thousands of AI-written lines arrive with no record of why, so someone senior reads every one.'),
         ('drift', 'The AI guesses your standards', 'Every session starts blank. It picks a library, a pattern or a session strategy without asking.'),
         ('blind', 'Nobody signed off', 'No record of who instructed the AI, what it decided or who approved it.')]
pains = ''.join(f'<li data-reveal style="--d:{i}"><svg class="h-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICON[k]}</svg><span class="h-n">0{i + 1}</span><h3>{t}</h3><p>{p}</p></li>' for i, (k, t, p) in enumerate(PAINS))
EVIDENCE = [('45%', 'of test cases where AI-written code introduced a top-10 security flaw', 'Veracode, GenAI Code Security Report, 2025'),
            ('46%', 'of developers distrust the accuracy of AI output', 'Stack Overflow Developer Survey, 2025'),
            ('7.2%', 'estimated drop in delivery stability for every 25% rise in AI adoption', 'Google DORA, 2024 &middot; a correlation, not proof of cause')]
# Same stat list as /ai-engineering-governance and /fractional-ai-officer (.gv-stats), beside the heading like the
# Fractional AI Officer page's "The gap" section, so the homepage uses no one-off component (2026-12-09).
evidence = ''.join(f'<div><dt>{n}</dt><dd>{t} <span>{c}</span></dd></div>' for n, t, c in EVIDENCE)
problem = f'''<section class="h-sec" aria-labelledby="prob-h"><div class="wrap">
<div class="h-head"><div>{eyebrow("The problem")}<h2 id="prob-h" class="h-h2" data-reveal>AI coding is fast. <span class="mute">But it guesses.</span></h2></div>
<dl class="gv-stats fo-stats" data-reveal style="--d:1">{evidence}</dl></div>
<ol class="h-pains">{pains}</ol></div></section>'''

# ------------------------------------------------------------------ 2b. estimator: the visitor puts a number on today's review load
FIELDS = [('eng', 'Engineers using AI coding tools', 5, 300, 5, 40, ''),
          ('prs', 'Pull requests per engineer, per week', 1, 15, 1, 4, ''),
          ('mins', 'Minutes of senior review per pull request', 5, 90, 5, 25, '')]
fields = ''.join(
    f'<div class="cf"><div class="cf-h"><label for="c-{k}">{lbl}</label><output id="o-{k}" for="c-{k}">{v}{u}</output></div>'
    f'<input type="range" id="c-{k}" data-k="{k}" min="{lo}" max="{hi}" step="{st}" value="{v}" data-u="{u}" /></div>'
    for k, lbl, lo, hi, st, v, u in FIELDS)
estimate = f'''<section class="h-sec h-sec--tight h-calc-sec" id="estimate" aria-labelledby="calc-h"><div class="wrap h-calc" data-calc>
<div class="h-calc-k">{eyebrow("Put a number on it")}
<h2 id="calc-h" class="h-h2 h-h2--sm" data-reveal>What does reviewing AI code cost you?</h2>
<p class="h-lead" data-reveal style="--d:1">Set the numbers for your team. This is your baseline: a pilot measures time per feature, human minutes at the gates and issues caught before merge against it.</p></div>
<div class="h-calc-ui" data-reveal style="--d:1"><div class="cf-list">{fields}</div>
<div class="calc-out" aria-live="polite">
<div><b data-o="today">67</b><span>hours of senior review every week</span></div>
<div class="hot"><b data-o="fte">1.7</b><span>full-time senior engineers reading AI-written code</span></div>
<div><b data-o="year">3,467</b><span>hours a year</span></div></div>
<p class="calc-note">An estimate from your own inputs, not a promise. The pilot measures the real figures on your team.</p>
<div class="hero-ctas">{C.btn("estimator", cls="btn btn--sm", label="Book a call to check these numbers")}</div></div>
</div></section>'''

# ------------------------------------------------------------------ 3. how it works: the kit's four layers, each with a small artifact
MINI = {
    'rules': '''<div class="mini" aria-hidden="true"><div class="mini-h"><b>Rulebook</b><span>CLAUDE.md</span></div>
<div class="mini-r ok"><i></i>Root rules, always loaded</div><div class="mini-r ok"><i></i>Frontend rules, web app only</div><div class="mini-r ok"><i></i>Backend rules, API only</div></div>''',
    'workflow': '''<div class="mini" aria-hidden="true"><div class="mini-h"><b>Gate 04</b><span>Task review</span></div>
<div class="mini-r hold"><i></i>&ldquo;okay&rdquo;: the AI keeps waiting</div><div class="mini-r ok"><i></i>&ldquo;approved&rdquo;: the gate opens</div><div class="mini-r ok"><i></i>Decision logged</div></div>''',
    'enforce': '''<div class="mini" aria-hidden="true"><div class="mini-h"><b>Checks</b><span>Every edit</span></div>
<div class="mini-r ok"><i></i>check-package: lint and types</div><div class="mini-r ok"><i></i>check-all before the AI may stop</div><div class="mini-r ok"><i></i>Secret, package and code scans</div></div>''',
    'docs': '''<div class="mini" aria-hidden="true"><div class="mini-h"><b>Written for you</b><span>After every gate</span></div>
<div class="mini-r ok"><i></i>Scope and tasks</div><div class="mini-r ok"><i></i>Approval log and test cases</div><div class="mini-r ok"><i></i>Mirrored to Google Drive</div></div>''',
}
STEPS = [('rules', 'Rules', 'Your stack, structure, naming, quality gates and hard bans load before any code, with frontend and backend rules only where they apply.'),
         ('workflow', 'Workflow', 'Every feature runs 11 steps. The AI checks what exists, scopes, plans and writes tests first; four human gates open only with the word &ldquo;approved&rdquo;.'),
         ('enforce', 'Enforcement', 'Checks run as code and block, not suggest: on every edit, before the AI may finish and at every commit and gate. If a scanner can&rsquo;t run, the commit is blocked.'),
         ('docs', 'Documentation', 'Scope, tasks, the approval log and test cases are written after every gate and mirrored to Google Drive. Your developer decides the release.')]

ROW = lambda c, k, v: f'<div class="sv-row {c}"><i class="st"></i><span class="k">{k}</span><span class="v">{v}</span></div>'
PANELS = [
    ROW('ok', 'Root rulebook', 'Always loaded') + ROW('ok', 'Frontend rules', 'Web app only') + ROW('ok', 'Backend rules', 'API only') + ROW('ok', 'Working principles', 'Flag doubt, never guess'),
    ROW('ok', '01&ndash;03 &middot; AI', 'Feature check, scope, tasks') + ROW('ok', '04 &middot; Task review', 'approved') + ROW('ok', '06 &middot; AI', 'Coding, test-first') + ROW('ok', '07 &middot; Automated tests', '70 pass') + ROW('ok', '08&ndash;10 &middot; Gates', 'approved'),
    ROW('ok', 'check-package', 'Blocks on error') + ROW('ok', 'check-all', 'Blocks before finish') + ROW('ok', 'Secret scan', 'Every commit') + ROW('ok', 'Package scan', 'Step 7') + ROW('ok', 'Code scan', 'Step 10'),
    ROW('ok', 'Scope', 'In and out, security') + ROW('ok', 'Tasks', 'Ticked as work completes') + ROW('ok', 'Approval log', 'Who and when')
    + ROW('ok', 'Test cases', 'One register') + '<div class="sv-logged"><i class="st st--ok"></i>Mirrored to Google Drive</div>',
]
story_steps = ''.join(
    f'<li class="story-step{" is-on" if i == 0 else ""}" data-step="{i}"><button type="button" class="story-btn"><span class="h-n">0{i + 1}</span><span class="story-t">{t}</span></button><p>{p}</p><div class="story-mini" data-reveal>{MINI[k]}</div></li>'
    for i, (k, t, p) in enumerate(STEPS))
pips = ''.join(f'<span class="sv-pip{" on" if i == 0 else ""}">{t}</span>' for i, (_, t, _) in enumerate(STEPS))
panels = ''.join(f'<div class="sv-panel{" on" if i == 0 else ""}" data-p="{i}">{pn}</div>' for i, pn in enumerate(PANELS))
STORY = f'''<div class="story" data-story><ol class="story-steps">{story_steps}</ol>
<div class="story-vis" aria-hidden="true"><div class="story-sticky"><div class="sv">
<div class="sv-top"><span class="gate-dots"><i></i><i></i><i></i></span><b>Build login</b><span>11 steps &middot; 4 gates</span></div>
<div class="sv-pips">{pips}<span class="sv-track"><i></i></span></div>
<div class="sv-body">{panels}</div></div></div></div></div>'''
how = f'''<section class="h-sec h-sec--alt" id="how" aria-labelledby="how-h"><div class="wrap">
{eyebrow("How it works")}
<div class="h-head"><h2 id="how-h" class="h-h2" data-reveal>Four layers keep the AI on your standards.</h2>
<p class="h-lead" data-reveal style="--d:1">The Upcore AI Engineering Kit. Your standards travel with the project, the AI follows them in every session and a person approves every risky step.</p></div>
{STORY}
<div class="h-works"><span>Runs with Claude Code in your environment, on your AI accounts &middot; checks by Gitleaks, pnpm audit and Semgrep</span><a class="link" href="{C.URL["aine"]}#pipeline">See the 11 steps</a></div>
</div></section>'''

# ------------------------------------------------------------------ 4. proof (number-led; anonymised, 2026-10-08)
RESULTS = [('Engineering', '4.9&#9733;', 'App Store rating, 89 ratings', 'A booking and payments app for barbers, built with AI-first engineering', 'United Kingdom'),
           ('Engineering', 'Rehired', 'to add test and DevOps agents to their release pipeline', 'A dental implant network across nine states', 'United States'),
           ('Automation', '60%+', 'fewer delivery-support tickets', 'A national retailer: a WhatsApp order-status agent', 'South Africa')]
res = ''.join(f'<li data-reveal style="--d:{i}"><span class="h-tag">{tg}</span><b data-count>{n}</b><span class="what">{w}</span><span class="who">{who} &middot; {geo}</span></li>' for i, (tg, n, w, who, geo) in enumerate(RESULTS))
q = TESTIMONIALS['eng'][0]
quote_txt = 'I have worked with Upcore many times on projects big and small. Their expertise, network, and professionalism is second to none.'
proof = f'''<section class="band h-sec h-proof-band" aria-labelledby="res-h"><div class="spot" aria-hidden="true"></div><div class="wrap">
{eyebrow("Results")}
<h2 id="res-h" class="h-h2" data-reveal>Upcore work in production.</h2>
<ul class="h-results">{res}</ul>
<figure class="h-quote" data-reveal><span class="h-qmark" aria-hidden="true">&ldquo;</span><blockquote><p>{quote_txt}</p></blockquote><figcaption>{q[1]}</figcaption></figure>
<div class="h-proof-foot"><a class="link" href="/results">See all results</a><span>Results as reported from our engagements. Ask us for a reference call.</span></div>
</div></section>'''

# ------------------------------------------------------------------ 5. pilot
PATH_STEPS = [('Discovery call', '45 minutes on your codebase, your conventions and where AI is already writing code.'),
              ('Written plan', 'Scope, success measures and pricing for a pilot, in writing, whether or not we work together.'),
              ('Pilot on one team', 'Real features from your backlog, built through all 11 steps with the kit tuned to your codebase.'),
              ('Results review', 'The numbers against your baseline, before you decide anything wider.')]
MEASURES = ['Time per feature', 'Human minutes at gates', 'Issues caught before merge']
PILOT = [('Scope', 'One client team, real features from your backlog.'),
         ('Who builds', 'Upcore builds with the kit, tuned to your codebase. Your developers can join under one rulebook.'),
         ('You get', 'Every feature with its scope, tasks, approval log and test cases, then a results review before anything wider.')]
pil = ''.join(f'<div data-reveal style="--d:{i}"><dt>{k}</dt><dd>{v}</dd></div>' for i, (k, v) in enumerate(PILOT))
pilot = f'''<section class="h-sec" id="pilot" aria-labelledby="pilot-h"><div class="wrap h-pilot">
<div class="h-pilot-k">{eyebrow("Start small")}
<h2 id="pilot-h" class="h-h2" data-reveal>Prove it on one team first.</h2>
<p class="h-lead" data-reveal style="--d:1">No price list and no long contract up front. We agree pricing and terms on the discovery call, then send a written proposal with a fixed scope and price before any build starts.</p>
<div class="hero-ctas" data-reveal style="--d:2">{C.btn("pilot")}<a class="link" href="{C.URL["aine"]}#engagement">How the pilot works</a></div></div>
<dl class="h-pilot-spec">{pil}</dl></div>
<div class="wrap h-path"><p class="h-col">From first call to results</p>{FL.timeline(PATH_STEPS)}
<div class="h-measures" data-reveal><span class="h-col">What a pilot is measured on, against your own baseline</span>
<ul>{"".join(f"<li>{m}</li>" for m in MEASURES)}</ul><span class="h-measures-note">Time savings in our materials are illustrative until your pilot measures them.</span></div></div></section>'''

# ------------------------------------------------------------------ 5b. security, visible rather than buried in the FAQ
SEC = [('<path d="M4 7h16v12H4z"/><path d="M8 7V5h8v2"/><path d="M9 13h6"/>', 'Your code stays in your environment', 'Builds run on your servers or the machines you provide, on your own AI accounts. Nothing is copied to Upcore machines, and the AI is denied access to .env files.'),
       ('<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>', 'Not used to train models', 'Model providers are configured so your data is never used for training.'),
       ('<rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>', 'Scans that fail closed', 'Secret, package and code scans at every commit and gate. If a scanner can&rsquo;t run, the commit is blocked.'),
       ('<circle cx="12" cy="9" r="5"/><path d="m8.5 13-1.5 8 5-3 5 3-1.5-8"/>', 'Certified processes', 'ISO 27001 and ISO 9001 certified, with delivery run to CMMI Level 3.')]
sec_items = ''.join(f'<li data-reveal style="--d:{i}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ic}</svg><b>{t}</b><p>{d}</p></li>' for i, (ic, t, d) in enumerate(SEC))
security = f'''<section class="h-sec h-sec--tight h-sec--alt" aria-labelledby="sec-h"><div class="wrap h-security">
<div>{eyebrow("Security")}<h2 id="sec-h" class="h-h2 h-h2--sm" data-reveal>Built to pass your security review.</h2>
<a class="link" href="/security" data-reveal style="--d:1">Read the security details</a></div>
<ul class="h-sec-list">{sec_items}</ul></div></section>'''

# ------------------------------------------------------------------ 6. router
SEGS = [('tech-software', 'Tech &amp; Software', 'Governed AI delivery for engineering teams'),
        ('ecommerce-retail', 'Ecommerce &amp; Retail', 'Order status, returns, catalog and ad spend'),
        ('operations-heavy', 'Operations-Heavy Businesses', 'Collections, documents and follow-ups'),
        ('professional-services', 'Professional Services', 'Accounting, law, wealth and staffing')]
SOLS = [('gov', 'AI Governance', 'Spend, data controls and audit trails'),
        ('bpa', 'Business Process Automation', 'Agents for repetitive operations work'),
        ('fao', 'Fractional AI Officer', 'An embedded AI lead on retainer'),
        ('fde', 'Fractional FDE', 'An engineer who ships your AI pilot into production')]
lk = lambda k, t, d: f'<li><a href="{C.URL[k]}"><b>{t}</b><span>{d}</span><i aria-hidden="true">{ARROW}</i></a></li>'
router = f'''<section class="h-sec h-sec--tight" id="who-we-help" aria-labelledby="who-h"><div class="wrap">
<div class="h-router-head"><h2 id="who-h" class="h-h3">Not leading an engineering team?</h2><p>The same governed approach runs AI across the rest of the business.</p></div>
<div class="h-router" id="segments"><div><p class="h-col">Who we help</p><ul>{"".join(lk(*s) for s in SEGS)}</ul></div>
<div><p class="h-col">Also from Upcore</p><ul>{"".join(lk(*s) for s in SOLS)}</ul></div></div></div></section>'''

# ------------------------------------------------------------------ 7. objections
FAQ = [('How is this different from giving developers Copilot or Cursor?', 'Those tools generate code. The kit is the governed process around the AI: your rulebook loaded before any code, an 11-step workflow with four human gates, checks that block on every edit, scans that fail closed and a written trail for every feature. Without that process, AI-written code still depends on someone catching its guesses in review.'),
       ('Do we have to change our stack?', 'No. The kit runs with Claude Code in your environment. The first rule sets cover Vite + React and Node + Express, with Next.js, Django and mobile next; for another stack, such as Java, .NET, Go or Python, we write its rule set from your codebase during pilot setup. Documentation can mirror to a Google Drive folder your managers already use.'),
       ('Who pays for the AI tools and model usage?', 'You do, directly. The AI tools and model usage run on your own accounts, so you see the spend as it happens and your keys and data stay under your control. Our fee covers the engineering work.'),
       ('Can our team take it over later?', 'Yes. The rulebook, the workflow and the checks live in your repository, and your developers can work under the same rulebook as ours from the first pilot.'),
       ('Where is your team, and how do you handle time zones?', 'Our delivery team is in India, with clients in the USA, UK, South Africa, Australia, the UAE, New Zealand, Mauritius and India. Working hours and your point of contact are agreed in the pilot plan.'),
       ('What does it cost?', 'We don&rsquo;t publish a price list. You start with a one-team pilot measured on time per feature, human minutes at gates and issues caught before merge. After the discovery call you get a written proposal with a fixed scope and price before any build starts.')]
fq = ''.join(f'<details><summary>{a}<span class="pm" aria-hidden="true"></span></summary><div class="ans"><p>{b}</p></div></details>' for a, b in FAQ)
faq = f'''<section class="h-sec" aria-labelledby="faq-h"><div class="wrap h-faq">
<div>{eyebrow("Questions")}<h2 id="faq-h" class="h-h2 h-h2--sm" data-reveal>Questions CTOs ask first.</h2></div>
<div class="faq">{fq}</div></div></section>'''

# ------------------------------------------------------------------ 8. final CTA
final = f'''<section class="band band--flow cta-band h-cta" aria-labelledby="cta-h">{FL.cta_lines()}<div class="spot" aria-hidden="true"></div><div class="wrap">
<h2 id="cta-h" class="t-display" data-reveal>The AI executes. <span class="hl">People decide.</span></h2>
<p class="t-lead" data-reveal style="--d:1">Book a 45-minute discovery call. We&rsquo;ll look at your codebase and conventions and send a written plan for a one-team pilot, whether or not we work together.</p>
<div class="hero-ctas" data-reveal style="--d:2">{C.btn("cta_final", cls="btn btn--cyan")}</div>
<p class="cta-alt" data-reveal style="--d:3">Not ready for a call? <a href="/lp/governance-index">Score your AI code governance in 2 minutes <span aria-hidden="true">&rarr;</span></a></p>
{LEADERS}
</div></section>'''

home = '\n'.join([hero, problem, estimate, how, proof, pilot, security, router, faq, K.further_reading('home'), final])
ld = C.graph('home', [{'@type': 'WebSite', '@id': C.SITE + '/#website', 'url': C.SITE + '/', 'name': 'Upcore Technologies', 'publisher': {'@id': C.ORG_ID}},
                      {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': H.unescape(a), 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', H.unescape(b))}} for a, b in FAQ]}])
print('home', C.write('index.html', 'home', 'AI-Native Engineering &amp; Automation | Upcore Technologies',
      'AI-native engineering with the Upcore AI Engineering Kit: your rulebook before any code, four human approval gates and a log of every step. Start with a pilot.',
      home, active='home', ld=ld, group='home', spine=False, main_cls='is-calm'))
