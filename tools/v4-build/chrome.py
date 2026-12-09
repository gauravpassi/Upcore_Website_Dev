"""Shared V4.1 chrome: head, announcement, nav, footer, sticky CTA, scripts, JSON-LD.
LIVE=False builds noindex previews under /preview/; LIVE=True switches to final URLs, canonical,
index/follow and the production analytics tags (rollout only)."""
import json, os, re, html as _H
import tools as TL

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))  # repo root
SITE = 'https://www.upcoretech.com'
V = 33          # cache-buster for css/js/upcore-v4 + v4-analytics
CHAT_V = 25    # chat-widget.js (bump sitewide when it changes)
CTA_V = 3      # cta-tracking.js (bump sitewide when it changes)
LIVE = True
OG_IMAGE = SITE + '/images/og/upcore-v4.png'

PREVIEW_URL = {
    'home': '/preview/home-v4', 'aine': '/preview/ai-native-engineering',
    'tech-software': '/preview/who-we-help-tech-software', 'ecommerce-retail': '/preview/who-we-help-ecommerce-retail',
    'operations-heavy': '/preview/who-we-help-operations-heavy', 'professional-services': '/preview/who-we-help-professional-services',
    'results': '/preview/results', '404': '/preview/404', 'about': '/preview/about',
    'security': '/preview/security', 'contact': '/preview/contact', 'gov': '/preview/ai-engineering-governance', 'bpa': '/preview/business-process-automation', 'fao': '/preview/fractional-ai-officer', 'fde': '/preview/forward-deployed-engineer',
    'insights': '/preview/insights', 'guide-aine': '/preview/what-is-ai-native-engineering',
    'cmp-tools': '/preview/ai-native-engineering-vs-ai-coding-tools', 'cmp-inhouse': '/preview/upcore-vs-building-in-house',
}
FINAL_URL = {
    'home': '/', 'aine': '/ai-native-engineering',
    'tech-software': '/who-we-help/tech-software', 'ecommerce-retail': '/who-we-help/ecommerce-retail',
    'operations-heavy': '/who-we-help/operations-heavy', 'professional-services': '/who-we-help/professional-services',
    'results': '/results', '404': '/404', 'about': '/about',
    'security': '/security', 'contact': '/contact', 'gov': '/ai-engineering-governance', 'bpa': '/business-process-automation', 'fao': '/fractional-ai-officer', 'fde': '/forward-deployed-engineer',
    'insights': '/insights', 'guide-aine': '/learn/what-is-ai-native-engineering',
    'cmp-tools': '/compare/ai-native-engineering-vs-ai-coding-tools', 'cmp-inhouse': '/compare/upcore-vs-building-in-house',
}
URL = dict(FINAL_URL if LIVE else PREVIEW_URL)

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ICON = {
    'aine': '<path d="m8 7-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
    'gov': '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
    'bpa': '<path d="M4 7h10M4 12h16M4 17h7"/><circle cx="18" cy="7" r="2"/><circle cx="14" cy="17" r="2"/>',
    'fao': '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
    'fde': '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
    'tech-software': '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
    'ecommerce-retail': '<path d="M3 4h2l2.4 11.2a2 2 0 0 0 2 1.6h7.7a2 2 0 0 0 2-1.5L21 8H6"/><circle cx="10" cy="20" r="1.4"/><circle cx="17" cy="20" r="1.4"/>',
    'operations-heavy': '<path d="M4 20V10l5-3v13M9 20V5l6-2v17M15 20V9l5 2v9"/>',
    'professional-services': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
}
SOLUTIONS = [('aine', 'AI-Native Engineering', 'Governed AI delivery, spec to production', True),
             ('gov', 'AI Governance', 'Spend visibility, data controls, audit trails', False),
             ('bpa', 'Business Process Automation', 'Agents that run repetitive operations work', False),
             ('fao', 'Fractional AI Officer', 'An embedded AI lead on retainer', False),
             ('fde', 'Fractional FDE', 'Ships your AI pilot into production', False)]
SEGMENTS = [('tech-software', 'Tech &amp; Software', 'For CTOs and CIOs shipping with AI'),
            ('ecommerce-retail', 'Ecommerce &amp; Retail', 'Support, returns, catalog, ad spend'),
            ('operations-heavy', 'Operations-Heavy Businesses', 'Follow-ups, documents, collections'),
            ('professional-services', 'Professional Services', 'Accounting, law, wealth, staffing')]


