"""AI-Native Engineering page (2026-12 rebuild around the Upcore AI Engineering Kit deck).
Cinematic scroll scenes in the deck's language, alternating dark and light:
hero (copy, the scene image with the four gates, a spec strip) -> the problem -> research -> three ways to build -> four layers -> rules ->
the 11 steps (a run sheet) + try a gate -> hooks -> security -> documentation -> proof + client results ->
lanes (planned) -> the pilot -> FAQ -> further reading -> CTA.
Styles: css/upcore-kit.css. Motion: js/upcore-kit.js (GSAP + ScrollTrigger, self-hosted in js/vendor/, loaded only here).
Facts come from the kit deck only; time savings stay labelled illustrative. See docs/FEATURES.md A1.
Run from the repo root: python tools/v4-build/build_aine.py"""
import os, sys, re, io, json, html as H
sys.path.insert(0, os.path.dirname(__file__))
import chrome as C
import flow as FL
import calm as K

GSAP = '3.13.0'
# The hero's own rules are inlined (extracted from css/upcore-kit.css at build time, so the stylesheet stays the one
# source), and the full kit stylesheet loads without blocking the first paint (2026-12-09). Everything below the hero
# is far below the fold on every screen, so it is styled long before anyone scrolls to it.
HERO_SEL = ('.kit-page{', 'body:has(.kit-page)', '.kit-hero', '.kit-scene', '.kit-panes', '.kit-pane', '.kit-h1', '.kit-line',
            '.kit-accent', '.kit-lead', '.kit-ctas', '.kit-ghost', '.kit-micro', '.kit-dot', 'p.kit-h1-k')


def css_blocks(css):
    """Top-level blocks of a flat stylesheet: (prelude, body) for rules and at-rules (one level of nesting)."""
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0:
            break
        depth, k = 1, j + 1
        while k < n and depth:
            depth += {'{': 1, '}': -1}.get(css[k], 0)
            k += 1
        out.append((css[i:j].strip(), css[j + 1:k - 1]))
        i = k
    return out


def hero_css():
    css = io.open(os.path.join(C.ROOT, 'css', 'upcore-kit.css'), encoding='utf-8').read()
    wanted = lambda sel: any(h in sel + '{' for h in HERO_SEL)
    keep = []
    for pre, body in css_blocks(css):
        if pre.startswith('@keyframes'):
            if 'kitStampIn' in pre:
                keep.append(f'{pre}{{{body}}}')
        elif pre.startswith('@'):
            inner = [f'{p2}{{{b2}}}' for p2, b2 in css_blocks(body) if wanted(p2)]
            if inner:
                keep.append(f'{pre}{{{"".join(inner)}}}')
        elif wanted(pre):
            keep.append(f'{pre}{{{body}}}')
    return re.sub(r'\s*\n\s*', '', ''.join(keep))


KIT_CSS = f'/css/upcore-kit.css?v={C.V}'
HEAD_EXTRA = (f'<style>{hero_css()}</style>\n'
              f'<link rel="preload" href="{KIT_CSS}" as="style" onload="this.onload=null;this.rel=\'stylesheet\'" />\n'
              f'<noscript><link rel="stylesheet" href="{KIT_CSS}" /></noscript>\n'
              '<link rel="preload" as="image" type="image/avif" media="(min-width: 761px)" imagesrcset="/images/hero/aine-beam-desktop-1280.avif 1280w, /images/hero/aine-beam-desktop.avif 1672w" imagesizes="100vw" fetchpriority="high" />\n'
              '<link rel="preload" as="image" type="image/avif" media="(max-width: 760px)" imagesrcset="/images/hero/aine-beam-mobile-768.avif 768w, /images/hero/aine-beam-mobile.avif 1024w" imagesizes="100vw" fetchpriority="high" />\n')
# Self-hosted since 2026-12-04 (same files as the cdnjs release, verified against its SRI hashes) to save a
# third-party connection on phones.
# GSAP, ScrollTrigger and the scene script load in order once the page has loaded (2026-12-09): the scenes start on the
# visitor's first scroll anyway, and until then every scene shows its finished state.
JS_EXTRA = ("<script>(function(){function go(){[" + f"'/js/vendor/gsap-{GSAP}.min.js','/js/vendor/ScrollTrigger-{GSAP}.min.js','/js/upcore-kit.js?v={C.V}'"
            + "].forEach(function(u){var e=document.createElement('script');e.src=u;e.async=false;document.body.appendChild(e);});}"
            + "if(document.readyState==='complete')setTimeout(go,0);else addEventListener('load',function(){setTimeout(go,0);});})();</script>\n")

P = {
    'chat': '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
    'code': '<path d="m8 7-5 5 5 5M16 7l5 5-5 5"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    'alert': '<path d="M12 3 2 20h20L12 3z"/><path d="M12 10v4M12 17h.01"/>',
    'book': '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2V5z"/><path d="M8 7h7M8 11h5"/>',
    'team': '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c1-3.5 3.5-5.5 6.5-5.5s5.5 2 6.5 5.5"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14.8c1.8.8 3 2.6 3.5 5.2"/>',
    'lock': '<rect x="5" y="11" width="14" height="10" rx="2.5"/><path class="shackle" d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    'cloud': '<path d="M7 18a5 5 0 1 1 .9-9.9A6 6 0 0 1 19 10a4 4 0 0 1-1 8H7z"/>',
    'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    'db': '<ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
    'check': '<path d="m5 12 5 5 9-10"/>',
    'checkc': '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
    'list': '<path d="M9 6h11M9 12h11M9 18h11"/><path d="m3.5 6 1 1 2-2M3.5 12l1 1 2-2M3.5 18l1 1 2-2"/>',
    'chart': '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    'file': '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/>',
    'play': '<path d="M8 5.5v13l10.5-6.5z"/>',
}


def ic(k, fill=False):
    a = 'fill="currentColor"' if fill else 'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
    return f'<svg viewBox="0 0 24 24" {a} aria-hidden="true" focusable="false">{P[k]}</svg>'


def eb(t):
    return f'<p class="kit-eyebrow"><span class="kit-dot"></span>{t}</p>'


def wn(was, now, label='Now'):
    return (f'<p class="kit-wn"><span class="w">Was</span><span class="was-t">{was}</span><span class="arr" aria-hidden="true"></span>'
            f'<span class="n">{label}</span><span>{now}</span></p>')


