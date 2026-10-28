# N01 review: Risk-based code review for AI pull requests

| | |
|---|---|
| Preview | https://upcore-website-12jbvwf4j-gauravpassis-projects.vercel.app/learn/risk-based-merge-ai-pull-requests (behind Vercel Authentication: log in to the gauravpassis-projects team to view) |
| Branch | `content/risk-based-merge-ai-pull-requests` (cut from `seo/foundation` for the pilot, not `origin/main`; rebased onto the fixed batch on 2026-10-28) |
| Final URL | https://www.upcoretech.com/learn/risk-based-merge-ai-pull-requests |
| Title | Risk-Based Code Review: When AI PRs Can Auto-Merge \| Upcore (59 characters) |
| Meta | Risk-based code review for AI-written pull requests: a scoring rubric, merge limits you loosen on evidence, GitHub and GitLab settings and a decision log. (154 characters) |
| Primary keyword | risk-based code review |
| Secondary keywords used | auto-merge AI pull requests, pull request risk score, can AI approve pull requests (an H3), branch protection for AI agents (an H3), merge policy |
| Length | 3,789 words in the body, 355 in the FAQ (validator count; tables are about a third of the body). Shows as a 16 min read |
| Author | Saswata Sengupta, Upcore Technologies (bylines decided 2026-10-28; no separate reviewer) |
| Drafted | 2026-10-28, AI-assisted |

## What the top results miss, and how this article fills it

Searched "risk-based code review", "auto-merge AI pull requests risk score", "merge policy for AI-generated code pull requests branch protection" and "pull request risk score rubric factors weights" on 2026-10-28. Read: Cortex's guide (Aug 2026), Pyor's tiering post on DEV, CodeRabbit Merge Risk / approval docs, Unblocked risk assessment docs, MergeShield's DEV post, Rewind's "Review is the bottleneck now" (June 2026).