def svg(k):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICON[k]}</svg>'


def btn(section, cls='btn', label='Book a discovery call', pulse=False, magnetic=True):
    return (f'<a class="{cls}{" btn-pulse" if pulse else ""}" href="#book-governance"{" data-magnetic" if magnetic else ""} data-gtm-cta="book-a-discovery-call" '
            f'data-gtm-cta-type="primary" data-gtm-cta-section="{section}">{label} <span class="btn-ico">{ARROW}</span></a>')


CHEV = '<svg class="chev" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true" focusable="false"><path d="M2.5 4.5 6 8l3.5-3.5"/></svg>'


def nav(active='', cta=None):
    """cta: (href, label, gtm slug) for pages whose call to action is not the booking modal."""
    cur = lambda k: ' aria-current="page"' if k == active else ''
    if cta:
        href, label, slug = cta
        go = lambda cls, sec: (f'<a class="{cls}" href="{href}" data-gtm-cta="{slug}" data-gtm-cta-type="primary" data-gtm-cta-section="{sec}">'
                               f'{label} <span class="btn-ico">{ARROW}</span></a>')
        top, sheet = go('btn btn--sm', 'nav'), go('btn btn--cyan', 'nav_menu')
    else:
        top, sheet = btn('nav', cls='btn btn--sm'), btn('nav_menu', cls='btn btn--cyan', magnetic=False)
    sol = ''.join(f'<a href="{URL[k]}"{cur(k)}><span class="di">{svg(k)}</span><span><b>{t}{"<span class=tag>Flagship</span>" if f else ""}</b><span>{d}</span></span></a>' for k, t, d, f in SOLUTIONS)
    seg = ''.join(f'<a href="{URL[k]}"{cur(k)}><span class="di">{svg(k)}</span><span><b>{t}</b><span>{d}</span></span></a>' for k, t, d in SEGMENTS)
    return f'''<header class="nav" data-island>
  <div class="nav-in">
    <a class="nav-logo" href="{URL['home']}" aria-label="Upcore home"><img class="logo-ink" src="/images/upcore-logo-ink-306.png" alt="Upcore" width="102" height="26" /><img class="logo-light" src="/images/upcore-logo-light-306.png" alt="" width="102" height="26" aria-hidden="true" loading="lazy" /></a>
    <nav aria-label="Primary" id="nav-primary"><div class="nav-here" hidden><p class="nav-here-k">On this page</p><div class="nav-here-list"></div></div><ul class="nav-menu" role="list">
      <li><a class="flag" href="{URL['aine']}"{cur('aine')}>AI-Native Engineering</a></li>
      <li><button type="button" aria-expanded="false" aria-controls="drop-solutions">Solutions {CHEV}</button><div class="drop" id="drop-solutions">{sol}</div></li>
      <li><button type="button" aria-expanded="false" aria-controls="drop-who">Who we help {CHEV}</button><div class="drop" id="drop-who">{seg}</div></li>
      <li><a href="{URL['results']}"{cur('results')}>Results</a></li>
      <li><a href="{URL['insights']}"{cur('insights')}>Insights</a></li>
      <li><a href="{URL['about']}"{cur('about')}>About</a></li>
    </ul><div class="nav-sheet-foot">{sheet}<p class="nav-sheet-meta"><a href="{URL['contact']}">Contact</a><a href="{URL['security']}">Security &amp; trust</a><a href="mailto:gaurav@upcoretechnologies.com">Email us</a></p></div></nav>
    <button class="nav-ctx" type="button" tabindex="-1" aria-hidden="true"><svg class="nav-ring" viewBox="0 0 20 20" focusable="false"><circle cx="10" cy="10" r="8" /><circle class="nav-ring-fill" cx="10" cy="10" r="8" pathLength="1" /></svg><span class="nav-ctx-more">Menu</span></button>
    <div class="nav-cta">
      {top}
      <button class="nav-burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="nav-primary"><span></span></button>
    </div>
  </div>
</header>'''