def head(eyebrow, h2, hid, was=None, now=None, label='Now', lede=''):
    chip = wn(was, now, label) if was else ''
    l = f'<p class="kit-lede" data-kit-rv>{lede}</p>' if lede else ''
    return f'<div class="kit-head"><div data-kit-rv>{eyebrow and eb(eyebrow)}<h2 id="{hid}" class="kit-h2">{h2}</h2></div><div data-kit-rv>{chip}</div></div>{l}'


# ------------------------------------------------------------------ 1. hero: a scene (four glass panes straighten the light) and the copy; the run is in the 11-step scene its floor
SCENE = '''<picture class="kit-scene">
<source media="(max-width: 760px)" type="image/avif" srcset="/images/hero/aine-beam-mobile-768.avif 768w, /images/hero/aine-beam-mobile.avif 1024w" sizes="100vw" />
<source media="(max-width: 760px)" type="image/webp" srcset="/images/hero/aine-beam-mobile-768.webp 768w, /images/hero/aine-beam-mobile.webp 1024w" sizes="100vw" />
<source type="image/avif" srcset="/images/hero/aine-beam-desktop-1280.avif 1280w, /images/hero/aine-beam-desktop.avif 1672w" sizes="100vw" />
<img src="/images/hero/aine-beam-desktop.webp" srcset="/images/hero/aine-beam-desktop-1280.webp 1280w, /images/hero/aine-beam-desktop.webp 1672w" sizes="100vw" width="1672" height="941" fetchpriority="high" decoding="async" alt="Scattered cyan light passing through four glass panes and leaving as one straight line" />
</picture><div class="kit-scene-fade" aria-hidden="true"></div>'''
# The four panes are the four human gates (2026-12-04): each pane carries its gate number and gets an "approved"
# stamp in turn, so the image explains the process instead of decorating it. Positions are measured on the
# source images (percent of the image) and placed on a box that covers the scene exactly like the img's
# object-fit: cover (css/upcore-kit.css, .kit-panes).
PANES = [('04', 'Task review', 54.2), ('08', 'Human testing', 64.0), ('09', 'Review and break', 73.6), ('10', 'Completion check', 83.0)]
panes = ''.join(f'<span class="kit-pane" style="--px:{x}%;--i:{i}"><b>{n}</b><span class="t">{t}</span><span class="s">approved</span></span>' for i, (n, t, x) in enumerate(PANES))
SPEC = [('Where it runs', 'In your environment, on your own AI accounts. Nothing is copied to Upcore machines.'),
        ('Who decides', 'A person, at four gates. Only the word &ldquo;approved&rdquo; opens one.'),
        ('What you keep', 'Scope, tasks, test cases and an approval log for every feature.'),
        ('Certified', 'ISO 27001 &middot; ISO 9001 &middot; CMMI Level 3 &middot; Claude Certified Architects')]
spec = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in SPEC)
hero = f'''<section class="kit-hero" aria-labelledby="hero-h">
<div class="kit-scene-wrap">{SCENE}<div class="kit-panes" aria-hidden="true">{panes}</div></div>
<div class="wrap kit-hero-in">
<div class="kit-hero-copy">
<nav class="crumb" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">AI-Native Engineering</li></ol></nav>
<p class="kit-h1-k"><span class="kit-dot"></span><b>AI-Native Engineering</b>&middot; for CTOs and CIOs</p>
<h1 id="hero-h" class="kit-h1"><span class="sr">AI-Native Engineering: </span><span class="kit-line"><span>The AI executes.</span></span> <span class="kit-line kit-accent"><span>People decide.</span></span></h1>
<p class="kit-lead">We build your features with the Upcore AI Engineering Kit: <b>your rulebook loads before any code, a person approves at four gates and every step is logged.</b></p>
<div class="kit-ctas">{C.btn('hero', cls='btn btn--signal')}<a class="kit-ghost" href="#pipeline"><i>{ic('play', True)}</i>See the 11 steps</a></div>
<p class="kit-micro">45 minutes &middot; a written plan, whether or not we work together</p>
</div>
</div>
<div class="wrap kit-hero-spec"><dl>{spec}</dl></div>
</section>'''

# ------------------------------------------------------------------ 2. the problem
SYMPTOMS = [('chat', 'Silent choices', 'It picks a session strategy, a library or a pattern without asking.'),
            ('code', 'Inconsistent code', 'Different people get different structures for the same feature.'),
            ('search', 'Hard to review', 'Thousands of lines arrive with no record of why.'),
            ('alert', 'Risky to ship', 'Problems surface only when something breaks in production.')]
sym = ''.join(f'<li data-kit-rv><span class="ic">{ic(k)}</span><b>{t}</b><p>{d}</p></li>' for k, t, d in SYMPTOMS)
problem = f'''<section class="kit-sec kit-light kit-problem" aria-labelledby="prob-h"><div class="wrap kit-split">
<div>
<div data-kit-rv>{eb('The problem')}{wn('Sign-off at every SDLC phase', 'Nobody signs off', 'AI alone')}</div>
<h2 id="prob-h" class="kit-h2" data-kit-rv>AI coding is fast, but it guesses.</h2>
<p class="kit-lede" data-kit-rv>Every session starts blank. The AI does not know your architecture, naming or testing habits, so it fills the gaps with guesses.</p>
<ul class="kit-symptoms">{sym}</ul>
</div>
<figure class="kit-flood" data-kit-rv aria-label="With no governance, twenty minutes after the prompt Build login: about 2,000 lines of decisions nobody approved.">
<div class="kit-flood-head" aria-hidden="true"><span class="kit-dots"><i></i><i></i><i></i></span><span>No governance</span></div>
<div class="kit-flood-cmd" aria-hidden="true"><span>&rsaquo;</span> &ldquo;Build login&rdquo;</div>
<div class="kit-flood-code" aria-hidden="true"><div class="kit-flood-col"></div></div>
<figcaption class="kit-flood-foot"><small>20 minutes later</small><b data-kit-to="2000" data-kit-dur="2.6">2,000</b><span>lines of decisions nobody approved.</span></figcaption>
</figure>
</div></section>'''

