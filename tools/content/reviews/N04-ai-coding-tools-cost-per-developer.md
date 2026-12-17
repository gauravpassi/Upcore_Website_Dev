# N04: AI coding tools cost per developer (cluster B)

**Status: published 2026-12-17 on a person's `approve N04` in chat.** It was first held for this reason:
- **Gate 7 failed:** `deploy.py production` lists `0a89523` (quiz layout-shift fix and a correction in the risk-based merge guide), which is not an `[automated]` pipeline commit. Gates 1-6 and 8 passed.
- **Evidence it is already live:** on 2026-12-17 the live copies of `lp/lead-magnet-engine.js`, both quiz landing pages and both 15 December guides were byte-identical (ignoring line endings) to that commit. It looks deployed by hand without an entry in `deploys.log`. The run did not override the gate on that basis. A person can clear it.

- Preview (Vercel Authentication): https://upcore-website-opzdhjw0l-gauravpassis-projects.vercel.app/learn/ai-coding-tools-cost-per-developer
- Branch: `content/ai-coding-tools-cost-per-developer` (also on the dev remote)
- Title: AI Coding Tools Cost per Developer: 2026 Model | Upcore (55)
- Meta: 152 characters. Primary keyword: AI coding tools cost per developer. About 1,800 words.
- Author: Saswata Sengupta. Reviewer: none (`reviewed: false`).

## Why this item
Trend check: GitHub deprecated five Copilot models on December 14, 2026 (https://github.blog/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/) and Cursor is now Grok Build (https://cursor.com/blog). N04 (queue 7) was taken over N06 (queue 6).

## What top results miss (headings scanned: Jellyfish, DX, CloudZero, LevelFour)
- Review time as a cost line in the per-developer model, with a worksheet.
- Current December 2026 plan shapes (Grok Build seats, Copilot flex allotment, deprecated models).
- Cost per merged change paired with quality signals.

## Fact-check (fetched 2026-12-17)
- Copilot plans and credits: Business $19 / 1,900, Enterprise $39 / 3,900 (docs.github.com plans). Pooled, no carry-over, additional usage on by default (org billing doc). 1 credit = $0.01. Usage billing from June 1, 2026, completions not billed (GitHub blog). Flex allotment (individual billing doc).
- Claude: Team $20/$100 annual, $25/$125 monthly, 2-150; Enterprise $20 seat + API usage, 20 minimum (claude.com/pricing). $13 per active day, $150-250 per month, under $30 for 90% (code.claude.com/docs/en/costs, undated page).
- Grok Build: seats $30/$100/$200 (grok.com/pricing, docs.grok.com), weekly pool, third-party from prepaid credit, $0.25/M Teams/Enterprise token rate, legacy plans.
- ChatGPT Business: $20 annual / $25 monthly, 2+ users (learn.chatgpt.com/docs/pricing).
- Gartner, June 24, 2026: AI coding costs overtake the average developer's salary by 2028; recommendations (press release).
- Upcore: AI spend by team and user with burn-rate alerts and forecasts (/ai-engineering-governance).
- Illustrative: all usage, review hours, $75 rate, 20/15/5 team, 600 merged PRs. Arithmetic: $4,730 tools, $7,875 review, $12,605 total, $315 per developer, $151,260 a year, $21 per change.

## SEO and humanize passes
- Answer-first short answer and section openings; question H2; pricing table, worksheet table, numbered controls, review steps; December 2026 section; secondary keywords in H2/H3/FAQ.
- Voice pass removed filler; practitioner layer added "Where this goes wrong", "Our take" and the 40-developer hypothetical.
- Original asset: per-developer cost worksheet, three profiles, eight controls.

## Wiring
Related links from the review-bottleneck and risk-based merge guides; added to the governance page's further reading. N12, N17, N18, N27 (`link_to`) are unpublished and not linked.

## Questions for the author
- What monthly spend per engineer have we seen for agentic tools in client teams (anonymized ranges)?
- Which single control cut token spend the most?
- How do we compute cost per merged change in practice?
- What does the monthly spend review look like in the governance retainer (L5 Optimize)?

## Unsure about
- The Cursor rename date could not be confirmed on a primary page, so none is stated.
- Gartner's site blocks scripted fetches; the release was read in a browser.

## Approval checklist
Numbers traced; Upcore claims match; no keyword overlap; asset present; links resolve (validator); author set; dates set; governance CTA matches persona; practitioner voice (needs a human read); title and meta in range; 4a done; 4b done, no invented experience.