def footer():
    sol = ''.join(f'<li><a href="{URL[k]}">{t}</a></li>' for k, t, d, f in SOLUTIONS)
    seg = ''.join(f'<li><a href="{URL[k]}">{t}</a></li>' for k, t, d in SEGMENTS)
    return f'''<footer class="foot">
  <div class="wrap">
    <div class="foot-top">
      <div class="foot-brand"><img src="/images/upcore-logo-light-306.png" alt="Upcore" width="102" height="26" loading="lazy" /><p>AI-native engineering, governed from spec to production, and the automation that runs around it.</p></div>
      <nav class="foot-nav" aria-label="Footer">
        <div><h2 class="foot-h">Solutions</h2><ul>{sol}</ul></div>
        <div><h2 class="foot-h">Who we help</h2><ul>{seg}</ul></div>
        <div><h2 class="foot-h">Company</h2><ul><li><a href="{URL['about']}">About</a></li><li><a href="/results">Results</a></li><li><a href="{URL['insights']}">Insights</a></li><li><a href="{URL['contact']}">Contact</a></li><li><a href="{URL['security']}">Security</a></li></ul></div>
        <div><h2 class="foot-h">Legal</h2><ul><li><a href="/privacy">Privacy</a></li><li><a href="/terms">Terms</a></li><li><button type="button" class="foot-link" data-consent-open>Cookie settings</button></li></ul></div>
      </nav>
    </div>
    <div class="foot-word" aria-hidden="true">upcore</div>
    <div class="foot-bot"><span>&copy; 2026 Upcore Technologies</span><ul class="foot-certs" aria-label="Certifications"><li>ISO 27001</li><li>ISO 9001</li><li>CMMI Level 3</li><li>Nasscom member</li></ul></div>
  </div>
</footer>'''


ANNC_ENG = ('Now booking AI-Native Engineering pilots: one team, real features from your backlog.', 'Pilots now booking', 'How a pilot works', 'aine#engagement')
ANNC_OPS = ('Now booking one-workflow pilots. Our standard: a first agent live within 30 days of design sign-off.', 'One-workflow pilots now booking', 'How it works', 'self#engagement')


def annc(kind, self_key):
    full, short, link, target = kind
    href = (URL['aine'] + '#engagement') if target.startswith('aine') else (URL[self_key] + '#engagement')
    return f'<div class="annc"><span class="annc-full">{full}</span><span class="annc-short">{short}.</span> <a href="{href}">{link} <span aria-hidden="true">&rarr;</span></a></div>'


# V4 pages load every tag through GTM (container import: tools/gtm-container-upcore-v4.json).
# Consent Mode v2 defaults run first: denied in the UK/EEA/Switzerland until the visitor accepts,
# granted elsewhere; a stored choice is re-applied. gtag stays a local function so the site
# scripts push to dataLayer (window.upcGTM), and {tagging:'gtm'} is the flag every GTM trigger
# checks, so legacy pages that still load gtag.js directly are never double counted.
TRACKING = '''<script>window.dataLayer=window.dataLayer||[];window.upcGTM=true;(function(){function g(){dataLayer.push(arguments)}g('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',region:[__EEA__],wait_for_update:500});g('consent','default',{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'});g('set','ads_data_redaction',true);try{var c=localStorage.getItem('upc_consent');if(c==='granted'||c==='denied')g('consent','update',{ad_storage:c,ad_user_data:c,ad_personalization:c,analytics_storage:c})}catch(e){}})();dataLayer.push({tagging:'gtm',content_group:'__GROUP__'});</script>
<!-- Google Tag Manager, loaded on the visitor's first interaction (decided 2026-12-04, docs/TRACKING.md) -->
<script>(function(w,d){var on=0,ev=['pointerdown','pointermove','keydown','touchstart','scroll','wheel'];function go(){if(on)return;on=1;ev.forEach(function(e){w.removeEventListener(e,go,{passive:true})});w.dataLayer.push({'gtm.start':new Date().getTime(),event:'gtm.js'});var j=d.createElement('script');j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id=GTM-MH5PB32L';d.head.appendChild(j)}ev.forEach(function(e){w.addEventListener(e,go,{passive:true})});w.upcLoadTags=go})(window,document);</script>
<!-- End Google Tag Manager -->'''.replace('__EEA__', "'AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','IS','LI','NO','GB','CH'")

