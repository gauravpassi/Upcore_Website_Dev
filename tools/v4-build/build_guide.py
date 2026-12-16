"""/learn/what-is-ai-native-engineering (2026-10-07): the category guide. Definition, AI-assisted vs
AI-native, why it matters, the building blocks, how roles change, what to measure, common mistakes,
how to start, FAQ. Educational and vendor-neutral in tone; links into /ai-native-engineering.
2026-12-04: building blocks, measures and advice aligned with the Upcore AI Engineering Kit (no auto-merge, no feature flags).
2026-12-04 (backlog R01, first pass): byline (Saswata Sengupta, linked to /about#saswata-sengupta), visible Published and
Updated dates, the DORA 2024 figure with its correlation caveat beside Veracode 2025. Two statistics, both already
cited on /ai-native-engineering.
2026-12-16 (backlog R01, expansion, content pipeline): stage-by-stage framework table, worked example, "Our take", failure
modes, links down to the published cluster A spokes, agentic-engineering FAQ. The DORA 2024 "7.2% per 25% rise in AI adoption"
figure was removed: it is not on the cited dora.dev page and the report PDF could not be read on the day, so it is replaced by
what that page does say. Veracode 2025 re-checked against its press release. Disclosure line added (reviewed: false).
Run from the repo root: python tools/v4-build/build_guide.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import chrome as C
import calm as K
import article as A
import authors as AU

AUTHOR, PUBLISHED, UPDATED = 'saswata-sengupta', '2026-10-07', '2026-12-16'  # first in git 2026-10-07; R01 refresh 2026-12-16
VERACODE = 'https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/'
DORA = 'https://dora.dev/research/2024/dora-report/'
DORA25 = 'https://dora.dev/research/2025/dora-report/'
RISK = '/learn/risk-based-merge-ai-pull-requests'
REVIEW = '/learn/how-to-review-ai-generated-code'
BOTTLENECK = '/learn/ai-code-review-bottleneck'

AINE = C.URL['aine']
DEF = A.callout('Short answer','<p><b>AI-native engineering</b> is a way of building software in which AI agents do most of the routine design, coding and testing work inside a delivery process designed for them. That process has written specs, architecture rules the machine can check, checks that run on every change and block on errors, people who approve the risky steps and a record of every decision. People set the rules, approve the work at set gates and decide what ships.</p>')

S = []
S.append(('definition', 'What is AI-native engineering? The short answer', f'''{DEF}
<p>Most teams now use AI to write code. Far fewer have changed how software gets specified, reviewed and released to match. AI-native engineering is that second step. The question stops being &ldquo;how do we help each developer type faster?&rdquo; and becomes &ldquo;how do we run delivery when much of the first draft is written by a machine?&rdquo;</p>
<p>It is not a single tool. It is a process with a few parts, and each part makes AI-written work easier to trust: clearer inputs, explicit rules, automated checks, people at the risky steps and a written trail of what was decided and why.</p>'''))

S.append(('vs-assisted', 'AI-assisted versus AI-native', f'''<p>The difference is where the change happens. AI-assisted engineering adds tools to an unchanged process. AI-native engineering redesigns the process around what the tools do well and the mistakes they tend to make.</p>
{A.table(['Question', 'AI-assisted', 'AI-native'], [
    ('Unit of work', 'A prompt in a developer&rsquo;s editor', 'A written spec with acceptance criteria'),
    ('Architecture rules', 'In senior engineers&rsquo; heads', 'In a rulebook the AI loads before any code'),
    ('Review', 'People read every AI-written line', 'Checks run on every edit; people approve at set gates'),
    ('Who decides', 'Whoever reviews the pull request', 'The AI proposes; a person approves each risky step'),
    ('Record', 'Pull-request comments', 'A log of every step: who, what, when')], 'AI-assisted and AI-native engineering compared', us=2)}
<p>Neither is wrong. AI assistants are often the right first step. The trouble starts when output rises but the process around it stays the same: review queues grow, architecture drifts and nobody can say what changed or why.</p>'''))

S.append(('why-now', 'Why it matters now', f'''<p>When AI writes the first draft, the bottleneck moves. Writing code gets cheaper; reading, checking and trusting it does not. Senior engineers end up reviewing more code they did not write, often without the context of why it was written that way.</p>
<p>Quality is the other pressure. In its <a href="{VERACODE}">2025 GenAI Code Security Report</a> (July 2025), Veracode tested more than 100 large language models on 80 coding tasks. In 45% of all test cases the models introduced a vulnerability from the OWASP Top 10. Scanners built for human-written code were not designed for the mistakes models make, such as importing packages that do not exist or quietly inverting a permission check.</p>
<p>Delivery data points the same way. Google&rsquo;s DORA team reports in its <a href="{DORA}">2024 research</a> that AI adoption improves individual productivity, flow and job satisfaction but also hurts software delivery stability and throughput. Its <a href="{DORA25}">2025 State of AI-assisted Software Development report</a> frames AI as an amplifier of whatever strengths and weaknesses an organization already has. If your review and release process is shaky, more AI output makes it shakier.</p>
<p>Leadership feels it last but hardest: spend on AI tools rises, and nobody can show the board what it changed, what it broke or who approved it. An AI-native process is how you get those answers without slowing teams down.</p>'''))

STAGES = [('Rulebook', 'Your stack, folder structure, naming, quality gates and hard bans, written once per project', 'Loaded in every AI session before any code; frontend and backend rules load only where they apply', 'Architect owns it. Evidence: the rulebook file, in the repository'),
          ('Scope and plan', 'A short spec: scope, acceptance criteria, services touched, data changes', 'The AI checks what already exists, writes its assumptions and breaks the work into ordered tasks', 'Engineer. Evidence: the written scope and task list'),
          ('Task approval (human gate)', 'The scope and the task list', 'A person approves before any code is written; only the exact word &ldquo;approved&rdquo; opens the gate', 'Approver. Evidence: an approval-log entry with who and when'),
          ('Test-first build', 'The acceptance criteria', 'Tests first, then the minimum code that passes. Lint and type checks run on every edit and block on errors', 'The AI writes, the hooks enforce. Evidence: the test-case register'),
          ('Security scans', 'Every commit and every gate', 'Secret, dependency and code scans. If a scanner cannot run, the commit is blocked (fail closed)', 'Pipeline, with a person reading failures. Evidence: scan results per commit'),
          ('Human testing and break attempt (two human gates)', 'The finished feature', 'A person tests it in the browser; a reviewer then tries to break it before sign-off', 'Tester and reviewer. Evidence: two gate sign-offs'),
          ('Final check and release', 'The reviewed change', 'A code scan, then final sign-off. Nothing merges automatically; the release is a developer&rsquo;s decision', 'Approver, then the developer. Evidence: the sign-off and release record'),
          ('Written trail', 'Everything above', 'Scope, tasks, approval log and test cases are written as the work happens, not reconstructed later', 'Managers and clients can read it. Evidence: the trail itself')]
stage_table = A.table(['Stage', 'Input', 'Check', 'Owner and evidence'], STAGES, 'The stages of an AI-native engineering framework')
S.append(('building-blocks', 'The AI-native engineering framework, stage by stage', f'''<p>An AI-native engineering framework has eight parts. Teams name them differently, but each one either gives the AI better input or makes its output cheaper to trust. The table shows what goes in, what checks it, who owns it and what proves it happened.</p>
{stage_table}
<p>Rigor scales with the change. A new system runs every stage; a routine bug fix runs a lighter loop. Security scans run every time, and whatever a faster lane skips is logged, not hidden.</p>
<p>In the Upcore AI Engineering Kit these parts run as 11 steps with four human gates, each opened only by the exact word &ldquo;approved&rdquo;, with your rulebook loaded before any code and security scans that fail closed. <a class="link" href="{AINE}#pipeline">See the 11 steps we run</a></p>'''))

S.append(('roles', 'The AI-native operating model: how the roles change', '''<p>AI-native engineering does not remove engineers. It changes where their time goes.</p>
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

S.append(('example', 'A worked example: where the review hours go', f'''<p>Review time is the number most teams only notice after it hurts. Here is the arithmetic with illustrative numbers; swap in your own.</p>
<p>Picture a 40-person engineering team that merges 120 pull requests a week, and an average review takes 20 minutes. That is 120 &times; 20 = 2,400 minutes, or 40 review hours a week. Now AI assistants lift output by half, to 180 pull requests. Review grows to 60 hours a week, and the extra 20 land mostly on the three or four seniors who already carry the load. (Illustrative figures, not a benchmark.)</p>
<p>The tools did not create that problem; leaving the process alone did. If a rulebook and blocking checks catch the routine problems before a person looks, reviewers spend their 20 minutes on design and risk instead of style and missing tests. For the full capacity math, see <a class="link" href="{BOTTLENECK}">why AI made code review your bottleneck</a>.</p>'''))

TAKE = A.callout('Our take', '<p>Do not start with a tool. Start with the two things that decide whether AI output is safe to ship: written architecture rules and approvals that mean something. If your rules live in senior engineers&rsquo; heads, nothing can check them, and no assistant will fix that. If your approvals are a quick &ldquo;looks fine&rdquo;, you have a rubber stamp, not a gate.</p><p>AI-assisted is still the right choice for a small team, a prototype or a codebase you plan to throw away. AI-native earns its overhead when several people ship to production and someone has to answer for what went out.</p>')
S.append(('our-take', 'Our take on where to start', TAKE))

S.append(('mistakes', 'Common mistakes', '''<ul class="ar-list"><li><b>Buying tools and changing nothing else.</b> Output rises, review queues grow and quality becomes a matter of luck.</li>
<li><b>Letting the AI decide.</b> Libraries, patterns and session strategies chosen without anyone approving them, and approvals that accept &ldquo;okay&rdquo; instead of an explicit decision.</li>
<li><b>Rules that live in people&rsquo;s heads.</b> If an architecture decision is not written down, no check can enforce it.</li>
<li><b>No record of decisions.</b> When something breaks, nobody can say which change caused it or who approved it.</li>
<li><b>Gates that turn into rubber stamps.</b> If approvers click through in seconds, the gate is theatre. Watch how long approvals take and how often a gate sends work back.</li>
<li><b>A rulebook that goes stale.</b> Rules nobody updates drift from the codebase, and the AI follows the old rules faithfully.</li>
<li><b>Rolling out everywhere at once.</b> One team and one service first; the lessons transfer.</li></ul>'''))

S.append(('start', 'How to start', f'''<ol class="ar-list ar-list--num"><li><b>Pick one team</b> with a real backlog, not a demo project.</li>
<li><b>Write down the rules</b> that matter most: a handful of architecture decisions, API conventions and the schema.</li>
<li><b>Put people at the risky steps:</b> approve tasks before code, test in the browser and review before anything ships.</li>
<li><b>Agree on the measures</b> and capture today&rsquo;s baseline.</li>
<li><b>Run real features through it</b>, then add lighter lanes for routine work only where the evidence supports it.</li></ol>
<p>That is the shape of the pilot we run with clients: one team, real features from your backlog, measured on time per feature, human minutes at gates and issues caught before merge. <a class="link" href="{AINE}#engagement">How a pilot works</a></p>'''))

S.append(('go-deeper', 'Go deeper', f'''<p>Each of these guides takes one part of the framework further:</p>
<ul class="ar-list"><li><a class="link" href="{RISK}">Risk-scored merging</a>: when an AI-written pull request can merge without a human, and when it cannot.</li>
<li><a class="link" href="{REVIEW}">How to review AI-generated pull requests</a>: a risk-tiered checklist for the reviewer.</li>
<li><a class="link" href="{BOTTLENECK}">Why AI made code review your bottleneck</a>: the capacity math and five fixes.</li></ul>'''))

FAQ = [('Is AI-native engineering the same as vibe coding?', 'No. Vibe coding usually means prompting until something works and shipping it with little review. AI-native engineering is the opposite discipline: specs, a written rulebook, checks that block, human approval gates and a record of every decision.'),
       ('What is the difference between AI-native and agentic engineering?', 'Agentic engineering describes how the work gets done: AI agents plan and carry out multi-step tasks on their own. AI-native engineering describes the delivery process around that work: specs, rules, blocking checks, human gates and a record. You can run agents inside a process that has none of those, which is the risky version.'),
       ('Is AI-native engineering the same as using AI coding assistants?', 'No. Assistants are tools; AI-native engineering is a change to the process they sit in. A team can use assistants with the old process unchanged, which is AI-assisted engineering. AI-native means specs, rules, checks and approvals were redesigned for work that a machine drafts first.'),
       ('Do we need new tools?', 'Usually not many. You need an AI coding agent that can load project rules and run checks, your repository, and scanners for secrets, dependencies and code. What changes is the process around them.'),
       ('Will it replace our engineers?', 'It changes their work rather than removing it. Routine code is drafted by AI; engineers write specs, approve the work at each gate and decide what ships.'),
       ('How long does it take to adopt?', 'A first team can usually run a pilot within weeks. Wider rollout depends on how many teams and repositories you have and how quickly the checks earn trust on your own codebase.'),
       ('How is it governed?', f'Through the process itself: rules are written down, checks block on every change, people approve at set gates and every step is logged with who decided. For governance of AI use beyond engineering, see <a class="link" href="{C.URL["gov"]}">AI Governance</a>.')]

trail = [(C.URL['home'], 'Home'), (C.URL['insights'], 'Insights'), (None, 'What is AI-native engineering?')]
aside = f'<div class="ar-aside-cta"><p class="h-col">Put it into practice</p><p>See the 11 steps we run, and how a pilot works.</p><a class="link" href="{AINE}">AI-Native Engineering</a></div>'
hero, body, mins = A.page(trail, 'Guide', 'What is <span class="hl">AI-native engineering?</span>',
                          'A plain-English guide for CTOs and engineering leaders: what it is, how it differs from giving developers AI assistants, what changes for your teams and how to start.',
                          S, meta_line=A.byline(AUTHOR, PUBLISHED, UPDATED) + '<span class="ar-note">Drafted with AI assistance.</span>', aside=aside)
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
