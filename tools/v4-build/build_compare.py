"""Comparison pages (2026-10-07), honest about when the alternative is the right call:
/compare/ai-native-engineering-vs-ai-coding-tools and /compare/upcore-vs-building-in-house.
No figures or product feature claims beyond what the site already states.
2026-12-04: aligned with the Upcore AI Engineering Kit (no auto-merge, no feature flags, no Jira/Linear install, no fee/retainer).
Run from the repo root: python tools/v4-build/build_compare.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import chrome as C
import calm as K
import article as A

AINE = C.URL['aine']
TRAIL = lambda t: [(C.URL['home'], 'Home'), (C.URL['insights'], 'Insights'), (None, t)]


def ul(items):
    return '<ul class="ar-list">' + ''.join(f'<li><b>{a}</b> {b}</li>' for a, b in items) + '</ul>'


# ------------------------------------------------------------------ 1. vs AI coding tools
S1 = [
    ('short-answer', 'The short answer', A.callout('In one paragraph', '<p>AI coding tools generate code. AI-native engineering is the delivery process that makes that code safe to ship: a rulebook the AI loads before any code, checks that block on every edit, people at the risky steps and a record of every decision. It is not one or the other. The process runs around an AI coding agent.</p>')),
    ('tools-do-well', 'What AI coding tools do well', '<p>Assistants such as GitHub Copilot, Cursor and Claude Code have earned their place. Used well, they:</p>' + ul([
        ('Draft quickly.', 'Boilerplate, tests, migrations and first drafts arrive in seconds.'),
        ('Explain code.', 'Unfamiliar services and legacy modules become easier to read.'),
        ('Handle larger changes.', 'Many now work across several files and can prepare a pull request.'),
        ('Lift individual developers.', 'Especially on routine, well-understood work.')]) + '<p>If your team is small and everyone knows the codebase, that may be all you need for now.</p>'),
    ('where-they-stop', 'Where they stop', '<p>The tools work at the level of a developer and a task. Delivery problems show up at the level of the team and the system:</p>' + ul([
        ('They don&rsquo;t know your unwritten rules.', 'Architecture decisions, API conventions and schema constraints that live in senior engineers&rsquo; heads are invisible to them.'),
        ('They don&rsquo;t decide what is safe to merge.', 'Every AI-written change still needs a person to judge it, so review load lands on your most senior people.'),
        ('They don&rsquo;t keep a record.', 'Why a change was made, which rule it broke and who approved it is scattered across chats and pull-request comments.'),
        ('Leadership sees usage, not outcomes.', 'Seat counts and acceptance rates don&rsquo;t tell you what changed in production or what it cost.')])),
    ('side-by-side', 'Side by side', A.table(['Question', 'AI coding tools alone', 'AI-native engineering'], [
        ('What you get', 'Code suggestions and changes in each developer&rsquo;s editor', 'A governed process: a rulebook, 11 steps, human gates, blocking checks and a written trail'),
        ('Who reviews AI-written code', 'Senior engineers, line by line', 'Checks on every edit first; people approve at four gates'),
        ('Your architecture rules', 'Not known to the AI', 'Loaded before any code and enforced by checks'),
        ('Who decides', 'Whoever reviews the pull request', 'A person approves each gate; your developer decides the release'),
        ('Test record', 'Tests if someone writes them', 'Written first, in one test-case register per feature'),
        ('What leadership sees', 'Usage statistics', 'An approval log of every step: who, what, when')],
        'AI coding tools alone compared with AI-native engineering', us=2)),
    ('enough', 'When the tools alone are enough', ul([
        ('A small team', 'where everyone knows the codebase and reviews each other&rsquo;s work closely.'),
        ('Low-risk work', 'such as internal tools and prototypes, where a mistake is cheap to fix.'),
        ('Spare senior capacity', 'to review AI-written changes properly, without a queue building up.'),
        ('No audit trail needed', 'from customers, auditors or regulators.')])),
    ('need-more', 'When you need the process as well', ul([
        ('Several teams share services', 'and architecture is starting to drift.'),
        ('Review queues are growing', 'faster than your senior engineers can clear them.'),
        ('You handle regulated data', 'or customers ask who reviewed what and how.'),
        ('The board asks', 'what AI costs, what it changed and who is accountable.')])),
    ('fit', 'How they fit together', f'<p>Keep your tools for everyday work. An AI-native process sits around the agent that builds features: a rulebook in your repository, checks on every edit and commit, human gates and an approval log. Upcore runs it with Claude Code; the assistants your teams like keep doing what they do well.</p><p><a class="link" href="{AINE}#pipeline">See the 11 steps we run</a> &middot; <a class="link" href="{C.URL["guide-aine"]}">Read the guide to AI-native engineering</a></p>')]
F1 = [('Do we have to replace Copilot, Cursor or Claude Code?', 'No. Your developers can keep the assistants they like for everyday work. The features we build run through the kit, which uses Claude Code with your rulebook, checks and gates.'),
      ('Isn&rsquo;t this just code review with extra steps?', 'It moves most of the checking earlier and makes it automatic: a rulebook before any code, tasks a person approves before the build, test-first coding and checks on every edit. People then spend their review time where it matters, at four gates.'),
      ('How do we know it is worth it?', 'Start with a one-team pilot on real features from your backlog, measured on time per feature, human minutes at gates and issues caught before merge, before committing further.')]

# ------------------------------------------------------------------ 2. vs building in-house
S2 = [
    ('short-answer', 'The short answer', A.callout('In one paragraph', '<p>Build it yourself if you have a platform team with spare capacity and the patience to tune checks over months. Bring in Upcore if you want the process working on one team within weeks, measured against your own baseline, with someone accountable for keeping it working. You can also combine the two: your team builds alongside ours and owns the process at the end.</p>')),
    ('what-it-takes', 'What building it involves', '<p>An AI-native delivery process is more than a few CI jobs. To build it, your team would need to design and maintain:</p>' + ul([
        ('A project rulebook', 'for stack, structure, naming and hard bans, written so the AI loads it in every session.'),
        ('A feature workflow', 'of steps the AI follows, with human gates that open only on an explicit approval.'),
        ('Hooks that block,', 'running lint and type checks on every edit and the full check before the AI may finish.'),
        ('Security scans that fail closed', 'for secrets, dependencies and code, tuned so they catch real problems without blocking good work.'),
        ('Documentation written as the work happens:', 'scope, tasks, an approval log and test cases, kept accurate.'),
        ('Ongoing tuning', 'as your system, your models and your tools change, plus the training and change management for your teams.')])),
    ('side-by-side', 'Side by side', A.table(['Question', 'Build it in-house', 'With Upcore'], [
        ('Time to first results', 'Depends on your platform team&rsquo;s capacity, alongside its roadmap', 'A pilot on one team, scoped on the discovery call'),
        ('Who designs the process', 'Your platform team, learning as it goes', 'The Upcore AI Engineering Kit, tuned to your codebase'),
        ('Who maintains the rules', 'Your platform team', 'Upcore, with your developers under one rulebook'),
        ('Cost profile', 'Salaries and the opportunity cost of the platform team', 'A one-team pilot, then a written proposal with a fixed scope and price'),
        ('Where it runs', 'Your tools and repositories', 'Your tools and repositories')],
        'Building in-house compared with Upcore', us=2)),
    ('build', 'When building it yourself is right', ul([
        ('You have a platform team with real spare capacity', 'and leadership support for a long build.'),
        ('Your constraints are unusual,', 'such as fully air-gapped environments or custom tooling an outside team would need months to learn.'),
        ('You want to own every design decision', 'and have the time to make them.')])),
    ('bring-in', 'When bringing in Upcore is right', ul([
        ('You need results this quarter,', 'not after a platform project.'),
        ('Your platform team is fully committed', 'to the product roadmap.'),
        ('You want an outside benchmark', 'measured against your current process before you commit.'),
        ('You want someone accountable', 'for keeping the rules and checks current as your system evolves.')])),
    ('both', 'Doing both', f'<p>The options are not exclusive. In a joint team your developers and ours work under one rulebook, in your own repository, and your team can own the rules at the end. <a class="link" href="{AINE}#engagement">How the pilot works</a></p>')]
F2 = [('Can our team take it over later?', 'Yes. The rulebook, workflow and checks live in your repository, and in a joint team your developers already work under the same rulebook as ours.'),
      ('Is there a platform we have to buy?', 'No. The kit runs with Claude Code inside your repository, with open scanners such as Gitleaks, pnpm audit and Semgrep. Documentation can mirror to Google Drive.'),
      ('What does it cost?', 'We don&rsquo;t publish a price list. You start with a one-team pilot measured on time per feature, human minutes at gates and issues caught before merge. You get a written proposal with a fixed scope and price before any build starts.')]

PAGES = [
    ('cmp-tools', 'compare/ai-native-engineering-vs-ai-coding-tools.html', 'AI-native engineering vs AI coding tools',
     'AI-assisted vs <span class="hl">AI-native engineering.</span>',
     'You may already pay for GitHub Copilot, Cursor or Claude Code. What those tools do well, where they stop and when you need a delivery process around them.',
     S1, F1, 'AI-Native vs AI-Assisted Engineering | Upcore',
     'AI-assisted engineering adds tools to an unchanged process. AI-native engineering redesigns delivery around them. What each does well and when you need both.',
     ('Upcore vs building it in-house', C.URL['cmp-inhouse'])),
    ('cmp-inhouse', 'compare/upcore-vs-building-in-house.html', 'Upcore vs building it in-house',
     'Build it yourself, <span class="hl">or bring in Upcore?</span>',
     'Your platform team could build an AI-native delivery process. What that involves, when it is the right call and where an outside team saves time.',
     S2, F2, 'AI-Native Engineering: Build In-House or Partner? | Upcore',
     'What it takes to build an AI-native engineering process in-house, when that is the right call and when bringing in Upcore saves time. An honest comparison.',
     ('AI-native engineering vs AI coding tools', C.URL['cmp-tools']))]

# Byline and dates (2026-12-04): both pages first went live 2026-10-07 and were revised in the December overhaul.
AUTHOR, PUBLISHED, UPDATED = 'saswata-sengupta', '2026-10-07', '2026-12-04'
import authors as AU

for key, fname, crumb, h1, lead, secs, faqs, title, meta, other in PAGES:
    aside = f'<div class="ar-aside-cta"><p class="h-col">Also compare</p><a class="link" href="{other[1]}">{other[0]}</a></div>'
    hero, body, mins = A.page(TRAIL(crumb), 'Comparison', h1, lead, secs, meta_line=A.byline(AUTHOR, PUBLISHED, UPDATED), aside=aside)
    faq = K.faq(faqs, 'Common questions.')
    final = K.final('Measure it on <span class="hl">one team first.</span>',
                    'Book a 45-minute discovery call. We&rsquo;ll review your delivery process and outline a pilot on one team, whether or not we work together.',
                    f'Not ready for a call? <a href="{C.URL["guide-aine"]}">Read the guide to AI-native engineering <span aria-hidden="true">&rarr;</span></a>')
    ld = C.graph(key, A.ld_article(key, crumb, meta, mins, faqs, published=PUBLISHED, modified=UPDATED, author=AUTHOR), crumb=crumb, parents=[('Insights', C.FINAL_URL['insights'])])
    print(key, C.write(fname, key, title, meta, '\n'.join([hero, body, faq, final]), active='insights', ld=ld, group='comparison', spine=False, main_cls='is-calm',
                         article={'published': PUBLISHED, 'modified': UPDATED, 'author': AU.PEOPLE[AUTHOR]['name']}))
