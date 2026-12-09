# Directory Structure

Current as of 2026-05-08. **Update this file whenever you add a new top-level folder, a new file category, or a new asset type.**

## Site map (2026-10-07 restructure)

Live, in the menus: `/` · `/ai-native-engineering` · `/ai-engineering-governance` (AI Governance) · `/business-process-automation` (Business Process Automation) · `/fractional-ai-officer` · `/who-we-help/{tech-software,ecommerce-retail,operations-heavy,professional-services}` · `/results` · `/insights` · `/about` · `/security` · `/contact` · `/privacy` · `/terms`.
Live, off-menu: `/lp/*` (paid campaigns), `/assessment` (campaign booking page), `/build-your-demo`, `/ai-operations` (toolkit funnel), `/insights/*`, `/learn/*` (incl. the generated `/learn/what-is-ai-native-engineering`), `/compare/*` (`ai-native-engineering-vs-ai-coding-tools`, `upcore-vs-building-in-house`, legacy `ai-agents-vs-copilot-financial-services`; all listed in the `/insights` hub; `/learn` and `/compare` redirect there), `/404`.
Retired 2026-10-07 (files deleted, 301s in `vercel.json`): Forge `/sdlc-agent` and `/industries/tech-sdlc` → AI-Native Engineering; Studio `/agent-builder`, `/platform/*`, `/solutions/build-ai-agent-no-code`, `/fde-engineers` → `/business-process-automation` (on-premise → `/security`); `/solutions/consolidate-ai-tools`, `/compare/ai-workforce-vs-ai-tools` → AI Governance; `/industries/*` and `/kw/*` → the closest who-we-help page (`/industries` → `/#who-we-help`, `/kw` → `/insights`); `/pricing` → `/fractional-ai-officer#economics`; `/ai-adoption-strategy` → `/fractional-ai-officer`; `/index-v2` → `/`.
Decisions: the only public price is the Fractional AI Officer's (from $1,999/month, on its page); product names Studio, Forge, FDE and "four products" are retired; the live ad landing pages still link to some retired paths in their footers and rely on the 301s (not edited, production campaigns).

## Tree