- **No neutral rubric with weights exists.** Vendors keep scoring closed (CodeRabbit says users cannot change how Merge Risk is scored) and practitioner posts give tiers without numbers. This article publishes a seven-factor rubric with illustrative points, hard stops kept outside the score, routing bands and three worked examples.
- **Nobody shows the platform wiring.** Cortex and Pyor stop at CODEOWNERS and labels; none cover merge queues. This article gives two wiring patterns (a gate you own vs. a counted AI approval, with when each is better), a GitHub ruleset settings table, a CODEOWNERS table, the `merge_group` gotcha, and the GitLab equivalent.
- **"Approval is not merge" is under-explained.** As of September/October 2026, Copilot, CodeRabbit and Unblocked approvals can all count toward required approvals, so turning on an AI reviewer can silently turn on auto-merge. Only Rewind touches this; no one spells out the consequence.
- **No one covers ownership of the limit, loosening on evidence, or the decision log.** The article gives a five-step shadow-to-loosen procedure (with Rewind's 90% agreement gate as a real reference point), a tighten-on-incident rule, a 13-field decision-log schema and a weekly leadership view.

## Fact-check list

Figures (all checked against the primary page on 2026-10-28):

| Claim in the article | Source | Checked |
|---|---|---|
| Teams with high AI adoption merged 98% more PRs; PR review time rose 91%; 10,000+ developers (Faros AI, 2025). Also in the hero stats | https://www.faros.ai/blog/ai-software-engineering (report page, dated July 23, 2025) | Exact wording on page: "complete 21% more tasks and merge 98% more pull requests, but PR review time increases 91%" |
| 2025 DORA report: nearly 5,000 respondents; AI adoption positively related to throughput, still negatively related to stability; automated testing, mature version control and fast feedback loops as controls | https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report (Sept 24, 2025) | Matches the announcement text. I did not open the full PDF report |
| Veracode 2025: 100+ LLMs, 80 tasks, OWASP Top 10 vulnerability in 45% of test cases. Also in the hero stats | https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/ (July 30, 2025) | Matches the press release. The report itself is gated |
| Controlled experiment, 48 participants, risk tool improved risk awareness and review effectiveness (Empirical Software Engineering, 2024) | https://doi.org/10.1007/s10664-024-10443-x (abstract confirmed on the authors' lab page, rebels.cs.uwaterloo.ca) | Abstract only; Springer page needs cookies |
| Rewind (June 2026): 12-line index migration vs 3,000-line regenerated client; shadow mode for the first week; 90% agreement gate; bot approves but never merges; agent/bot-authored PRs need a human to merge | https://rewind.com/blog/ai-approve-pull-requests-safely/ | All checked against the post. Rewind's numbers are self-reported and "directional"; the article presents them as one company's account |

"As of October 2026" platform and product claims (each page read on 2026-10-28):

| Claim | Source |
|---|---|
| Copilot code review can approve PRs: public preview since Sept 1, 2026; off by default; counts toward required approvals when enabled; repo admins pick file paths | https://github.blog/changelog/2026-09-01-copilot-code-review-can-now-approve-pull-requests |
| CodeRabbit approvals count toward required approvals; without a limit it approves at any risk level incl. Critical; scoring not user-adjustable; withholds approval when risk is unknown | https://docs.coderabbit.ai/pr-reviews/automatic-approvals, /approval-risk-limits, /merge-risk |
| Unblocked low-risk auto-approvals count toward branch protection approvals; policy read from the default branch | https://docs.getunblocked.com/code-review/setup-and-configuration, /risk-assessment. Note: a search-result summary said the opposite (that they don't count); the live docs say they do, except "Legacy Approvals" |
| Ruleset plan availability; org-level rulesets on Enterprise | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets |
| Ruleset options: dismiss stale approvals, require Code Owner review, status-check expected source app, Required reviewers (15 teams, 0-10 approvals, org repos only), extra approval for unattributed Copilot PRs (public preview, on by default, no effect at 0 approvals) | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets |
| Merge queue availability (public org repos; private repos on Enterprise Cloud); `merge_group` event required | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue |
| Auto-merge behavior; disabled when someone without write access pushes; "Merge when ready" on queue branches | https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/automatically-merging-a-pull-request |
| CODEOWNERS read from the base branch; last match wins; give CODEOWNERS itself an owner | https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners |
| GitLab tiers: Code Owners, approval rules, approval settings, merge trains = Premium/Ultimate; auto-merge = all tiers; external status checks and MR approval policies = Ultimate; "previously scan result policies"; `[Section][2]` syntax; "Prevent editing approval rules in merge requests" (users can override by default); fail-closed default for unevaluable policies | docs.gitlab.com pages listed in `sources` |
| Stage wording (stage 6 "Risk-scored merge"), "merge limits start strict and loosen only as the pipeline proves itself on your own work", "every decision is recorded on the dashboard", Claude Certified Architect "tunes the merge limits you set and reviews high-risk deviations", pilot "one team, one service ... measured against your current process" | https://www.upcoretech.com/ai-native-engineering (read live 2026-10-28; matches `build_aine.py`) |

Not used on purpose: a widely quoted "58% of PRs merge without human review" Vercel post (the URL returns 404 today, and another search attributes the figure to a different study); the SmartBear/Cisco "200-400 lines" finding (no year on SmartBear's page); the 61% "merged automatically" figure on /ai-native-engineering (it is illustrative example data there).

Illustrative numbers (labeled as such on the page): every rubric point value, the 200/400 line bands, the 90-day incident window, the 0-20 / 21-50 / 51+ bands, the worked-example scores, "a few hundred pull requests" in the loosening rule.

## Questions for the author (Saswata; forward to whoever ran the pilots)

From the backlog item:
1. What starting merge thresholds did we use in pilots, and which factors carried the most weight? (Without an answer every number stays "illustrative".)
2. How did the auto-merged share of PRs change over a pilot, and what evidence justified loosening the limit (anonymized)? This would replace or sit beside the Rewind reference in "Setting and loosening merge limits".
3. Which change types do we never auto-merge regardless of score (auth, payments, migrations)? Compare with the hard-stop list in the article and correct it.
4. Who owns the merge limit in a client org, and how is a change to it approved and logged? The article says "usually the architect or tech lead who owns its rules"; the site says the Claude Certified Architect tunes the limits the client sets.
5. What mistake have we seen teams make when they first turned on auto-merge? One real (anonymized) mistake would strengthen "Mistakes to avoid" more than anything else.

Also:
6. Does Upcore's own stage 6 use Pattern A (own gate) or Pattern B (counted AI approval), or both depending on the client? If A, a sentence saying so would be a genuine differentiator; I did not claim it because the site doesn't say.
7. Is the decision-log schema close to what the Upcore dashboard records? If yes, we can say so; if not, which fields differ?

## Things I was unsure about

- **Length.** 3,789 body words is above WRITER.md's typical 1,500-2,500 for learn. About a third is tables (rubric, bands, two settings tables, CODEOWNERS, decision log). Candidates to cut if you want it shorter: the GitLab table (could become 4 bullets), the "Mistakes to avoid" list (partly recaps earlier sections), the third worked example.
- **Code-owner review with 0 required approvals (GitHub Pattern A).** GitHub's docs describe "Require review from Code Owners" as an independent option; I did not test a live repo with 0 required approvals plus code-owner review. Worth a 5-minute check on a scratch repo before publishing.
- **GitLab risk gate.** A pipeline job that blocks until an approval exists has to be re-run when approvals change; the article says so but doesn't say how (webhook or manual retry). Fine for a guide, but It may be worth naming the mechanism Upcore uses.
- **Wiring.** Cluster A has no JSON articles with a related list (its three pages are Python builders without one), so the article was added to `/insights/human-in-the-loop` related (cluster E, replacing the manufacturing playbook) and to the `/ai-native-engineering` Further reading list in `reading.py` (second of four). The pillar `/learn/what-is-ai-native-engineering` does not link to it; a link from its "Risk-scored merging" building block (in `build_guide.py`) would be the strongest internal link, but WRITER.md doesn't cover editing Python builders for a new article, so I left it for you to decide.
- **Link targets N02 and N09** (`link_to` in the backlog) are not published yet, so the article doesn't link to them. Add links when they go live.
- **Disclosure line.** The page says "Drafted with AI assistance. Reviewed by Saswata Sengupta before publication."; publishing only happens after Saswata approves it.

## Approval checklist

1. [ ] Every number traced to its source (table above)
2. [ ] Upcore claims match the site (only the final section; all from /ai-native-engineering)
3. [ ] No keyword overlap with an existing URL (grep of content/*.json and builders: "risk-scored merge" appears as a feature on service pages, no page targets "risk-based code review")
4. [ ] The original asset is present (rubric, hard stops, bands, worked examples, two wiring patterns, GitHub/CODEOWNERS/GitLab settings, decision-log schema)
5. [ ] Links resolve (validator: all internal links resolve; all 23 external links, every one also listed in `sources`, returned 200 on 2026-10-28)
6. [ ] Author set (saswata-sengupta)
7. [ ] Dates set (published 2026-10-28, reset at publish; updated empty)
8. [ ] The CTA matches the persona (VP Engineering/CTO; booking CTA from the library template; aside links /ai-native-engineering)
9. [ ] It reads like a practitioner wrote it
10. [ ] Title and meta within length (59 / 154)

Reply in the session: `approve N01`, `revise N01: <what to change>`, or `skip N01`.