# Geist and Geist Mono, self-hosted since 2026-12-04 (fonts/, from Google Fonts, SIL Open Font License): one variable
# file per subset; latin-ext only downloads when a page uses those characters (for example the rupee sign).
_LATIN = 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'
_LATIN_EXT = 'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF'
FONTS = ('<link rel="preload" href="/fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin />\n<style>'
         + ''.join(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url(/fonts/{f}-{sub}.woff2) format('woff2');unicode-range:{rng}}}"
                   for fam, f, w in (('Geist', 'geist', '400 600'), ('Geist Mono', 'geist-mono', '400 500'))
                   for sub, rng in (('latin', _LATIN), ('latin-ext', _LATIN_EXT)))
         + '</style>')

ORG_ID = SITE + '/#organization'
ORG = {'@type': 'Organization', '@id': ORG_ID, 'name': 'Upcore Technologies', 'url': SITE, 'logo': SITE + '/upcore-logo.png',
       'description': 'Upcore Technologies builds software for engineering teams under a governed AI process (a rulebook loaded before any code, 11 steps, four human gates), builds AI agents that automate business processes, with AI governance and a Fractional AI Officer service.',
       'knowsAbout': ['AI-native engineering', 'AI software delivery governance', 'AI governance', 'Business process automation', 'AI agents'],
       'sameAs': ['https://www.linkedin.com/company/upcoretech', 'https://clutch.co/profile/upcore-technologies', 'https://www.designrush.com/agency/profile/upcore-technologies'],
       # Same facts as the /contact page schema (build_contact.py); keep the two in sync.
       'address': {'@type': 'PostalAddress', 'streetAddress': 'Unit No. 625, 6th Floor, Tower-A, Bestech Business Tower, Sector 66',
                   'addressLocality': 'Mohali', 'addressRegion': 'Punjab', 'postalCode': '160062', 'addressCountry': 'IN'},
       'contactPoint': {'@type': 'ContactPoint', 'contactType': 'sales', 'email': 'gaurav@upcoretechnologies.com', 'telephone': '+91-99881-35327'}}
AREA = ['US', 'GB', 'ZA', 'AU', 'AE', 'NZ', 'MU', 'IN']


def graph(key, nodes, crumb=None, parents=()):
    """parents: [(name, path)] between Home and this page, matching the visible breadcrumb trail."""
    url = SITE + FINAL_URL[key]
    g = [ORG] + nodes
    if crumb:
        trail = [('Home', SITE + '/')] + [(n, SITE + p) for n, p in parents] + [(crumb, url)]
        g.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i, 'name': n, 'item': u} for i, (n, u) in enumerate(trail, 1)]})
    return {'@context': 'https://schema.org', '@graph': g}


_HEAD_RE = re.compile(r'<(h[1-3])(\s[^>]*)?>([\s\S]*?)</\1>')


def _headline_period(m):
    """Brand voice (docs/BRAND-VOICE.md section 3): one-phrase headlines carry no trailing period;
    headlines of two or more sentences keep theirs ("The AI executes. People decide.")."""
    tag, attrs, inner = m.group(1), m.group(2) or '', m.group(3)
    text = _H.unescape(re.sub(r'<[^>]+>', '', inner)).strip()
    if not text.endswith('.') or text.endswith('..') or re.search(r'[.!?]\s', text[:-1]):
        return m.group(0)
    i = inner.rfind('.')
    return f'<{tag}{attrs}>{inner[:i]}{inner[i + 1:]}</{tag}>'


# Engagement analytics, CTA click tracking and the chat widget (Ari + the booking modal) load once the page has
# finished loading (2026-12-09), so they never compete with the first screen. A booking button pressed before then
# loads them at once, and the press is replayed when chat-widget.js has arrived, so the modal still opens.
LATER = """<script>(function(){var S=['/js/v4-analytics.js?v=__V__','/cta-tracking.js?v=__CTA__','/chat-widget.js?v=__CHAT__'],on=0,ready=0,pend=null;
function go(){if(on)return;on=1;S.forEach(function(u){var e=document.createElement('script');e.src=u;e.async=false;if(u.indexOf('chat-widget')>-1)e.onload=function(){ready=1;if(pend){var a=pend;pend=null;a.click();}};document.body.appendChild(e);});}
document.addEventListener('click',function(e){if(ready)return;var a=e.target.closest&&e.target.closest('a[href="#book-governance"]');if(!a)return;e.preventDefault();e.stopImmediatePropagation();pend=a;go();},true);
if(document.readyState==='complete')setTimeout(go,0);else addEventListener('load',function(){setTimeout(go,0);});})();</script>"""


