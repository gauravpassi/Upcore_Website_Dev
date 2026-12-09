"""/learn/what-is-ai-native-engineering (2026-10-07): the category guide. Definition, AI-assisted vs
AI-native, why it matters, the building blocks, how roles change, what to measure, common mistakes,
how to start, FAQ. Educational and vendor-neutral in tone; links into /ai-native-engineering.
2026-12-04: building blocks, measures and advice aligned with the Upcore AI Engineering Kit (no auto-merge, no feature flags).
2026-12-04 (backlog R01, first pass): byline (Saswata Sengupta, linked to /about#saswata-sengupta), visible Published and
Updated dates, the DORA 2024 figure with its correlation caveat beside Veracode 2025. Two statistics, both already
cited on /ai-native-engineering. Still to do for R01: the expansion to a full pillar (see tools/content/backlog.json).
Run from the repo root: python tools/v4-build/build_guide.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import chrome as C
import calm as K
import article as A
import authors as AU

AUTHOR, PUBLISHED, UPDATED = 'saswata-sengupta', '2026-10-07', '2026-12-04'  # first in git 2026-10-07; R01 refresh 2026-12-04
VERACODE = 'https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/'
DORA = 'https://dora.dev/research/2024/dora-report/'

AINE = C.URL['aine']
DEF = A.callout('Definition', '<p><b>AI-native engineering</b> is a way of building software in which AI agents do most of the routine design, coding and testing work inside a delivery process designed for them. That process has written specs, architecture rules the machine can check, checks that run on every change and block on errors, people who approve the risky steps and a record of every decision. People set the rules, approve the work at set gates and decide what ships.</p>')

S = []
S.append(('definition', 'The short answer', f'''{DEF}
<p>Most teams now use AI to write code. Far fewer have changed how software gets specified, reviewed and released to match. AI-native engineering is that second step. The question stops being &ldquo;how do we help each developer type faster?&rdquo; and becomes &ldquo;how do we run delivery when much of the first draft is written by a machine?&rdquo;</p>
<p>The answer is not a single tool. It is a process with a small number of parts, each of which makes AI-written work easier to trust: clearer inputs, explicit rules, automated checks, people at the risky steps and a written trail of what was decided and why.</p>'''))

S.append(('vs-assisted', 'AI-assisted versus AI-native', f'''<p>The difference is where the change happens. AI-assisted engineering adds tools to an unchanged process. AI-native engineering redesigns the process around what the tools do well and the mistakes they tend to make.</p>
{A.table(['Question', 'AI-assisted', 'AI-native'], [
    ('Unit of work', 'A prompt in a developer&rsquo;s editor', 'A written spec with acceptance criteria'),
    ('Architecture rules', 'In senior engineers&rsquo; heads', 'In a rulebook the AI loads before any code'),
    ('Review', 'People read every AI-written line', 'Checks run on every edit; people approve at set gates'),
    ('Who decides', 'Whoever reviews the pull request', 'The AI proposes; a person approves each risky step'),
    ('Tests', 'Written when someone remembers', 'Written first, in one test-case register'),
    ('Record', 'Pull-request comments', 'A log of every step: who, what, when'),
    ('Who benefits', 'Individual developers', 'The whole team, measurably')], 'AI-assisted and AI-native engineering compared', us=2)}
<p>Neither is wrong. AI assistants are often the right first step. The trouble starts when output rises but the process around it stays the same: review queues grow, architecture drifts and nobody can say what changed or why.</p>'''))

S.append(('why-now', 'Why it matters now', f'''<p>When AI writes the first draft, the bottleneck moves. Writing code gets cheaper; reading, checking and trusting it does not. Senior engineers end up reviewing more code they did not write, often without the context of why it was written that way.</p>
<p>Quality is the other pressure. Veracode&rsquo;s <a href="{VERACODE}">2025 GenAI Code Security Report</a> found that in 45% of test cases, AI-written code introduced a top-10 security flaw. Tools built to scan human-written code were not designed for the mistakes models make, such as importing packages that do not exist or quietly inverting a permission check.</p>
<p>Delivery stability shows the same strain. Google&rsquo;s DORA research team, in the <a href="{DORA}">Accelerate State of DevOps Report 2024</a>, estimated a 7.2% drop in delivery stability for every 25% rise in AI adoption. That is a correlation across the teams surveyed, not proof that AI caused the drop, but it points the same way: more AI output without a process to check it makes releases less predictable.</p>
<p>Leadership feels it last but hardest: spend on AI tools rises, and nobody can show the board what it changed, what it broke or who approved it. An AI-native process is how you get those answers without slowing teams down.</p>'''))

BLOCKS = [('A rulebook loaded before any code', 'Stack, folder structure, architecture, naming, quality gates and hard bans, written once per project and loaded in every AI session, with frontend and backend rules only where they apply.'),
          ('Specs from a template', 'Every change starts as a short written spec: scope, acceptance criteria, the services it touches, any data changes. It is the input the AI works from and the yardstick it is checked against.'),
          ('Check, scope and plan before the build', 'The AI checks what already exists, writes the scope with its assumptions and breaks the work into ordered tasks. A person approves the tasks before any code is written.'),
          ('Test-first coding', 'Tests are written from the acceptance criteria before the code, then the AI writes the minimum code that passes them.'),
          ('Checks that block, not suggest', 'Hooks run lint and type checks on every edit, and the full project check runs before the AI may finish. Errors go straight back to the AI.'),
          ('People at the risky steps', 'A person approves the tasks, tests the feature in the browser, tries to break it and signs off the finished work. Only an explicit approval opens a gate: &ldquo;okay&rdquo; or &ldquo;fine&rdquo; is not enough. Nothing merges automatically, and the release is a developer&rsquo;s decision.'),
          ('Security scans that fail closed', 'Secret, dependency and code scans at every commit and gate. If a scanner cannot run, the commit is blocked.'),
          ('A written trail', 'Scope, tasks, the approval log and test cases are written as the work happens, so managers and clients can follow progress without opening the code.')]
blocks = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in BLOCKS)
S.append(('building-blocks', 'The building blocks', f'''<p>Different teams name the stages differently, but an AI-native delivery process usually has these parts. Each one either gives the AI better input or makes its output cheaper to trust.</p>
<ol class="ar-steps">{blocks}</ol>
<p>Rigor scales with the change: a new system runs every step and a routine bug fix a lighter loop. Security scans run every time. What a faster lane skips is logged, not hidden.</p>
<p>In the Upcore AI Engineering Kit these parts run as 11 steps with four human gates, each opened only by the exact word &ldquo;approved&rdquo;, with your rulebook loaded before any code and security scans that fail closed. <a class="link" href="{AINE}#pipeline">See the 11 steps we run</a></p>'''))

S.append(('roles', 'How the roles change', '''<p>AI-native engineering does not remove engineers. It changes where their time goes.</p>
<ul class="ar-list"><li><b>Engineers</b> spend less time typing routine code and more time approving scope and tasks, testing in the browser, trying to break features and deciding releases.</li>
<li><b>Architects</b> own the rulebook. Their decisions are written down once and loaded in every AI session, instead of being re-explained in review comments.</li>
<li><b>Engineering managers</b> manage flow: where work waits at a gate, which checks fail most and what each lighter lane skips.</li>
<li><b>Leadership</b> gets a view it has rarely had: what shipped, who approved each step and what was caught before merge.</li></ul>'''))

S.append(('measures', 'What to measure', '''<p>Measure the team, not the individual, and compare against your own baseline before any change.</p>
<ul class="ar-list"><li><b>Time per feature</b> from spec to release.</li>
<li><b>Review time</b> per change, and how much of it senior engineers carry.</li>
<li><b>Human minutes at gates</b>, and how they fall as the rulebook matures.</li>
<li><b>Issues caught before merge</b>, and what kind.</li>
<li><b>Change failure rate</b> and time to restore, as in the familiar DORA measures.</li>
<li><b>Rule deviations</b>: how often changes break an architecture rule, and what was decided.</li>
<li><b>Cost per change</b>, including AI tool and token spend.</li></ul>
<p>Lines of code and prompts per developer are poor measures. They reward volume, and volume is the one thing AI already provides.</p>'''))

S.append(('mistakes', 'Common mistakes', '''<ul class="ar-list"><li><b>Buying tools and changing nothing else.</b> Output rises, review queues grow and quality becomes a matter of luck.</li>
<li><b>Letting the AI decide.</b> Libraries, patterns and session strategies chosen without anyone approving them, and approvals that accept &ldquo;okay&rdquo; instead of an explicit decision.</li>
<li><b>Rules that live in people&rsquo;s heads.</b> If an architecture decision is not written down, no check can enforce it.</li>
<li><b>No record of decisions.</b> When something breaks, nobody can say which change caused it or who approved it.</li>
<li><b>Rolling out everywhere at once.</b> One team and one service first; the lessons transfer.</li></ul>'''))

S.append(('start', 'How to start', f'''<ol class="ar-list ar-list--num"><li><b>Pick one team</b> with a real backlog, not a demo project.</li>
<li><b>Write down the rules</b> that matter most: a handful of architecture decisions, API conventions and the schema.</li>
<li><b>Put people at the risky steps:</b> approve tasks before code, test in the browser and review before anything ships.</li>
<li><b>Agree on the measures</b> and capture today&rsquo;s baseline.</li>
<li><b>Run real features through it</b>, then add lighter lanes for routine work only where the evidence supports it.</li></ol>
<p>That is the shape of the pilot we run with clients: one team, real features from your backlog, measured on time per feature, human minutes at gates and issues caught before merge. <a class="link" href="{AINE}#engagement">How a pilot works</a></p>'''))

FAQ = [('Is AI-native engineering the same as vibe coding?', 'No. Vibe coding usually means prompting until something works and shipping it with little review. AI-native engineering is the opposite discipline: specs, a written rulebook, checks that block, human approval gates and a record of every decision.'),
       ('Do we need new tools?', 'Usually not many. You need an AI coding agent that can load project rules and run checks, your repository, and scanners for secrets, dependencies and code. What changes is the process around them.'),
       ('Will it replace our engineers?', 'It changes their work rather than removing it. Routine code is drafted by AI; engineers write specs, approve the work at each gate and decide what ships.'),
       ('How long does it take to adopt?', 'A first team can usually run a pilot within weeks. Wider rollout depends on how many teams and repositories you have and how quickly the checks earn trust on your own codebase.'),
       ('How is it governed?', f'Through the process itself: rules are written down, checks block on every change, people approve at set gates and every step is logged with who decided. For governance of AI use beyond engineering, see <a class="link" href="{C.URL["gov"]}">AI Governance</a>.')]

trail = [(C.URL['home'], 'Home'), (C.URL['insights'], 'Insights'), (None, 'What is AI-native engineering?')]
aside = f'<div class="ar-aside-cta"><p class="h-col">Put it into practice</p><p>See the 11 steps we run, and how a pilot works.</p><a class="link" href="{AINE}">AI-Native Engineering</a></div>'
hero, body, mins = A.page(trail, 'Guide', 'What is <span class="hl">AI-native engineering?</span>',
                          'A plain-English guide for CTOs and engineering leaders: what it is, how it differs from giving developers AI assistants, what changes for your teams and how to start.',
                          S, meta_line=A.byline(AUTHOR, PUBLISHED, UPDATED), aside=aside)
faq = K.faq(FAQ, 'Common questions.')
final = K.final('Ready to try it <span class="hl">on one team?</span>',
                'Book a 45-minute discovery call. We&rsquo;ll review your delivery process and outline a pilot on one team, whether or not we work together.',
                f'Or read <a href="{C.URL["cmp-tools"]}">AI-native engineering vs AI coding tools <span aria-hidden="true">&rarr;</span></a>')
page = '\n'.join([hero, body, faq, final])
ld = C.graph('guide-aine', A.ld_article('guide-aine', 'What is AI-native engineering?', 'A plain-English guide to AI-native engineering: definition, how it differs from AI-assisted coding, the building blocks, roles, measures and how to start.', mins, FAQ,
                                        published=PUBLISHED, modified=UPDATED, author=AUTHOR), crumb='What is AI-native engineering?', parents=[('Insights', C.FINAL_URL['insights'])])
print('guide', C.write('learn/what-is-ai-native-engineering.html', 'guide-aine', 'What Is AI-Native Engineering? A Guide for CTOs | Upcore',
      'AI-native engineering explained: how it differs from AI-assisted coding, the parts of a governed AI delivery process, what to measure and how to start.',
      page, active='insights', ld=ld, group='guide', spine=False, main_cls='is-calm',
      article={'published': PUBLISHED, 'modified': UPDATED, 'author': AU.PEOPLE[AUTHOR]['name']}))