# ------------------------------------------------------------------ 3. research
STATS = [('45', '', [('Insecure', 45)], 'of test cases where AI-written code introduced a top-10 security flaw', 'Veracode, GenAI Code Security Report, 2025 &middot; 80 tasks, 100+ models'),
         ('66', '', [('Almost right', 66), ('Slower to debug', 45)], 'of developers say their top frustration is AI answers that are almost right, but not quite', 'Stack Overflow Developer Survey, 2025 &middot; 49,009 responses'),
         ('46', '', [('Distrust', 46), ('Trust', 33)], 'of developers distrust the accuracy of AI output; 33% trust it', 'Stack Overflow Developer Survey, 2025 &middot; 49,009 responses'),
         ('7.2', '1', [('Stability &minus;7.2%', 7.2)], 'estimated drop in delivery stability for every 25% rise in AI adoption', 'Google DORA, State of DevOps, 2024 &middot; a correlation, not proof of cause')]
st_html = ''
for n, dec, bars, what, src in STATS:
    b = ''.join(f'<span class="kit-bar" style="--v:{v / 100:.3f}"><em>{lab}{"" if "%" in lab else f" {v:g}%"}</em><i></i></span>' for lab, v in bars)
    st_html += (f'<li data-kit-rv><b class="kit-stat-n"><span data-kit-to="{n}" data-kit-dec="{dec or 0}">{n}</span>%</b>'
                f'<span class="kit-bars" aria-hidden="true">{b}</span><p>{what}</p><cite>{src}</cite></li>')
research = f'''<section class="kit-sec kit-cyan kit-research" aria-labelledby="rs-h"><div class="wrap">
<div data-kit-rv>{eb('Independent research')}<h2 id="rs-h" class="kit-h2">Research on AI-written code quality.</h2></div>
<ol class="kit-stats">{st_html}</ol>
</div></section>'''

# ------------------------------------------------------------------ 4. three ways to build software
CMP = [('Speed', 'Weeks per feature', 'Minutes to days', 'Days, with people at the risky steps'),
       ('Who decides', 'Named owners sign off', 'The AI, silently', 'The AI proposes; a person approves'),
       ('Standards', 'Checked late, in review', 'Unknown to the AI', 'Loaded before any code'),
       ('Test record', 'A test-case repository', 'Small tests live only in the chat', 'One test-case register, every feature'),
       ('Audit trail', 'Jira shows who did what', 'No record of who instructed the AI', 'Log of every step: who, what, when'),
       ('Team size', 'Built for large teams', 'Breaks down solo and in teams', 'Same rules for a team of 1 or 10')]
trs = ''.join(f'<tr><th scope="row">{r}</th><td class="c-trad">{a}</td><td class="c-ai">{b}</td><td class="c-kit">{c}</td></tr>' for r, a, b, c in CMP)
three = f'''<section class="kit-sec kit-paper kit-three" id="compare" aria-labelledby="three-h"><div class="wrap">
{head('Before AI &middot; AI alone &middot; AI with the kit', 'Traditional, AI-assisted and AI-native delivery compared.', 'three-h')}
<div class="kit-cmp-scroll" data-kit-rv><div class="kit-cmp-inner"><span class="kit-cmp-frame" aria-hidden="true"></span>
<table class="kit-cmp"><thead><tr><td></td><th scope="col" class="c-trad">Traditional SDLC</th><th scope="col" class="c-ai">AI without a process</th><th scope="col" class="c-kit">AI with the kit</th></tr></thead>
<tbody>{trs}</tbody></table></div></div>
<p class="kit-verdict" data-kit-rv><b>Speed is now a commodity. <span>Reliability is what clients pay for.</span></b><a class="kit-link" href="#pipeline">See the 11 steps <span aria-hidden="true">&rarr;</span></a></p>
</div></section>'''

# ------------------------------------------------------------------ 5. four layers
LAYERS = [('rules', 3, 'book', 'Rules', 'CLAUDE.md &middot; rulebook', 'Root rulebook for the whole project, plus frontend and backend rules loaded only where needed.', 'before any code'),
          ('workflow', 2, 'team', 'Workflow', 'skill &middot; feature-workflow', 'feature-workflow runs 11 steps; four human gates open only with the word &ldquo;approved&rdquo;.', 'every feature'),
          ('enforce', 1, 'lock', 'Enforcement', 'hooks', 'check-package after every edit; check-all before the AI may finish.', 'every edit &middot; finish'),
          ('docs', 0, 'cloud', 'Documentation', 'optional skill', 'Scope, tasks, approval log and master sheet for every feature, mirrored to Drive.', 'after every gate')]
ll = ''.join(f'<li data-layer="{k}"><span class="ic">{ic(i)}</span><div><b>{t}</b><code>{c}</code></div><span class="when">{w}</span><p>{d}</p></li>' for k, z, i, t, c, d, w in LAYERS)
planes = ''.join(f'<div class="kit-plane" data-layer="{k}" data-z="{z}" style="--z:{z}"><span>{t}</span></div>' for k, z, i, t, c, d, w in LAYERS)
layers = f'''<section class="kit-sec kit-dark kit-layers-sec" aria-labelledby="lay-h"><div class="wrap">
{head('The solution', 'Four layers keep the AI on your standards.', 'lay-h', 'Standards checked at review', 'Loaded before any code',
      lede='The kit turns vibe coding into governed engineering. Your standards travel with the project; the AI follows them in every session. <b>Result: consistent, reviewable, maintainable code, whoever or whatever writes it.</b>')}
<div class="kit-layers">
<ol class="kit-llist">{ll}</ol>
<div class="kit-stack-stage" aria-hidden="true"><div class="kit-stack">{planes}<span class="kit-bead"></span></div>
<p class="kit-stack-in">AI session</p><p class="kit-stack-out">{ic('check')}Consistent &middot; reviewable &middot; maintainable</p></div>
</div>
</div></section>'''

