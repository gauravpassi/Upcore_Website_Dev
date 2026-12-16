# R01 refresh: What Is AI-Native Engineering? (cluster A pillar)

**Status: HELD for review (not published).** Gates that failed or could not be met:
- **Gate 7 (hard stop):** `origin/main` carries commit `0a89523` (quiz layout-shift fix plus a correction in the risk-based merge guide). It is not an `[automated]` pipeline commit and is not on production yet (live is `9023ed3`). Shipping this article would deploy it, so the run did not push or deploy.
- **Gate 1 (could not be run as written):** the page is built by `tools/v4-build/build_guide.py`, not a content JSON, so `validate.py --strict --built` has no file to check. Full `validate.py` run: 28 files, 0 errors (unchanged). The equivalent checks were done by hand (below).

- Preview (Vercel Authentication, sign in to the gauravpassis-projects team): https://upcore-website-4lma7ls29-gauravpassis-projects.vercel.app/learn/what-is-ai-native-engineering
- Branch: `content/what-is-ai-native-engineering` (also on the dev remote)
- Title: What Is AI-Native Engineering? A Guide for CTOs | Upcore (59 chars)
- Meta: 151 characters, unchanged
- Primary keyword: what is AI-native engineering
- Words in article body: about 1,830 (was about 1,200). Short of the 2,500 in the backlog; not padded.
- Author: Saswata Sengupta. Reviewer: none. `updated` 2026-12-16. Page says "Drafted with AI assistance." with no review claim (reviewed: false equivalent).

## What changed
- Short answer relabeled and the H2 now reads "What is AI-native engineering? The short answer".
- AI-assisted vs AI-native table trimmed to 5 rows (summary, as the backlog asked).
- New "The AI-native engineering framework, stage by stage" section with a 4-column table (stage, input, check, owner and evidence). The grid CSS supports 3 value columns, so owner and evidence share one column. Original asset delivered.
- "AI-native operating model" used in the roles H2; "framework" in the stage H2.
- New worked example (40-person team, 120 to 180 PRs a week, 40 to 60 review hours; labeled illustrative).
- New "Our take" call-out; two new failure modes (rubber-stamp gates, stale rulebook).
- New "Go deeper" links to the three published cluster A spokes (N01, N02, N03). N08, N09, N13, N18, N19, N26, N40, N46 are unpublished and not linked yet.
- FAQ: added "AI-native vs agentic engineering" and "same as AI coding assistants?" (7 questions now).

## Fact-check
| Claim | Result |
|---|---|
| Veracode 2025: 45% of test cases | Confirmed on the press release (30 Jul 2025): "In 45 percent of all test cases, LLMs introduced vulnerabilities classified within the OWASP Top 10"; 80 tasks, 100+ models. Wording now matches. https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/ |
| DORA 2024: "7.2% drop in stability per 25% rise in AI adoption" | **Removed.** Not on the cited page https://dora.dev/research/2024/dora-report/ (it says AI adoption "negatively impacts software delivery stability and throughput" and raises individual productivity, flow and job satisfaction). The figure may be in the report PDF, which is over the 10 MB fetch limit; a person can confirm it there and restore it with a link to the PDF. |
| DORA 2025 | Only the qualitative statement (AI as an amplifier) from https://dora.dev/research/2025/dora-report/ is used. No figures; the full report is behind a form. |
| Stage names / "11 steps, four human gates, exact word approved, nothing merges automatically" | Checked against /ai-native-engineering (steps 01-11, gates 04, 08, 09, 10, release at 11). |
| Worked example numbers | Labeled illustrative; arithmetic 120 x 20 min = 40 h; 180 x 20 min = 60 h. |

Also fixed: the 2026-12-04 pass had cited the 7.2% figure to a page that does not contain it (see above).

## Manual checks (stand-in for validate --strict --built)
No em dashes; no banned phrases or UK spellings in the article body; all four internal link targets exist; byline, dates and disclosure present; title and meta in range.

## Questions for the author
- What should the pillar say about AI-native vs agentic engineering in one paragraph? (The FAQ answer is my wording of the distinction.)
- Which stage do clients underestimate most? (Would sharpen "Our take".)
- What has changed in the category since October 2026? No dated trend hook was added: none was verified from a primary source this run.
- Can someone read the DORA 2024 PDF and confirm or restore the stability figure?

## Approval checklist
1. every number traced to its source: done (above)
2. Upcore claims match the site: done (kit steps and gates)
3. no keyword overlap with an existing URL: refresh of the existing page
4. original asset present: yes (stage table)
5. links resolve: yes
6. author set: yes; reviewer none
7. dates set: published 2026-10-07, updated 2026-12-16
8. CTA matches persona: unchanged
9. reads like a practitioner: voice pass and "Our take" done; a person should still read it
10. title and meta within length: yes
11. keyword placement and answer-first structure: primary keyword in title, H1, H2, short answer; secondary keywords in the framework and operating-model H2s. "AI-native software development" was not placed naturally and was left out.
12. both humanize passes done, no invented experience: yes