```
upcore-website/
├── CLAUDE.md                          # Pointer to docs/ — auto-loaded by Claude Code
├── docs/                              # 📖 Source of truth (this folder)
│   ├── README.md                      # Index + working agreement
│   ├── DESIGN-SYSTEM.md               # Colors, fonts, components, do/don't
│   ├── ARCHITECTURE.md                # Stack, functions, demo pipeline, env vars
│   ├── CONVENTIONS.md                 # Naming, link rules, page-add checklists
│   ├── STRUCTURE.md                   # ← this file
│   ├── FEATURES.md                    # Feature inventory + extension guides
│   ├── TRACKING.md                    # Analytics, GTM container, consent, booking-conversion setup
│   ├── DESIGN-SYSTEM-V4.md            # V4.1 design system (home, AI-Native Engineering, who-we-help pages)
│   └── CHANGELOG.md                   # Append-only feature log
│
├── vercel.json                        # Routing, headers, function config
├── .gitignore
├── .vercelignore                      # Keeps internals off the public site: *.py, tools/, docs/, every *.md, *.sh, insights/*.txt, .github/ (docs were publicly downloadable until 2026-10-12)
├── .github/
│   └── workflows/                     # GitHub Actions (daily demo cleanup cron)
│
├── api/                               # 🔌 Vercel serverless functions
│   ├── chat.js                        # /api/chat — website assistant answers via a free-tier OpenAI-compatible model (see FEATURES.md C2)
│   ├── build-demo.js                  # /api/build-demo — demo generator pipeline
│   ├── lead-magnet-submit.js          # /api/lead-magnet-submit — score recompute + Google Sheets CRM + KV peer-benchmark (see FEATURES.md B4)
│   └── booking-intent.js              # /api/booking-intent — booking email + attribution → booking Google Sheet (see docs/TRACKING.md §5)
│
├── chat-widget.js                     # Global vanilla-JS website assistant (AI answers, FAQ fallback, talk-to-a-person) + booking modal (every page except the quiz LPs)
├── cta-tracking.js                    # [data-gtm-cta] clicks → cta_click (gtag or dataLayer) + first-touch attribution capture (loaded on every page)
│
├── css/upcore-v4.css                  # V4.1 shared stylesheet: tokens, type, nav, framework visuals (V4 pages only)
├── css/upcore-v5.css                  # V5 "Flow" layer loaded after it: de-boxed layouts, spine, flow components
├── images/hero/                       # Scene images for heroes (AVIF + WebP, desktop and mobile crops); aine-beam-* on /ai-native-engineering
├── api/_lib/                          # Ari's retrieval (retrieve.js), guardrails (guard.js) and GENERATED rag-index.json (build_rag.py); underscore = not a route
├── tools/chat-eval/                   # Ari's 40-question test set and runner (not deployed: tools/ is in .vercelignore)
├── fonts/                             # Geist + Geist Mono woff2 (latin, latin-ext), self-hosted; @font-face in chrome.FONTS
├── css/upcore-kit.css                 # AI Engineering Kit scenes, /ai-native-engineering only (loaded via chrome.write head_extra)
├── css/upcore-chrome.css              # GENERATED by tools/v4-build/lp_chrome.py: only the nav/footer/button/cookie-banner rules of v4+v5, for /ai-operations and /build-your-demo
├── js/
│   ├── upcore-v4.js                   # V4.1 motion, nav, tabs, frameworks, consent banner
│   ├── upcore-v5.js                   # V5 Flow motion: spine, hero flowline, word reveals, count-ups, scrollytelling, quote carousel
│   ├── upcore-kit.js                  # AI Engineering Kit scene motion (GSAP + ScrollTrigger), /ai-native-engineering only
│   ├── vendor/                        # gsap-3.13.0.min.js + ScrollTrigger-3.13.0.min.js (self-hosted; versioned names, cached a year)
│   └── v4-analytics.js                # V4.1 engagement events (scroll, sections, tabs, FAQ, nav)
│
├── who-we-help/                       # Segment pages, calm style (generated by tools/v4-build/segments.py)
│   ├── tech-software.html
│   ├── ecommerce-retail.html
│   ├── operations-heavy.html
│   └── professional-services.html
│
├── tools/                             # Not deployed (.vercelignore)
│   ├── v4-build/                      # Python generators for every generated page + GTM container (run from repo root; build_all.py runs them all); flow.py = V5 Flow components
│   │   ├── content/                   # JSON source of the 28 library pages (insights/, learn/, compare/ financial services, privacy, terms) → build_library.py
│   │   ├── authors.py                 # Bylines: who may be named on articles (author/reviewer slugs used by content JSON)
│   │   ├── reading.py                 # "Further reading" lists on the home, service and segment pages
│   │   ├── build_sitemap.py           # Writes sitemap.xml (last step of build_all.py); sitemap-state.json holds page fingerprints
│   │   ├── build_booking.py           # /assessment + /lp/maturity-review booking pages
│   │   └── lp_chrome.py               # Site nav/footer/styles inside the <!-- @chrome --> markers of the quiz LPs, /build-your-demo and /ai-operations; writes css/upcore-chrome.css
│   ├── content/                       # Content pipeline (FEATURES D6): backlog.json, WRITER.md, PUBLISH.md, validate.py, deploy.py, reviews/
│   ├── seo/                           # legacy-redirects.json + apply_vercel_rules.py (merges SEO redirects/headers into vercel.json)
│   ├── gtm-container-upcore-v4.json   # GTM import file (see docs/TRACKING.md §3)
│   └── booking-conversions.gs         # Google Apps Script: booking intents → GA4/Ads conversions
│
├── lp/                                # 🎯 Ad-only lead-magnet landing pages — noindex, unlinked from sitemap; site chrome via tools/v4-build/lp_chrome.py
│   ├── lead-magnet-engine.js          # Shared vanilla-JS IIFE: flow control, scoring, SVG charts, jsPDF, GTM events, booking-link tier/score handoff (see FEATURES.md B4)
│   ├── governance-index.html          # Niche 1 — radar chart, CIO/CTO/VP Eng — booking CTA → /assessment (calm light theme since 2026-10-07)
│   ├── ai-maturity-index.html         # Niche 2 — maturity curve + radar, COO/CEO/CFO/CHRO — booking CTA → /lp/maturity-review
│   └── maturity-review.html           # Booking page for the Niche 2 (AI Maturity Index) funnel, generated by tools/v4-build/build_booking.py (see FEATURES.md B1, B4)
│
├── index.html                         # Homepage — generated by tools/v4-build/build_home.py (do not hand-edit)
├── about.html                         # About, V4 calm page generated by tools/v4-build/build_about.py
├── ai-engineering-governance.html     # AI Governance, generated by tools/v4-build/build_gov.py
├── forward-deployed-engineer.html     # Fractional FDE (fifth solution), generated by tools/v4-build/build_fde.py (/fde, /fractional-fde, /fde-engineers redirect here)
├── fractional-ai-officer.html         # Fractional AI Officer, generated by tools/v4-build/build_fao.py (301 from /ai-adoption-strategy and /pricing; #economics holds the only public price)
├── 404.html                           # Branded not-found page, generated by tools/v4-build/build_404.py
├── ai-operations.html                 # $3 AI Operations Toolkit sales page with Razorpay checkout (hand-maintained body; chrome via tools/v4-build/lp_chrome.py). No nav slotactional-ai-officer
├── platform.html                      # Business Process Automation, generated by tools/v4-build/build_bpa.py
├── build-your-demo.html               # Interactive UI → POSTs to /api/build-demo (hand-maintained body; chrome via tools/v4-build/lp_chrome.py)
├── ai-native-engineering.html         # FLAGSHIP — AI-Native Engineering, V4.1, generated by tools/v4-build/build_aine.py
├── results.html                       # Ten brief case studies + testimonials, generated by tools/v4-build/build_results.py from tools/v4-build/cases.py
├── assessment.html                    # AI Governance Review booking page (FormSubmit form + calendar), generated by tools/v4-build/build_booking.py
├── privacy.html, terms.html           # Legal pages, generated by tools/v4-build/build_library.py from content/privacy.json, content/terms.json
├── security.html                      # Security & Trust Center, generated by tools/v4-build/build_security.py
├── insights/index.html                # Insights hub (generated by tools/v4-build/build_insights.py; lists insights/, learn/ and compare/)
├── learn/what-is-ai-native-engineering.html  # Category guide, generated by tools/v4-build/build_guide.py
├── learn/*.html                      # 11 more guides, generated by tools/v4-build/build_library.py from content/learn__*.json
├── compare/ai-agents-vs-copilot-financial-services.html  # generated by build_library.py
├── compare/ai-native-engineering-vs-ai-coding-tools.html, compare/upcore-vs-building-in-house.html  # generated by tools/v4-build/build_compare.py
├── contact.html                       # Contact (form posts to FormSubmit), generated by tools/v4-build/build_contact.py
│
├── insights/
│   ├── index.html                     # Insights/blog hub
│   ├── ARTICLES-REFERENCE.md          # Editorial metadata (NOT part of source-of-truth set)
│   ├── BATCH-1-SUMMARY.txt            # Editorial batch notes (legacy/reference only)
│   ├── BATCH-2-SUMMARY.txt
│   ├── BATCH-2-COMPLETE.txt
│   └── *.html                         # 15 articles, generated by tools/v4-build/build_library.py from content/insights__*.json
│
├── demos/                             # 🤖 Owned by demo builder + cleanup cron
│   ├── manifest.json                  # [{ slug, expires, ... }] — DO NOT hand-edit
│   ├── ecommerce-myagent-ky7o92.html  # ⚠️ stale samples — see "Anomalies"
│   └── manufacturing-myagent-w6ihwp.html
│
├── images/
│   ├── accolades/                     # Trust-strip badge SVGs (7 files)
│   │   ├── clutch.svg
│   │   ├── cmmi.svg
│   │   ├── iso27001.svg
│   │   ├── iso9001.svg
│   │   ├── nasscom.svg
│   │   ├── selectedfirms.svg
│   │   └── upwork.svg
│   ├── team/                          # Leadership headshots for /about (gaurav-passi, shrikant-maniar, shanker-dhand .jpg, 480px)
│   ├── og/upcore-v4.png               # 1200×630 social share image (V4 pages); og-default.png is a copy for older pages
│   ├── og/pages/<slug>.jpg            # per-page 1200×630 social cards, generated by tools/v4-build/build_og.mjs (2026-12-04)
│   ├── upcore-logo-ink.png            # Dark-on-light logo (V4 nav)
│   └── upcore-logo-ops-toolkit.png    # Dark-surface logo lockup (629×160, glowing white-on-navy) — see docs/DESIGN-SYSTEM-V3.md "Logo". Extracted 2026-08-21 from a base64 blob inline in ai-operations.html; use this file for any new dark-navy page/deck instead of re-embedding base64.
│
└── (root assets)
    ├── upcore-logo.svg                # Primary logo (used in nav across all pages)
    ├── upcore-logo.png                # PNG fallback
    ├── favicon.ico
    ├── favicon-32.png
    ├── favicon-192.png
    ├── favicon-512.png
    └── apple-touch-icon.png
```