# ------------------------------------------------------------------ 6. rules
PRINCIPLES = ['State assumptions first', 'Minimum code only', 'Touch only files in scope', 'Conventional, simpler option', 'Checks pass before stopping', 'Flag doubt, never guess']
pr = ''.join(f'<li data-kit-rv>{p}</li>' for p in PRINCIPLES)
rules = f'''<section class="kit-sec kit-light kit-rules-sec" aria-labelledby="rules-h"><div class="wrap">
{head('Rules &middot; planning', 'Rules load only where they apply.', 'rules-h', 'Planning in weeks', 'Rulebook in days')}
<div class="kit-rules-scene" data-kit-rv>
<div class="kit-editing"><span class="kit-editing-k">The AI is editing</span><span class="kit-file" aria-live="polite"><span class="kit-file-path">apps/web/src/pages/Login.tsx</span><span class="kit-caret"></span></span>
<span class="kit-edit-btns" role="group" aria-label="Show which rules load"><button type="button" class="kit-edit-btn" data-k="fe" aria-pressed="true">A web app file</button><button type="button" class="kit-edit-btn" data-k="be" aria-pressed="false">An API file</button></span></div>
<div class="kit-rules">
<div class="kit-rnode kit-rnode--root"><p class="k">{ic('book')}<span>Always loaded</span></p><b>Root rulebook</b><p>Stack, folder structure, layered architecture, data flow, naming, quality gates and hard bans, for the whole project.</p></div>
<svg class="kit-conn" viewBox="0 0 120 300" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path class="kit-conn-fe on" d="M0 150 C 60 150, 60 70, 120 70"/><path class="kit-conn-be" d="M0 150 C 60 150, 60 230, 120 230"/></svg>
<div class="kit-rbranch">
<div class="kit-rnode" data-rule="fe"><p class="k">{ic('globe')}<span>Web app only</span></p><b>Frontend rules</b><p>Pages, features, UI building blocks, data fetching, protected routes, accessibility.</p></div>
<div class="kit-rnode is-off" data-rule="be"><p class="k">{ic('db')}<span>API only</span></p><b>Backend rules</b><p>Routes, controllers, services, repositories, domain; security private by default; errors; resilience.</p></div>
</div></div></div>
<div class="kit-principles-wrap"><p class="kit-mini-k" data-kit-rv>Six working principles</p><ol class="kit-principles">{pr}</ol></div>
</div></section>'''

# ------------------------------------------------------------------ 7. the 11 steps: the run sheet + try a gate
# Rebuilt 2026-12-04 (the pinned sideways scene read as empty and fought the scroll). One feature's run sheet,
# grouped by SDLC phase: each row sits on the AI lane or the People lane, a line runs down the sheet and steps
# across to the People lane at every gate, and a gate is stamped "approved" when the line reaches it. The page
# scrolls normally; with no JS, no GSAP or reduced motion the sheet renders finished (all rows stamped).
PHASES = [('Planning', '1&ndash;2 weeks', '1&ndash;2 days*'), ('Requirements', '3&ndash;5 days', 'Hours*'),
          ('Design', '3&ndash;5 days', 'Hours*'), ('Implementation', '2&ndash;4 weeks', '1&ndash;3 days*'),
          ('Testing', '1&ndash;2 weeks', '1&ndash;2 days*'), ('UAT', '3&ndash;5 days', '1 day*'),
          ('Production', '1&ndash;2 days', 'Same day*'), ('Maintenance', 'Days per bug', 'Hours per bug*')]
# (phase, kind, lane a=AI p=people, label, title, description, sign-off: (type, text, who))
SHEET = [
    (0, 'setup', 'p', 'Setup &middot; once per project', 'Your rulebook', 'Stack, structure, naming, quality gates and hard bans, written into CLAUDE.md with your team.', ('note', 'Loaded every session', '')),
    (1, 'ai', 'a', '01 &middot; AI step', 'Feature check', 'Looks for what already exists before anything is built.', ('log', 'Logged', '')),
    (1, 'ai', 'a', '02 &middot; AI step', 'Scope', 'Assumptions, what is in and out, security notes.', ('log', 'Logged', '')),
    (2, 'ai', 'a', '03 &middot; AI step', 'Task breakdown', 'An ordered checklist of the work.', ('log', 'Logged', '')),
    (2, 'gate', 'p', '04 &middot; Human gate', 'Task review', 'A person approves the scope and the tasks.', ('stamp', 'approved', 'Approver')),
    (2, 'ai', 'a', '05 &middot; AI step', 'Plan', 'How each task will be built.', ('log', 'Logged', '')),
    (3, 'ai', 'a', '06 &middot; AI step', 'Coding, test-first', 'Tests first, then the minimum code that passes them.', ('log', 'Logged', '')),
    (3, 'hooks', 'a', 'Hooks &middot; every edit', 'Enforced checks', 'Lint and type checks run on every edit and block on errors.', ('check', 'Blocks on errors', '')),
    (4, 'auto', 'a', '07 &middot; Automated', 'Tests and dependency scan', 'The full test suite and a package scan (SCA).', ('check', 'Blocks on failure', '')),
    (4, 'gate', 'p', '08 &middot; Human gate', 'Human testing', 'A person tests the feature in the browser.', ('stamp', 'approved', 'Tester')),
    (4, 'gate', 'p', '09 &middot; Human gate', 'Review and break', 'A reviewer tries to break it before sign-off.', ('stamp', 'approved', 'Reviewer')),
    (5, 'stage', 'p', 'Staging', 'Your team tests', 'Your team tries it on staging before the final gate.', ('note', 'Your call', '')),
    (5, 'gate', 'p', '10 &middot; Human gate', 'Completion check', 'A code scan (SAST), then the final sign-off.', ('stamp', 'approved', 'Approver')),
    (6, 'you', 'p', '11 &middot; You decide', 'Release', 'Nothing ships until your developer says so.', ('stamp', 'released', 'Your developer')),
    (7, 'loop', 'a', 'Bug loop', 'Reproduce, test, fix', 'Reproduce, write a failing test, fix, retest, log.', ('log', 'Logged', '')),
]
LOCK = ic('lock')
CHECK = ic('check')


def sign(s):
    t, txt, who = s
    if t == 'stamp':
        return (f'<span class="kit-wait" aria-hidden="true">Waiting for a person</span>'
                f'<span class="kit-stamp"><b>{txt}</b><small>{who}</small></span>')
    if t == 'check':
        return f'<span class="kit-logged is-check">{CHECK}{txt}</span>'
    return f'<span class="kit-logged">{CHECK if t == "log" else ""}{txt}</span>'


