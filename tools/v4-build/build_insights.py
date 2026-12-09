"""/insights (2026-10-07): the single hub for every guide, comparison, framework and industry playbook
(insights/*, learn/*, compare/*). Titles, descriptions and reading times are read from the pages at build
time, so re-run this after adding or renaming an article. Filter chips + search (JS module "Insights hub");
everything is visible without JS. The newsletter form keeps the previous endpoint and subject.
2026-12-04: the full list is grouped by topic cluster (TOPICS: one section per topic with an h2, a short
description and an in-page anchor, plus a row of jump links), and reading times come from article.read_minutes,
the same calculation the article pages print. Every row stays inside [data-hub], so the type chips and search
still filter all of them; a topic left with no visible rows is hidden by a rule in css/upcore-v5.css.
Run from the repo root (after the guide and comparison builders): python tools/v4-build/build_insights.py"""
import os, sys, re, glob, json, html as H
sys.path.insert(0, os.path.dirname(__file__))
import chrome as C
import calm as K
import article as A

HERE = os.path.dirname(os.path.abspath(__file__))
FEATURED = ['learn/what-is-ai-native-engineering.html', 'compare/ai-native-engineering-vs-ai-coding-tools.html', 'compare/upcore-vs-building-in-house.html']
DISPLAY = {'learn/what-is-ai-native-engineering.html': 'What is AI-native engineering?',
           'compare/ai-native-engineering-vs-ai-coding-tools.html': 'AI-native engineering vs AI coding tools',
           'compare/upcore-vs-building-in-house.html': 'Build it in-house, or bring in Upcore?'}
FRAMEWORKS = {'insights/human-in-the-loop.html', 'insights/roi-business-case-ai-agents.html', 'insights/choosing-first-ai-agent.html'}
# Library JSON pages declare their own kind; a 'framework' there joins FRAMEWORKS (2026-10-28, for the content pipeline).
for _j in glob.glob(os.path.join(HERE, 'content', '*.json')):
    _d = json.load(open(_j, encoding='utf-8'))
    if _d.get('kind') == 'framework':
        FRAMEWORKS.add(_d['file'])
LATEST = 4  # newest articles shown above the full list, by JSON-LD datePublished
TYPES = [('guide', 'Guides'), ('comparison', 'Comparisons'), ('framework', 'Frameworks'), ('playbook', 'Industry playbooks')]
TYPE_LABEL = dict(TYPES)

# Topic clusters, in page order: (anchor id, heading, one-line description). Anchors are linkable (/insights#ai-agents).
TOPICS = [('ai-native-engineering', 'AI-native engineering', 'Governed AI software delivery: what it is, how to review AI-written code and how it compares with AI coding tools.'),
          ('ai-governance', 'AI governance and security', 'Data governance, compliance and where people stay in control of AI decisions.'),
          ('ai-strategy', 'AI strategy and the business case', 'Where AI pays off, how to choose the first project and how to make the case to finance.'),
          ('ai-agents', 'AI agents and automation', 'How AI agents work, what they can run in operations and how to choose a platform.'),
          ('ai-by-industry', 'AI by industry', 'Playbooks and guides for specific sectors, from banking and logistics to healthcare and law.')]
TOPIC_NAME = {k: n for k, n, _ in TOPICS}
# Where each article sits. Articles not listed here: industry playbooks go to 'ai-by-industry'; the rest are placed by
# their backlog cluster (tools/content/backlog.json, so the content pipeline needs no edit here), else 'ai-agents'.
TOPIC = {
    'learn/what-is-ai-native-engineering.html': 'ai-native-engineering', 'learn/how-to-review-ai-generated-code.html': 'ai-native-engineering',
    'compare/ai-native-engineering-vs-ai-coding-tools.html': 'ai-native-engineering', 'compare/upcore-vs-building-in-house.html': 'ai-native-engineering',
    'learn/ai-data-governance.html': 'ai-governance', 'learn/hipaa-compliant-ai.html': 'ai-governance', 'insights/human-in-the-loop.html': 'ai-governance',
    'compare/ai-agents-vs-copilot-financial-services.html': 'ai-governance',
    'learn/enterprise-ai-strategy.html': 'ai-strategy', 'insights/roi-business-case-ai-agents.html': 'ai-strategy', 'insights/choosing-first-ai-agent.html': 'ai-strategy',
    'learn/how-ai-agents-work.html': 'ai-agents', 'learn/ai-agent-memory.html': 'ai-agents', 'learn/ai-agent-vs-llm.html': 'ai-agents',
    'learn/top-ai-agent-platforms.html': 'ai-agents', 'learn/ai-workforce-platform.html': 'ai-agents',
    'learn/ai-in-banking.html': 'ai-by-industry',
}
CLUSTER_TOPIC = {'A': 'ai-native-engineering', 'B': 'ai-governance', 'C': 'ai-strategy', 'D': 'ai-strategy', 'E': 'ai-agents'}
try:
    _bl = json.load(open(os.path.join(C.ROOT, 'tools', 'content', 'backlog.json'), encoding='utf-8'))
    BACKLOG_CLUSTER = {i['path']: i.get('cluster') for i in _bl.get('items', []) if i.get('path')}