## Where new things go

| What you're adding | Where it goes |
|---|---|
| New top-level marketing page | Repo root, `kebab-case.html`. Add link in `index.html` nav. |
| New audience/segment page | Add it to `tools/v4-build/segment_copy.py` + `segments.py` (generates `who-we-help/<slug>.html`), add it to the menu in `chrome.py`, `PAGES` in `build_sitemap.py` and the homepage router. The old `industries/` pages were retired on 2026-10-07. |
| New insight/blog article | Normally the content pipeline ([FEATURES.md D6](FEATURES.md), `tools/content/README.md`). By hand: a JSON file in `tools/v4-build/content/` (copy an existing one), then `python tools/v4-build/build_all.py` (page, hub and sitemap) and `python tools/content/validate.py --strict --built <file>`. See [FEATURES.md A9](FEATURES.md). |
| New V4 page or V4 copy change | Edit the generator in `tools/v4-build/` and re-run it from the repo root (one page: `python tools/v4-build/build_<page>.py`; everything, e.g. after a `chrome.py` or cache-buster change: `python tools/v4-build/build_all.py`). Shared calm parts live in `calm.py`. Never hand-edit the generated HTML. |
| New serverless function | `api/<name>.js`. Add `functions[<path>]` config block in `vercel.json`. Document in [ARCHITECTURE.md](ARCHITECTURE.md). |
| New static asset (image/icon) | `images/<category>/`. Don't dump assets in repo root unless they're the favicon set. |
| New trust-strip badge | `images/accolades/<vendor>.svg`. Update marquee on `index.html`. |
| New global JS (rare) | Repo root, like `chat-widget.js`. Push back hard before adding — there's a strong bias toward inline page scripts. |
| New design token / component | Update [DESIGN-SYSTEM.md](DESIGN-SYSTEM.md) **first**, then propagate to every page's `:root`. See [CONVENTIONS.md §5](CONVENTIONS.md#5-adding-a-new-design-token--component). |
| New env var | Add to Vercel project settings + document in [ARCHITECTURE.md §5](ARCHITECTURE.md#5-environment-variables). |
| New permanent URL change | Add a redirect in `vercel.json`; never break inbound links silently. |

## Anomalies (current technical debt)

These exist in the working tree and are worth knowing about before you "tidy them up" — verify with the user before touching:

1. *(Resolved 2026-10-07: the unused `industries/upcore-logo.*` copies were removed with the industry pages.)*
2. **`demos/ecommerce-myagent-ky7o92.html` + `demos/manufacturing-myagent-w6ihwp.html`** exist on disk while `demos/manifest.json` is `[]`. Either samples that pre-date the manifest convention, or orphans from a builder run that didn't update the manifest. Cleanup cron won't touch them (it iterates the manifest, not the directory).
3. **No `package.json`** — confirms the no-build-step architecture. If anyone ever needs to add one, that's a significant decision; document it.
4. **~9 one-off Python maintenance scripts at the repo root** (`fix_*.py`, `apply_*.py`, `propagate_design.py`) — used for past bulk find/replace edits across pages. Excluded from the live deploy via `.vercelignore` (2026-07-22, since they were previously publicly downloadable on the static site). No secrets inside them, but don't add new ones without the same exclusion in mind.

## Files explicitly excluded from the source-of-truth set

- `insights/ARTICLES-REFERENCE.md` and `insights/BATCH-*.txt` — these are *editorial* metadata for content authoring, not engineering docs. Don't move them under `docs/` and don't reference them from CLAUDE.md.
- `.claude/` — Claude Code session/worktree state. Auto-managed.