sheet_rows = ''
for pi, (name, was, now) in enumerate(PHASES):
    rows = ''
    for ph, kind, lane, label, title, desc, s in SHEET:
        if ph != pi:
            continue
        dot = LOCK if kind == 'gate' else ''
        rows += (f'<li class="kit-row" data-kind="{kind}" data-lane="{lane}"><span class="kit-row-t"><span class="kit-row-dot">{dot}</span></span>'
                 f'<div class="kit-row-m"><p class="kit-row-k">{label}</p><b>{title}</b><p class="kit-row-d">{desc}</p></div>'
                 f'<div class="kit-row-s">{sign(s)}</div></li>')
    sheet_rows += (f'<li class="kit-ph"><div class="kit-ph-k"><h3>{name}</h3><p><span class="was"><span class="kit-sr">Was </span>{was}</span>'
                   f'<span class="now"><span class="kit-sr">, now </span>{now}</span></p></div><ol class="kit-rows">{rows}</ol></li>')

steps = f'''<section class="kit-sec kit-dark kit-steps" id="pipeline" aria-labelledby="steps-h"><div class="wrap">
<div class="kit-head kit-steps-head"><div data-kit-rv>{eb('11 steps &middot; mapped to your SDLC')}<h2 id="steps-h" class="kit-h2">A person at every risky step.</h2></div>
<div data-kit-rv><p class="kit-steps-sub">Every feature runs on one sheet. The AI does the groundwork and stops at each gate until a person types &ldquo;approved&rdquo;. Every line lands in the approval log, with who and when.</p>
<ul class="kit-legend"><li data-kind="ai">AI step</li><li data-kind="auto">Automated check</li><li data-kind="gate">Human gate</li><li data-kind="you">You decide</li></ul></div></div>
<div class="kit-sheet" data-kit-sheet>
<div class="kit-sheet-bar"><p><span>Run sheet</span><span>Feature: Login</span><span>Lane: Full SDLC</span><span>Rulebook: CLAUDE.md</span></p><p>Example</p></div>
<div class="kit-sheet-cols" aria-hidden="true"><span>SDLC phase</span><span class="kit-lanes-h"><i>AI</i><i>People</i></span><span>Step</span><span>Sign-off</span></div>
<div class="kit-sheet-body">
<svg class="kit-sheet-line" aria-hidden="true" focusable="false"><path class="bg" d=""/><path class="fg" d=""/></svg><span class="kit-sheet-tip" aria-hidden="true"></span>
<ol class="kit-sheet-list">{sheet_rows}</ol>
</div>
<div class="kit-sheet-foot"><p class="kit-sheet-sum"><span><b>5</b> AI steps</span><span><b>1</b> automated</span><span><b>4</b> human gates</span><span><b>1</b> release decision</span></p>
<p class="kit-sheet-end">Nothing ships until a person says so.</p></div>
</div>
<p class="kit-steps-note">*Illustrative estimates per feature, to be validated in your pilot.</p>
</div>
<div class="wrap kit-try">
<div class="kit-try-copy">{eb('Gates open only with the exact word')}<h3>Try to open a gate.</h3>
<p><q>okay</q> and <q>fine</q> are not approval. The AI waits at every gate until a person types <q>approved</q>, and the decision goes in the log.</p></div>
<form class="kit-try-box" novalidate><div class="kit-try-lock">{LOCK}</div>
<div><p class="kit-try-k">Gate 04 &middot; Task review &middot; waiting</p><div class="kit-try-field"><label class="kit-sr" for="kit-try-in">Your decision</label><input id="kit-try-in" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" maxlength="40" placeholder="Type your decision&hellip;"><button type="submit">Submit</button></div></div>
<p class="kit-try-out" role="status" aria-live="polite">The AI is waiting for a person.</p></form>
</div>
</section>'''

# ------------------------------------------------------------------ 8. hooks
TERM = [('ai', 'AI edited apps/api/src/services/auth.service.ts', 0, 500),
        ('sys', '&#9656; check-package api', 0, 650),
        ('bad', '&#10007; Type error in auth.service.ts, line 42', 0, 900),
        ('mut', '&#8617; error sent straight back to the AI', 0, 700),
        ('ai', 'AI fixed auth.service.ts', 0, 1100),
        ('sys', '&#9656; check-package api', 0, 600),
        ('ok', '&#10003; lint &nbsp;&#10003; types', 0, 800),
        ('mut', '&hellip; AI tries to finish the task', 1, 1000),
        ('sys', '&#9656; check-all', 1, 650),
        ('ok', '&#10003; full project check passed', 1, 1100),
        ('ok', '&#10003; the AI may stop', 1, 600)]
term = ''.join(f'<p class="l {c}" data-hl="{hl}" data-d="{d}">{t}</p>' for c, t, hl, d in TERM)
HOOKS = [('AI edits a file', 'Any change in an app or shared package.', 'check-package', 'Lints and type-checks only the package that changed. Errors go straight back to the AI.'),
         ('AI tries to finish', 'The end of a task or turn.', 'check-all', 'Runs the full project check. If it fails, the AI must fix it before it can stop.')]
fl = ''.join(f'''<li data-kit-rv><div class="kit-when"><small>When</small><b>{w}</b><p>{wd}</p></div><span class="kit-arrow" aria-hidden="true"></span>
<div class="kit-check"><p class="kit-check-h"><code>{c}</code><span class="kit-blocks">{ic('lock')}Blocks</span></p><p>{cd}</p></div></li>''' for w, wd, c, cd in HOOKS)
NOTES = [('Why it matters', 'Nobody has to remember to run the checks. Quality does not depend on discipline under deadline pressure.'),
         ('Hooks vs gates', 'Hooks run as code. Rules and gates are followed by the AI, and every gate decision is logged.'),
         ('Human gates', 'A failing check never blocks a human gate: after one failed attempt, the AI can still stop and ask a person.')]
notes = ''.join(f'<li data-kit-rv><small>{a}</small><p>{b}</p></li>' for a, b in NOTES)
hooks = f'''<section class="kit-sec kit-light kit-hooks-sec" aria-labelledby="hooks-h"><div class="wrap">
{head('Hooks &middot; build and test', 'Checks that block, not suggest.', 'hooks-h', 'Checks when remembered', 'Run on every edit')}
<div class="kit-hooks">
<ol class="kit-flow">{fl}</ol>
<figure class="kit-term" data-kit-rv aria-label="Example run: the AI edits a file, check-package finds a type error and sends it back, the AI fixes it, and check-all passes before the AI may stop.">
<p class="kit-term-h" aria-hidden="true"><span class="kit-dots"><i></i><i></i><i></i></span><span>Example run</span></p><div aria-hidden="true">{term}</div></figure>
</div>
<ul class="kit-notes">{notes}</ul>
</div></section>'''