except (OSError, ValueError):
    BACKLOG_CLUSTER = {}
# Page-specific rules until they move into css/upcore-v5.css (hub block): the jump-link row, space above each topic
# group, and hiding a group whose rows are all filtered out by the type chips or the search box.
HUB_CSS = ''  # the hub's topic rules live in css/upcore-v5.css (2026-12-04)


def kind(f):
    f = f.replace(os.sep, '/')
    if f.startswith('learn/'):
        return 'guide'
    if f.startswith('compare/'):
        return 'comparison'
    return 'framework' if f in FRAMEWORKS else 'playbook'


def topic(f, k):
    if f in TOPIC:
        return TOPIC[f]
    if k == 'playbook':
        return 'ai-by-industry'
    return CLUSTER_TOPIC.get(BACKLOG_CLUSTER.get('/' + f[:-5]), 'ai-agents')


def read(f):
    s = open(os.path.join(C.ROOT, f), encoding='utf-8').read()
    title = H.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1)).strip()
    title = re.sub(r'\s*\|\s*Upcore.*$', '', title)
    title = DISPLAY.get(f.replace(os.sep, '/'), title)
    m = re.search(r'<meta name="description" content="([^"]*)"', s)
    desc = H.unescape(m.group(1)).strip() if m else ''
    mins = A.page_minutes(s)  # the same number the article prints under its title
    if mins is None:  # a page without the article layout: same calculation over its main content
        main = re.search(r'<main[^>]*>(.*)</main>', s, re.S)
        mins = A.read_minutes(re.sub(r'<script.*?</script>|<style.*?</style>', ' ', main.group(1) if main else s, flags=re.S))
    url = '/' + f.replace(os.sep, '/')[:-5]
    pub = re.search(r'"datePublished": "(\d{4}-\d{2}-\d{2})"', s)
    f = f.replace(os.sep, '/')
    return dict(f=f, title=title, desc=desc, mins=mins, url=url, kind=kind(f), topic=topic(f, kind(f)), pub=pub.group(1) if pub else '')


files = sorted(set(glob.glob(os.path.join(C.ROOT, 'learn', '*.html')) + glob.glob(os.path.join(C.ROOT, 'compare', '*.html'))
                   + [p for p in glob.glob(os.path.join(C.ROOT, 'insights', '*.html')) if not p.endswith('index.html')]))
items = [read(os.path.relpath(p, C.ROOT)) for p in files]
by_f = {i['f']: i for i in items}
order = {k: n for n, (k, _) in enumerate(TYPES)}
t_order = {k: n for n, (k, _, _) in enumerate(TOPICS)}
f_order = {f: n for n, f in enumerate(FEATURED)}  # within a topic: the Start-here pages first, then by type and title
rest = sorted(items, key=lambda i: (t_order[i['topic']], f_order.get(i['f'], 99), order[i['kind']], i['title'].lower()))

e = lambda s: H.escape(s, quote=True)
row = lambda i: (f'<li data-type="{i["kind"]}"><a href="{i["url"]}"><span class="hb-k">{TYPE_LABEL[i["kind"]].rstrip("s")}</span><span class="hb-t"><b>{e(i["title"])}</b>'
                 f'<span class="hb-d">{e(i["desc"])}</span></span><span class="hb-m">{i["mins"]} min</span><i aria-hidden="true">{C.ARROW}</i></a></li>')
feat = ''.join(f'<li data-reveal style="--d:{n}" data-type="{i["kind"]}"><a href="{i["url"]}"><span class="hb-k">{TYPE_LABEL[i["kind"]].rstrip("s")}</span><b>{e(i["title"])}</b><span class="hb-d">{e(i["desc"])}</span><span class="hb-m">{i["mins"]} min read</span><i aria-hidden="true">{C.ARROW}</i></a></li>'
               for n, i in enumerate(by_f[f] for f in FEATURED if f in by_f))
counts = {k: sum(1 for i in items if i['kind'] == k) for k, _ in TYPES}
chips = (f'<button type="button" class="hb-chip is-on" data-filter="all" aria-pressed="true">All <span>{len(items)}</span></button>'
         + ''.join(f'<button type="button" class="hb-chip" data-filter="{k}" aria-pressed="false">{l} <span>{counts[k]}</span></button>' for k, l in TYPES))
