# N03 review: AI made code review your bottleneck

- **Preview:** https://upcore-website-7h3kqs3fp-gauravpassis-projects.vercel.app/learn/ai-code-review-bottleneck
  (protected by Vercel Authentication: open it while signed in to Vercel. The writer confirmed the deployment answers,
  with a 302 to the Vercel login, but could not view the page itself because the Vercel connector has no access to this team. The
  local build was read instead.)
- **Branch:** `content/ai-code-review-bottleneck` (also pushed to `dev` as a backup)
- **Title (58 chars):** AI Code Review Bottleneck: Capacity Math, 5 Fixes | Upcore
- **Meta (151 chars):** AI made code review the bottleneck. Work out how many senior hours your team loses to pull request review, fix it with five changes in order of effort.
- **Primary keyword:** code review bottleneck AI
- **Word count:** about 2,350 (body + FAQ, tables and code block included)
- **Author / reviewer:** saswata-sengupta / none. `ai_assisted: true`
- **Drafted:** 2026-12-15

## What the top results miss, and how this fills it

Today's results: DZone, Scrum.org, InfoWorld, GeekWire (CodeRabbit CEO), The New Stack (two pieces, one dissenting),
GetDX, CIO.com, Codacy. A mix of opinion pieces and vendor blogs selling AI review.
- Few put a number on the problem for the reader's own team. This article gives the homepage calculator's formula, three
  illustrative team sizes, a "PR volume doubles" scenario and a routine-share estimate.
- Most vendor pieces end at "add an AI reviewer". This article explains why that alone moves the queue (the theory-of-constraints
  point that The New Stack's dissenting piece makes), then gives five structural fixes in order of effort.
- Figures are cited from primary sources (Faros, DORA via Google Cloud, METR, Octoverse), not from the recycled blog numbers.
- A "what to measure" table, so a leader can tell whether a fix worked.

## Fact-check list (all checked 2026-12-15 on the primary page)

| Claim in article | Source | Checked |
|---|---|---|
| 21% more tasks, 98% more PRs merged, 91% longer PR review time, 154% larger PRs, 9% more bugs per developer; >10,000 developers, 1,255 teams; analysis as of June 2025; no significant correlation at company level | https://www.faros.ai/blog/ai-software-engineering | Verbatim on the page (blog published 2025-07-23). Correlational, which the article says |
| DORA 2025: 90% of respondents use AI at work; positive relationship with throughput; negative relationship with stability; "acceleration can expose weaknesses downstream" | https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report (Sep 24, 2025) | Verbatim on Google's announcement. The full PDF was not fetched |
| DORA: AI as an amplifier of existing strengths and weaknesses | https://dora.dev/research/2025/dora-report/ | Verbatim |
| METR: 16 developers, 246 issues, 19% longer, believed 20% faster; METR now calls the results out of date | https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ | Verbatim, including the "out of date" note (Feb 2026 update exists) |
| Octoverse 2025: 43.2M PRs merged per month on average, +23% YoY | https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/ | Verbatim (redirects to blog.github.com) |
| Required status checks must all pass before merge | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets | Checked today; code-owner approval option also on this page |
| Code owners auto-requested for review when a PR modifies their code | https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners | Checked today |
| Team auto assignment, load balance weighs outstanding reviews and aims for equal reviews over 30 days | https://docs.github.com/en/organizations/organizing-members-into-teams/managing-code-review-settings-for-your-team | Checked today |
| Calculator formula (engineers x PRs/week x minutes / 60; FTE = /40; year = x52) and default inputs (40, 4, 25 -> 66.7 h, 1.7, 3,467) | `js/upcore-v5.js` line 260 and `tools/v4-build/build_home.py` FIELDS | Matches the live widget |
| Illustrative table: 10x4x25 = 16.7 h / 0.4 / 867; 150x5x30 = 375 h / 9.4 / 19,500; doubled 40x8x25 = 133.3 h / 3.3 / 6,933; 40% routine of 66.7 = 26.7 h | Arithmetic | Recomputed; all labeled illustrative |

No pricing or product claims needing "as of" beyond the GitHub Docs features above.

**Deviation from the backlog angle:** the angle mentions a "routine share" in the calculator formula. The live homepage
widget has no routine-share input (fact-check asked to match the live widget), so the article uses the live formula and adds the routine share as a separate,
clearly illustrative step.

## Questions for the author

1. What review-load numbers did we see before pilots (hours per senior engineer per week), anonymized? One real figure would
   be far stronger than the illustrative table.
2. Which of the five fixes gives the fastest relief in practice? The FAQ currently says small pull requests; confirm or correct.
3. Where have we seen an AI reviewer make the queue worse? A short anonymized example would strengthen that section.
4. The effort estimates per fix ("this week", "a few days", "one to three weeks", "two to four weeks", "a quarter") are the writer's
   judgment, not Upcore data. Keep, adjust, or remove?
5. Is 40% a reasonable illustrative routine share, or would you rather pick a different number?

## Unsure about

- The DORA findings come from Google's announcement post, not the full PDF (which sits behind a form). The wording matches what DORA published there.
- The Faros 9% bugs figure is "bugs per developer", not per PR. The article uses that wording.
- The article (2,350 words) is a bit above the 1,500-2,500 learn range midpoint. If it needs cutting, the "Why it lands on your
  senior engineers" subsection and the METR paragraph are the first candidates.

## Wiring done

- N02 (`/learn/how-to-review-ai-generated-code`): owed contextual link added in "What to automate before a person reviews"; its
  `related` now lists this article in place of `/compare/upcore-vs-building-in-house`.
- `reading.py`: homepage Further reading now includes this article (it extends the homepage calculator), replacing
  `/compare/upcore-vs-building-in-house`. The `aine` list is unchanged.
- **Owed links skipped (targets unpublished):** N01 (risk-based merge, in review), N18 (measure AI coding impact). Add links
  from this article to them when they publish. R01 (`/learn/what-is-ai-native-engineering`, Python-built in `build_guide.py`) also
  owes a link to this article; add it on its refresh.
- Not the cluster pillar; `FEATURED` left alone.

## Approval checklist

1. [ ] Every number traced to its source
2. [ ] Upcore claims match the site (Kit: rulebook before any code, four human gates incl. scope/tasks and a code scan before sign-off, every decision logged; pilot measures time per feature, human minutes at the gates, issues caught before merge)
3. [ ] No keyword overlap with an existing URL (grep found none)
4. [ ] Original asset present (capacity formula + three illustrative team sizes + link to homepage calculator)
5. [ ] Links resolve (validator passed)
6. [ ] Author set
7. [ ] Dates set (published 2026-12-15; PUBLISH.md resets)
8. [ ] CTA matches the persona (booking, CTO/VP Eng)
9. [ ] Reads like a practitioner wrote it
10. [ ] Title and meta within length (58 / 151)