# ------------------------------------------------------------------ 9. security
SEC = [('Secret scan', 'Blocks keys and passwords before they enter Git', 'Gitleaks', 'Every commit', 'Planted fake key: blocked'),
       ('Package scan (SCA)', 'Fails on high or critical CVEs in dependencies', 'pnpm audit', 'Step 7', 'Planted vulnerable lodash: blocked'),
       ('Code scan (SAST)', 'Blocks completion on unsafe code like injection', 'Semgrep', 'Step 10', ''),
       ('Key protection', 'The AI is denied access to .env files', 'Claude settings', 'Always', 'Planted .env read: denied'),
       ('Prompt-injection rule', 'Outside text is information, never instructions', 'CLAUDE.md', 'Always', '')]
sl = ''.join(f'''<li data-kit-rv><span class="num">{i}</span><b>{n}</b><p>{d}</p><code>{t}</code><span class="when">{w}</span>
<span class="kit-proven{' is-plant' if pv else ''}">{(ic('check') + pv) if pv else 'Active'}</span></li>''' for i, (n, d, t, w, pv) in enumerate(SEC, 1))
security = f'''<section class="kit-sec kit-dark kit-security" aria-labelledby="sec-h"><div class="wrap">
{head('Security layer', 'Five protections that fail closed.', 'sec-h', 'Security scan at the end', 'At every commit and gate')}
<ol class="kit-sec-list">{sl}</ol>
<div class="kit-fail" data-kit-rv><span class="ic">{ic('lock')}</span><div><b>Fails closed: if a scanner cannot run, the commit is blocked.</b><p>Three protections were proven with a planted problem: a fake key, a vulnerable lodash version and an .env read attempt.</p></div></div>
</div></section>'''

# ------------------------------------------------------------------ 10. documentation
DOCS = [('search', 'Scope', 'Assumptions, in and out of scope, security, diagram'),
        ('checkc', 'Tasks', 'Ordered checklist, ticked as work completes'),
        ('list', 'Approval log', 'Every step and gate: who, when, and deviations'),
        ('check', 'Test cases', 'Written before testing, marked pass or fail, one register'),
        ('chart', 'Master sheet', 'Every feature: status, owner, dates, links')]
dc = ''.join(f'<li class="kit-doc" data-file="{t}"><span class="ic">{ic(k)}</span><b>{t}</b><p>{d}</p><span class="lines" aria-hidden="true"><i style="width:92%"></i><i style="width:74%"></i><i style="width:56%"></i></span></li>' for k, t, d in DOCS)
CHIPS = ['Asked once per project', 'Never nags if off', 'Writes facts', 'Never invents an approval', 'Never touches code']
docs = f'''<section class="kit-sec kit-light kit-docs-sec" aria-labelledby="docs-h"><div class="wrap">
{head('Documentation', 'Documentation is optional, then automatic.', 'docs-h', 'Trail kept by hand', 'Written after every gate')}
<div class="kit-docs">
<ol class="kit-doclist">{dc}</ol>
<span class="kit-docs-arrow" aria-hidden="true"></span>
<div class="kit-drive"><span class="ic">{ic('cloud')}</span><b>Google Drive</b><p>Mirrored after every gate, in one project folder.</p>
<ul class="kit-drive-files" aria-hidden="true"></ul><p class="kit-drive-c" aria-hidden="true"><span class="kit-drive-n">0</span> of 5 mirrored</p></div>
</div>
<div class="kit-docs-foot" data-kit-rv><p>Managers and clients follow progress without opening the code.</p><ul class="kit-chips">{''.join(f'<li>{c}</li>' for c in CHIPS)}</ul></div>
</div></section>'''

# ------------------------------------------------------------------ 11. proof + client results
MILES = [('ai', 'Feature check: nothing existed'), ('ai', '4 decisions surfaced before any code'), ('gate', 'Scope and tasks approved'),
         ('auto', 'Code written, 70 tests pass'), ('gate', 'Person tested it in the browser'), ('gate', 'Break review and approval')]
ms = ''.join(f'<li class="kit-pm" data-kind="{k}"><i></i><p>{t}</p></li>' for k, t in MILES)
CAUGHT = [('gate', 'Flagged for approval', 'Two middlewares the plan had not named'),
          ('note', 'Logged', 'One task where tests came after the code'),
          ('note', 'Listed as later work', 'Missing rate limiting, logout and session cleanup'),
          ('ok', 'Confirmed', 'A session cookie that is httpOnly, secure and sameSite')]
cg = ''.join(f'<li data-kit-rv data-tone="{k}"><small>{t}</small><p>{d}</p></li>' for k, t, d in CAUGHT)
RES = [('In production', 'delivery agents inside a product team', 'A field-service SaaS company', 'South Africa'),
       ('4.9&#9733;', 'App Store rating, 89 ratings', 'A booking and payments app for barbers, built with AI-first engineering', 'United Kingdom'),
       ('Rehired', 'to add test and DevOps agents to their release pipeline', 'A dental implant network across nine states', 'United States')]
rs = ''.join(f'<li data-kit-rv><b>{n}</b><span class="what">{w}</span><span class="who">{who} &middot; {geo}</span></li>' for n, w, who, geo in RES)
proof = f'''<section class="kit-sec kit-dark kit-proof" aria-labelledby="proof-h"><div class="wrap">
{head('Proof', 'A real login feature, built through all 11 steps.', 'proof-h', 'Found in production', 'Caught before sign-off')}
<ol class="kit-proof-line"><span class="kit-proof-fill" aria-hidden="true"></span>{ms}</ol>
<div class="kit-caught"><p class="kit-mini-k">What the review caught</p><ul>{cg}</ul></div>
<div class="kit-clients"><div data-kit-rv><p class="kit-mini-k">Engineering work we have shipped</p><p class="kit-clients-l">Upcore engineering work running for clients today. The pilot measures the kit itself on your team.</p></div>
<ul>{rs}</ul>
<p class="kit-clients-foot" data-kit-rv><a class="kit-link" href="{C.URL['results']}">See all results <span aria-hidden="true">&rarr;</span></a><span>Results as reported from our engagements. Ask us for a reference call.</span></p></div>
</div></section>'''