def og_card(key, title):
    """The page's own social card (images/og/pages/<slug>.jpg, made by build_og.mjs) when it exists, else the
    site-wide image. Returns (absolute image URL, alt text)."""
    slug = FINAL_URL[key].strip('/').replace('/', '__') or 'home'
    if os.path.exists(os.path.join(ROOT, 'images', 'og', 'pages', slug + '.jpg')):
        return SITE + '/images/og/pages/' + slug + '.jpg', title
    return OG_IMAGE, 'Upcore: AI-native engineering, governed from spec to production.'


def write(fname, key, title, meta, body, active='', ld=None, og=None, group='page', annc_kind=ANNC_ENG, spine=True, main_cls='', noindex=False, article=None,
          head_extra='', js_extra=''):
    """article: {'published': ISO date, 'modified': ISO date, 'author': name or ''} switches og:type to article.
    head_extra / js_extra: page-specific stylesheet and script tags (the AI-Native Engineering page's kit scenes)."""
    canon = SITE + FINAL_URL[key]
    og_img, og_alt = og_card(key, og or title)
    og_type, og_article = 'website', ''
    if article:
        og_type = 'article'
        og_article = (f'\n<meta property="article:published_time" content="{article["published"]}" />'
                      f'\n<meta property="article:modified_time" content="{article["modified"]}" />'
                      + (f'\n<meta property="article:author" content="{article["author"]}" />' if article.get('author') else ''))
    ld_tag = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n' if ld else ''
    robots = '<meta name="robots" content="index, follow, max-image-preview:large" />\n<link rel="canonical" href="' + canon + '" />' if LIVE else '<meta name="robots" content="noindex, nofollow" />'
    if noindex:
        robots = '<meta name="robots" content="noindex, follow" />'
    track = TRACKING.replace('__GROUP__', group) if LIVE else ''
    noscript = '<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-MH5PB32L" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>\n' if LIVE else ''
    body_html = _HEAD_RE.sub(_headline_period, body)  # sprite must be generated after body is built
    html = f'''<!DOCTYPE html>
<html lang="en" class="no-js v4">
<head>
<meta charset="UTF-8" />
<script>document.documentElement.classList.replace('no-js','js');setTimeout(function(){{if(!window.__v4)document.documentElement.classList.add('reveal-all')}},4000)</script>
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
{track}
<title>{title}</title>
<meta name="description" content="{meta}" />
{robots}
<meta property="og:type" content="{og_type}" />{og_article}
<meta property="og:site_name" content="Upcore Technologies" />
<meta property="og:url" content="{canon}" />
<meta property="og:title" content="{og or title}" />
<meta property="og:description" content="{meta}" />
<meta property="og:image" content="{og_img}" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="{og_alt}" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:image" content="{og_img}" />
<meta name="theme-color" content="#FFFFFF" />
<link rel="icon" href="/favicon.ico" />
{FONTS}
<link rel="stylesheet" href="/css/upcore-v4.css?v={V}" />
<link rel="stylesheet" href="/css/upcore-v5.css?v={V}" />
{head_extra}{ld_tag}</head>
<body>
{noscript}<div class="progress" aria-hidden="true"></div>
<a class="skip" href="#main">Skip to content</a>
{annc(annc_kind, key)}
{nav(active)}
<main id="main" class="flow-main{(' ' + main_cls) if main_cls else ''}">
{'<div class="spine" aria-hidden="true"><span class="spine-fill"></span></div>' if spine else ''}
{body_html}
</main>
{footer()}
<div class="mcta">{btn('mobile_sticky', magnetic=False)}</div>
{TL.sprite()}
<script src="/js/upcore-v4.js?v={V}" defer></script>
<script src="/js/upcore-v5.js?v={V}" defer></script>
{LATER.replace('__V__', str(V)).replace('__CTA__', str(CTA_V)).replace('__CHAT__', str(CHAT_V))}
{js_extra}</body>
</html>
'''
    out = os.path.join(ROOT, fname) if LIVE else os.path.join(ROOT, 'preview', PREVIEW_URL[key].rsplit('/', 1)[1] + '.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(html)
    return len(html)