groups = [(k, n, d, [i for i in rest if i['topic'] == k]) for k, n, d in TOPICS]
groups = [g for g in groups if g[3]]
# Jump links, not filter chips: plain links (class "link", not "hb-chip"), so the hub script doesn't treat them as filters.
jump = ''.join(f'<a class="link" href="#{k}">{n}</a>' for k, n, _, _ in groups)

hero = K.hero_page([(C.URL['home'], 'Home'), (None, 'Insights')], 'Insights',
                   'AI, explained <span class="hl">for leaders.</span>',
                   'Plain-English guides to AI-native engineering, AI governance and automation, honest comparisons, and playbooks by industry.',
                   extra=f'<div class="hb-tools" data-reveal style="--d:4"><label class="hb-search"><span class="sr">Search insights</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true" focusable="false"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input type="search" placeholder="Search {len(items)} articles" data-hb-search autocomplete="off" /></label></div>')
featured = f'''<section class="h-sec h-sec--tight hb-feat-sec" aria-labelledby="start-h"><div class="wrap">
<p class="h-col" id="start-h">Start here</p><ul class="hb-feat">{feat}</ul></div></section>'''
newest = sorted((i for i in items if i['pub'] and i['f'] not in FEATURED), key=lambda i: (i['pub'], i['title']), reverse=True)[:LATEST]
latest = f'''<section class="h-sec h-sec--tight" aria-labelledby="new-h"><div class="wrap">
<div class="hb-bar"><h2 id="new-h" class="h-h3">Latest</h2></div><ul class="hb-list">{''.join(row(i) for i in newest)}</ul></div></section>''' if newest else ''
grp_html = ''.join(f'''<div class="hb-grp" id="{k}">
<div class="hb-bar"><div><h3 id="{k}-h" class="h-h3">{n}</h3><p class="hb-side">{d}</p></div><span class="h-col">{len(rows)} article{"s" if len(rows) != 1 else ""}</span></div>
<ul class="hb-list">{''.join(row(i) for i in rows)}</ul></div>''' for k, n, d, rows in groups)
listing = f'''<section class="h-sec hb-list-sec" id="all" aria-labelledby="all-h"><div class="wrap" data-hub>
<div class="hb-bar"><h2 id="all-h" class="h-h3">Everything we&rsquo;ve published, by topic</h2><div class="hb-chips" role="group" aria-label="Filter by type">{chips}</div></div>
<nav class="hb-jump" aria-label="Jump to a topic">{jump}</nav>
{grp_html}
<p class="hb-empty" hidden>No matches. Try a different word, or <button type="button" class="hb-reset">show everything</button>.</p>
</div></section>'''
news = f'''<section class="h-sec h-sec--tight h-sec--alt" aria-labelledby="nl-h"><div class="wrap hb-news">
<div>{K.eyebrow("New guides by email")}<h2 id="nl-h" class="h-h2 h-h2--sm" data-reveal>Get the next guide first.</h2>
<p class="hb-side" data-reveal style="--d:1">An occasional email when we publish something new. No sales sequences.</p></div>
<form class="hb-form" data-newsletter novalidate><label class="ct-f"><input type="email" name="email" autocomplete="email" placeholder=" " required /><span class="hb-fl">Work email</span></label>
<input class="ct-hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" />
<button class="btn" type="submit"><span class="hb-send">Subscribe</span> <span class="btn-ico">{C.ARROW}</span></button>
<p class="hb-msg" role="status" aria-live="polite"></p></form></div></section>'''
final = K.final('Want this applied <span class="hl">to your teams?</span>',
                'Book a 45-minute discovery call. We&rsquo;ll look at where you are with AI and send a written plan, whether or not we work together.')

page = '\n'.join([hero, featured, latest, listing, news, final])
ld = C.graph('insights', [{'@type': 'CollectionPage', 'name': 'Upcore Insights', 'url': C.SITE + C.FINAL_URL['insights'],
                           'hasPart': [{'@type': 'Article', 'headline': i['title'], 'url': C.SITE + i['url']} for i in rest]}], crumb='Insights')
print('insights', len(items), 'items in', len(groups), 'topics', C.write('insights/index.html', 'insights', 'Insights: AI-Native Engineering &amp; Governance | Upcore',
      'Plain-English guides to AI-native engineering, AI governance and automation, honest comparisons, and AI playbooks by industry.',
      page, active='insights', ld=ld, group='insights', spine=False, main_cls='is-calm', head_extra=HUB_CSS))