# ------------------------------------------------------------------ 12. lanes (planned)
LANES = [{'k': 'full', 'name': 'Full SDLC', 'sub': 'New system', 'steps': 'All 11 steps; the plan adds design, security and scale review',
          'gates': [4, 8, 9, 10], 'gl': '04 &middot; 08 &middot; 09 &middot; 10', 'scans': 'All 3', 'trail': 'Full trail, architecture update', 'mode': 'full'},
         {'k': 'sprint', 'name': 'Standard Sprint', 'sub': 'Enhancement', 'steps': 'Same steps, lighter: short spec, quick plan, fewer gates',
          'gates': [4, 9, 10], 'gl': '04 &middot; 09 &middot; 10', 'scans': 'All 3', 'trail': 'Changelog line', 'mode': 'light'},
         {'k': 'bug', 'name': 'Bug-fix loop', 'sub': 'Routine', 'steps': 'Reproduce, failing test, fix, retest, log',
          'gates': [9, 10], 'gl': '09 &middot; 10', 'scans': 'All 3', 'trail': 'Root cause on close', 'mode': 'loop'},
         {'k': 'hot', 'name': 'Hotfix fast lane', 'sub': 'Outage or security', 'steps': 'Triage, minimal patch, smoke tests',
          'gates': [], 'gl': 'Triage &middot; live review', 'scans': 'All 3, fail closed', 'trail': 'Post-mortem; skipped tests logged as debt', 'mode': 'hot'}]
KINDS = {1: 'ai', 2: 'ai', 3: 'ai', 4: 'gate', 5: 'ai', 6: 'ai', 7: 'auto', 8: 'gate', 9: 'gate', 10: 'gate', 11: 'you'}
tabs = ''.join(f'<button type="button" role="tab" id="lane-{l["k"]}" class="kit-lane" aria-controls="lane-panel" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}" data-lane="{i}"><b>{l["name"]}</b><span>{l["sub"]}</span></button>' for i, l in enumerate(LANES))
mini = ''.join(f'<span data-kind="{KINDS[n]}" data-n="{n}">{n:02d}</span>' for n in range(1, 12))
f0 = LANES[0]
lanes_json = json.dumps([{k: H.unescape(v) if isinstance(v, str) else v for k, v in l.items()} for l in LANES], ensure_ascii=False)
LNOTES = [('Who picks the lane', 'The developer writes a spec from a template; the AI proposes the lane; the approver your process names confirms it.'),
          ('Never skipped', 'Security scans run in every lane.'), ('No silent shortcuts', 'What a fast lane skips is logged as debt.')]
lanes = f'''<section class="kit-sec kit-light kit-lanes-sec" aria-labelledby="lanes-h"><div class="wrap">
<div class="kit-head"><div data-kit-rv>{eb('Next in scope')}<span class="kit-planned">Coming next</span><h2 id="lanes-h" class="kit-h2">One workflow, scaled to the change.</h2></div><div data-kit-rv>{wn('Rigor scaled by hand', 'Lane set at step 01')}</div></div>
<div class="kit-lanes" data-kit-rv>
<div class="kit-lane-tabs" role="tablist" aria-label="Lanes">{tabs}</div>
<div class="kit-lane-panel" id="lane-panel" role="tabpanel" aria-labelledby="lane-full">
<p class="kit-mini-k">Steps and gates that run</p><div class="kit-mini" aria-hidden="true">{mini}<em class="kit-mini-x">Triage</em><em class="kit-mini-x">Live review</em></div>
<dl class="kit-lane-dl"><dt>Steps</dt><dd data-f="steps">{f0["steps"]}</dd><dt>Gates (proposed)</dt><dd data-f="gl">{f0["gl"]}</dd><dt>Security scans</dt><dd data-f="scans">{f0["scans"]}</dd><dt>Paper trail</dt><dd data-f="trail">{f0["trail"]}</dd></dl>
</div></div>
<script type="application/json" id="kit-lanes-data">{lanes_json}</script>
<ul class="kit-notes">{''.join(f'<li data-kit-rv><small>{a}</small><p>{b}</p></li>' for a, b in LNOTES)}</ul>
</div></section>'''

# ------------------------------------------------------------------ 13. the pilot
PILOT = [('team', 'Team', 'One client team'), ('code', 'Work', 'Real features from your backlog, through all 11 steps'),
         ('chart', 'Measured', 'Time per feature, human minutes at gates, issues caught before merge')]
pl = ''.join(f'<li><span class="ic">{ic(k)}</span><div><small>{a}</small><p>{b}</p></div></li>' for k, a, b in PILOT)
pilot = f'''<section class="kit-sec kit-dark kit-pilot-sec" id="engagement" aria-labelledby="pilot-h"><div class="wrap">
{head('The pilot', 'Start with a one-team pilot.', 'pilot-h', 'Judged on estimates', 'Measured on your team')}
<div class="kit-pilot">
<div id="team" data-kit-rv><h3>How we work with you</h3><p>Upcore builds with the kit, tuned to your codebase and conventions, so every feature arrives with its scope, tasks, approval log and test cases. For joint teams, your developers and ours work under one rulebook.</p>
<p class="kit-mini-k">First stack</p><ul class="kit-stackchips"><li>Vite + React</li><li>Node + Express</li></ul>
<p class="kit-mini-k">Coming next</p><ul class="kit-stackchips is-next"><li>Next.js</li><li>Django</li><li>Mobile</li></ul></div>
<div class="kit-pilot-card" data-kit-rv><p class="kit-mini-k">The pilot</p><ul>{pl}</ul>
<div class="kit-pilot-cta">{C.btn('engagement', cls='btn btn--signal')}</div>
<p class="kit-pilot-note">No price list: we agree pricing and terms on the discovery call, then send a written proposal with a fixed scope and price before any build starts. The AI tools and model usage run on your own accounts.</p></div>
</div>
</div></section>'''

# ------------------------------------------------------------------ 14. FAQ
FAQ = [
    ('How is this different from giving developers Copilot or Cursor?', 'Those tools generate code. AI-native engineering is the governed process around the AI: your rulebook loaded before any code, an 11-step workflow with four human gates, checks that block on every edit, security scans that fail closed and a written trail for every feature. Without that process, AI-written code still depends on someone catching its guesses in review.'),
    ('What is the Upcore AI Engineering Kit?', 'The rules, workflow, enforced checks and optional documentation we build with. It has a CLAUDE.md rulebook for your project and a feature workflow of 11 steps. Hooks lint and type-check on every edit and run the full check before the AI may finish. An optional documentation skill writes scope, tasks, the approval log and test cases after every gate.'),
    ('Who decides what ships?', 'People do. Four human gates open only with the exact word &ldquo;approved&rdquo;, and every decision is logged with who and when. Nothing is released until your developer decides at step 11.'),
    ('Which stacks does it support?', 'The first rule sets cover Vite + React and Node + Express, and Next.js, Django and mobile rule sets are coming next. On another stack, such as Java, .NET, Go or Python, we write its rule set from your codebase and conventions during pilot setup, before the first feature. Your standards travel with the project, so the same rules apply in every session.'),
    ('Can our developers work alongside yours?', 'Yes. Upcore builds with the kit, tuned to your codebase and conventions. For joint teams, your developers and ours work under one rulebook, so the same rules and gates apply to everyone, whether the team is 1 person or 10.'),
    ('How much faster is it?', 'The kit maps each SDLC phase to new estimates, for example implementation in 1 to 3 days instead of 2 to 4 weeks per feature. These are illustrative estimates, and the pilot measures them on your team before you commit.'),
    ('How do you handle security and intellectual property?', 'Five protections run in every lane: a secret scan on every commit, a package scan at step 7, a code scan at step 10, no AI access to .env files and a rule that outside text is information, never instructions. If a scanner cannot run, the commit is blocked. Builds run in your environment, on your servers or the machines you provide, and the AI runs on your own model accounts, so nothing is copied to Upcore machines. Our security and quality management are certified to ISO 27001 and ISO 9001. <a class="link" href="/security">Security details</a>'),
    ('Who pays for the AI tools and model usage?', 'You do, directly. The AI tools and model usage run on your own accounts, so you see the spend as it happens and the keys and data stay under your control. Our fee covers the engineering work, and we agree it on the discovery call.'),
    ('Can our team take it over later?', 'Yes. The rulebook, the workflow and the checks live in your repository, and in a joint team your developers already work under the same rulebook as ours.'),
    ('How soon can a pilot start?', 'A first team can usually run a pilot within weeks. We agree length and pricing on the discovery call.'),
    ('How does this relate to AI Governance?', 'AI Governance controls the AI your teams already use, across engineering and beyond: tools, spend, data and an audit trail. AI-Native Engineering is how we build your features. You can start with either. <a class="link" href="/ai-engineering-governance">AI Governance</a>'),
    ('Is this the right service for us?', 'Choose AI Governance if you want AI use across the company inventoried and controlled, a Fractional FDE if you have one AI pilot to take to production, and a Fractional AI Officer if you haven&rsquo;t decided where AI should go yet.'),
    ('Where is your team, and how do you work across time zones?', 'Our delivery team is in India, with clients in the USA, UK, South Africa, Australia, the UAE, New Zealand, Mauritius and India. Working hours and your point of contact are agreed in the pilot plan.'),
    ('What does it cost?', 'We don&rsquo;t publish a price list. You start with a one-team pilot on real features from your backlog, measured on time per feature, human minutes at gates and issues caught before merge. We agree pricing and terms on the discovery call, then send a written proposal with a fixed scope and price before any build starts.'),
]
fq = ''.join(f'<details><summary>{a}<span class="pm" aria-hidden="true"></span></summary><div class="ans"><p>{b}</p></div></details>' for a, b in FAQ)
faq = f'''<section class="h-sec" aria-labelledby="faq-h"><div class="wrap h-faq">
<div><p class="h-eyebrow" data-reveal>Questions</p><h2 id="faq-h" class="h-h2 h-h2--sm" data-reveal>Before you book a call.</h2></div>
<div class="faq">{fq}</div></div></section>'''

# ------------------------------------------------------------------ 16. CTA
final = f'''<section class="band band--flow cta-band h-cta kit-final" aria-labelledby="cta-h">{FL.cta_lines()}<div class="spot" aria-hidden="true"></div><div class="wrap">
<h2 id="cta-h" class="t-display" data-reveal>The AI executes. <span class="hl">People decide.</span></h2>
<p class="t-lead" data-reveal style="--d:1">Book a 45-minute discovery call. We&rsquo;ll look at your codebase and conventions and send a written plan for a one-team pilot, whether or not we work together.</p>
<div class="hero-ctas" data-reveal style="--d:2">{C.btn("cta_final", cls="btn btn--cyan")}</div>
<p class="cta-alt" data-reveal style="--d:3">Not ready for a call? <a href="/lp/governance-index">Score your AI code governance in 2 minutes <span aria-hidden="true">&rarr;</span></a></p>
</div></section>'''

page = '\n'.join([hero, problem, research, three, layers, rules, steps, hooks, security, docs, proof, lanes, pilot, faq, K.further_reading('aine'), final])
ld = C.graph('aine', [
    {'@type': 'Service', 'name': 'AI-Native Engineering', 'serviceType': 'Governed AI software delivery', 'url': C.SITE + C.FINAL_URL['aine'], 'provider': {'@id': C.ORG_ID},
     'description': 'Governed AI-native software delivery on the Upcore AI Engineering Kit: a project rulebook loaded before any code, an 11-step feature workflow with four human approval gates, enforced checks on every edit, fail-closed security scans and automatic documentation.',
     'audience': {'@type': 'Audience', 'audienceType': 'CTOs and CIOs'}, 'areaServed': C.AREA},
    {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': H.unescape(a), 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', H.unescape(b))}} for a, b in FAQ]}],
    crumb='AI-Native Engineering')
print('aine', C.write('ai-native-engineering.html', 'aine', 'AI-Native Engineering Services: Governed Delivery | Upcore',
      'AI-native engineering on the Upcore AI Engineering Kit: your rulebook before any code, 11 steps with four human gates, blocking checks and fail-closed security.',
      page, active='aine', ld=ld, group='solution', spine=False, main_cls='is-calm kit-page', head_extra=HEAD_EXTRA, js_extra=JS_EXTRA))
