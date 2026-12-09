# Upcore Design System V4.1 — "Enterprise Editorial"

Status: **live on dev** (2026-10-06) at `/`, `/ai-native-engineering`, `/who-we-help/*`. Supersedes `DESIGN-SYSTEM-V3.md` and the older V1/V2 docs for those pages.

> **V5 "Flow" layer (2026-10-06).** After review feedback ("too boxy, too many rounded rectangles, repetitive"), the V4 pages now load a second layer, [`css/upcore-v5.css`](../css/upcore-v5.css) + [`js/upcore-v5.js`](../js/upcore-v5.js), with components in [`tools/v4-build/flow.py`](../tools/v4-build/flow.py). Rules of the Flow layer:
> - **No boxes.** Containers have no background, border or radius; hairlines (`--hair`, ink top rules) carry structure. Radii are flattened globally (`--r-sm..--r-xl` = 4–10px). Only the primary CTA keeps its pill shape; avatars and nodes stay circular.
> - **One thread.** A cyan spine draws down the left margin with scroll (≥1360px); each section's eyebrow is a numbered stage (`01`, `02`…, a CSS counter) with a dot on the spine.
> - **No two sections share a layout.** Hero flowline (SVG pipeline with travelling tickets and a held-for-approval branch, decision log beneath), trust marquee, strike-through comparison (`.sk`), sticky scrollytelling pipeline with a big stage counter, horizontal timeline (`.tl`) + open pilot spec + pod line, proof rows with count-up numbers + crossfading pull quote (`.qc`), open framework stage (diagrams on canvas, no panels), logo streams (`.mq-row` marquees), typographic index rows with hover sweep (`.ix`), flagship line, open controls grid, sticky-side FAQ, CTA band with flowing lines.
> - **Dark bands are full-bleed** (`.band--flow`), never inset slabs, with a thin cyan seam at the top edge.
> - **Motion:** heading word-mask reveals, scroll-drawn spine, flowline tickets, marquees, count-ups, timeline draw, strike-through, quote crossfade, CTA line streams. Everything pauses off-screen, has a pause control where it loops, and is static under `prefers-reduced-motion`.
> - **Calm pages (homepage, /results):** after "information overload" feedback these drop the spine and stage numbers (`spine=False, main_cls='is-calm'` in `chrome.write`) and use the `h-`/`r-` block at the end of `upcore-v5.css`: at most 8 sections, about 120 words per section, one primary action, artifacts (the animated PR gate, mini checkpoint mockups) instead of paragraphs. New and rebuilt pages should follow the calm pattern.
> - Where this file and the Flow layer disagree about layout or containers, the Flow layer wins; tokens, type, colour and framework visuals below still apply.

Source of truth for code: [`css/upcore-v4.css`](../css/upcore-v4.css) (one shared stylesheet) and [`js/upcore-v4.js`](../js/upcore-v4.js) (one vanilla motion layer). There is no per-page `:root` block any more. Pages link both files with a `?v=N` cache-buster, which must be bumped when either changes.

## Principles
1. **White editorial canvas, deep petrol bands.** Light sections carry reading; `.band` (petrol navy `#071A26`) carries product proof, controls and the final CTA.
2. **One accent: Upcore cyan.** `--cyan #21D2ED` for fills and glows, `--cyan-ink #0A6F82` for cyan text on white (5.6:1), `--cyan-2 #7DE6F6` for cyan text on dark. No second brand colour. Amber (human approval) and violet (AI step) appear only as tiny status dots.
3. **Enterprise type.** Geist for everything, Geist Mono for labels and data. Weights 400/500/600 only. No novelty display faces.
4. **Calm scale.** Hero tops out at 70px, H2 at 40px, body 16px.
5. **Motion explains, never decorates.** Every animation shows a process (work flowing, a loop running, autonomy being earned, waiting being removed). All motion stops under `prefers-reduced-motion`, and every visual has a text alternative.
6. **Every claim traceable.** Industry stats carry source links; frameworks cite their research lineage; client results are anonymized and from the engagement record.

## Tokens (see `:root`)
| Group | Tokens |
|---|---|
| Surfaces | `--canvas #FFF`, `--paper #F6F8F9`, `--stone #EEF2F4`, `--stone-2`, `--band #071A26`, `--band-2`, `--band-3` |
| Ink | `--ink #0A1419`, `--ink-2 #34434B`, `--muted #5D6B73` (5.2:1), `--hair`, `--hair-2`, `--on-band`, `--on-band-2` |
| Accent | `--cyan`, `--cyan-2`, `--cyan-ink`, `--cyan-wash`, `--cyan-glow` |
| Markers | `--amber` (human), `--violet` (AI) |
| Radius | `--r-sm 8`, `--r-md 14`, `--r-lg 20`, `--r-pill` |
| Motion | `--ease-out cubic-bezier(.16,1,.3,1)`, durations `.18 / .4 / .8s` |

## Type scale (2026-10-09)
One family, Geist (Geist Mono for labels). Weights: 600 headings, 500 UI and labels, 400 body. **Every `font-size` on the site uses a token** from the `:root` of `css/upcore-v4.css`; the hand-built pages (quiz LPs, `/ai-operations`, `/build-your-demo`) were snapped to the same tokens. Fluid steps scale from a 390px phone to a 1440px desktop.

| Token | Phone → desktop | Line height · tracking | Use |
|---|---|---|---|
| `--fs-hero` | 44 → 84px | 1.02 · −0.045em | Page hero H1 (`.t-hero`, `.h-hero h1`, contact, booking) |
| `--fs-h1` | 36 → 60px | 1.05 · −0.04em | Article and legal titles, closing CTA band, `.t-display`, quiz LP H1 |
| `--fs-h2` | 30 → 50px | 1.08 · −0.035em | Section headings (`.h-h2`, `.t-h2`) |
| `--fs-h3` | 26 → 38px | 1.12 · −0.03em | Compact section headings (`.h-h2--sm`), article H2 |
| `--fs-h4` | 21 → 28px | 1.22 · −0.022em | Card and item titles (`.h-h3`), quotes |
| `--fs-h5` | 18 → 21px | 1.32 · −0.014em | Small titles (`.t-h3`), FAQ questions |
| `--fs-num` | 48 → 80px | 1 · −0.045em | Big result numbers |
| `--fs-lead` | 18 → 22px | 1.5 | Hero lead |
| `--fs-lg` | 17 → 18px | 1.6 | Section leads (`.h-lead`), article body |
| `--fs-md` | 16px | 1.6 | Body |
| `--fs-ui` | 15px | 1 | Buttons, text links, UI controls |
| `--fs-sm` | 14px | — | Small text, nav |
| `--fs-xs` | 13px | — | Captions, meta, breadcrumbs, hero reassurance line |
| `--fs-label` | 12px mono, +0.14em, uppercase | — | Eyebrows and labels |
| `--fs-micro` | 11px mono | — | Column labels, tags |
| `--fs-nano` | 10px | — | Only inside illustrative UI (dashboards, mock windows) |

Decorative display sizes (footer wordmark, oversized quote marks, the pipeline counter) keep their own values. **Adding CSS:** use a token, never a raw px size. The `typescale.py` helper used for the 2026-10-09 migration maps raw values to tokens: px to the nearest step; `clamp()` by its maximum.

**Hero structure** (the `type` block in `upcore-v5.css`, same on every page): breadcrumb (`--fs-xs`) → eyebrow (`--fs-label`) → H1 (`--fs-hero`, balanced, max 13ch, 16ch on single-column heroes) → lead (`--fs-lead`, `--ink-2`, max 42ch) → primary button + secondary link → reassurance line (`--fs-xs`, muted) → proof strip. The gaps scale with the viewport (eyebrow→H1 16–22px, H1→lead 20–30px, lead→actions 28–40px). Split heroes give the copy 1.1fr against 0.9fr for the visual. Hero leads stay at 25–33 words. Article and legal titles are long, so `h-hero--article` uses `--fs-h1` instead.

## Components
Chrome: `.progress` (scroll bar), `.annc`, `.nav` (+ `.drop` mega-menu, mobile `.menu-open`), `.foot`, `.mcta` (sticky mobile CTA, leaves room for the chat bubble).

**Navigation island (2026-10-07, calmer 2026-10-08). Desktop (≥1101px):** `.nav` is a near-opaque dark floating pill (`data-island`; no backdrop blur, which made scrolling heavy) that floats over the hero. At the top of a page it shows the full menu; after a deliberate scroll down (90px, or 140px back up to expand) it morphs into a compact pill with the logo, a reading-progress ring (`.nav-ring`), "Menu" and the CTA. It never shows section names. Scrolling up, hovering, focusing or clicking the pill expands it again; dropdowns grow out of it in the same dark style. **Below 1101px (phones and tablets)** it is a fixed-size floating pill, logo and menu button, that never changes size while scrolling, so the page can't jump. The menu button grows the island into a dark sheet from the button's corner (`clip-path` circle, page dimmed behind, chat launcher hidden): "On this page" chips for the page's titled sections (`.nav-here`, built by the script; current section highlighted; tapping one closes the sheet and scrolls there; hidden when a page has fewer than two), the menu with Solutions and Who we help expanding inline, then the page's CTA and Contact / Security / Email links (`.nav-sheet-foot`). `chrome.nav(active, cta=(href, label, slug))` sets the CTA in both the bar and the sheet for pages whose CTA isn't the booking modal (the quiz pages, /ai-operations). Scroll work runs once per frame and reads only a cached page height. CSS: the `island` block in `upcore-v5.css` (also copied into the generated `css/upcore-chrome.css`); JS: "Navigation island" in `upcore-v5.js`; markup: `chrome.nav()`. Sticky positioning needs the page's `html` overflow left visible (clip sections instead), or the island scrolls away.

**Scroll reveals (2026-10-08):** `[data-reveal]` content settles with a short fade and an 8px rise (the `smooth` block); section headings fade in like everything else instead of sliding in word by word.
Buttons: `.btn` (ink pill + cyan arrow disc), `.btn--cyan` (on dark), `.btn--sm`, `.btn-pulse`, `.link`, `.chip` (`--human`, `--ai`, `--auto`).
Sections: `.sec`, `.sec--paper`, `.sec-head` / `--split`, `.band` / `--rounded` with `.spot` (cursor spotlight) + `.grid-bg`.
Hero: `.hero` + `.hero-glow` (faded drifting cyan/blue gradient over a masked dot grid; replaced the particle canvas on 2026-10-06), `.badge` flagship pill, `[data-split]` word reveal (CSS animation on load, no observer, for fast LCP), `.hero-stage--eng` with `.run` (governed-change pipeline demo, `[data-flow]`) and `.dlog` (deviation-log mock, labelled Example view).
Content: `.rows/.row` (editorial outcome rows), `.cards/.card/.card--ink`, `.wf` (numbered workflows), `.ba` (before/after), `.stats/.stat` + `.sources`, `.path`, `.tabs/.tabpanel`, `.proc` (scroll-filled process), `.cred`, `.people`, `.ctrl` (enterprise controls grid), `.faq`, `.cta-band` + `.mesh`.
Segment hero: `.hero--split` + `.flow` (`[data-flow]` animated workflow steps).

## AI-Native Engineering components (flagship, 2026-10-06)
AI-Native Engineering is the primary offering: first item in the nav (`a.flag`), flagship tag in the Solutions menu, homepage hero, and a full-width `.flag-card` in the services grid (`.disc`).
`.vs` vibe-coding vs AI-native comparison table · `.pipe` nine-stage pipeline rail (`[data-pipe]`, fills on scroll; `.pipe--compact` on the homepage) · `.dlog` deviation log + risk pills `.risk.hi/.md/.lo` · `.pod` lean-pod cards · `.split` + `.ticks` · `.rows-label` grouped proof rows.

## Unslop pass (2026-12-04): quiet chrome, one moment
Applied sitewide per `docs/BRAND-VOICE.md` section 5 (unslop by Damir Sokolovsky, CC BY 4.0):
- **Labels** are sentence case; `text-transform:uppercase` is gone from `upcore-v4.css`, `upcore-v5.css` and `upcore-kit.css`, and their tracking is capped at .01em. Don't reintroduce uppercase tracked labels.
- **No coloured glows**: box-shadow / text-shadow / drop-shadow layers with a blur and a brand colour were removed; 0-blur focus rings and neutral shadows stay.
- **Spacing** for padding, margin and gap is on the 4px grid (1 to 2px nudges allowed).
- **Overrides** live in the `@block unslop` at the end of `upcore-v5.css` (and a small one in `upcore-kit.css`): `.hero-glow`, `.spot`, `.mesh`, `.grid-bg` and `.cta-lines` are hidden; the CTA pulse and other decorative loops are off; marquees are static rows (the duplicate set is hidden). Motion that explains stays (scroll stories, running steps, typing, data moving along a line).
- **Headlines**: `chrome.write()` drops the trailing period of any one-sentence h1 to h3 (`_headline_period`); headlines of two sentences keep theirs.
- **Signature**: `.stamp` is the "approved" stamp (mono, thin border, rotated 2 degrees, optional `<time>`), used only where a person decides: the homepage gate outcome, kit gate statuses, the approval log and the "try a gate" result.
- **AI-Native Engineering hero** is a scene: `images/hero/aine-beam-desktop|mobile(.avif|.webp)` (four glass panes straighten the light; generated with ChatGPT from the prompts kept in the 2026-12-04 session), section background `#01121C` to match the image edges, the live run rising from its floor; on phones the scene sits between the headline and the run.

## AI Engineering Kit scenes (flagship page, 2026-12-04)
`/ai-native-engineering` uses its own scene layer, `css/upcore-kit.css` + `js/upcore-kit.js`, in the kit deck's language: petrol-navy "night" sections alternating with white, paper and one cyan band; mono labels; the `WAS → NOW` chip (`.kit-wn`); tiny semantic dots only (violet `--k-ai` = AI step, amber = human gate, cyan = automated, white = you). Scenes are product visuals (run sheet, terminal, 3D layer stack, rules tree, scanner rows, Drive folder), not card grids.
- **Hero (2026-12-04):** copy over the glass-pane image; the four panes are labelled as the four human gates (04, 08, 09, 10) and stamped "approved" in turn by CSS (`.kit-panes` is sized like the img under `object-fit: cover`, so labels stay on their pane); a four-item spec strip (`.kit-hero-spec`: where it runs, who decides, what you keep, certified) closes the first screen.
- **The 11 steps (2026-12-04):** a run sheet on paper (`.kit-sheet`), never pinned: rows grouped by SDLC phase sit on an AI lane or a People lane; a scroll-drawn line steps across to People at every gate and stamps it (`.is-live`, `.kit-row.is-on`). Paper tokens: ink `#0C2330`, muted `#526570`, teal `#08707F`, AI `#5C4DD6`, gate `#9A5A08` (all 4.9:1 or better on the sheet).
- **Motion library:** GSAP 3.13.0 + ScrollTrigger, self-hosted in `js/vendor/` since 2026-12-04 (the cdnjs release files, checked against their SRI hashes), loaded on this page only (approved 2026-12-04). Every scene derives its state from scroll or plays once on entry; looping pieces (hero sparks, flood, hooks run) pause off-screen.
- **Fallbacks:** `html.kit-off` (no GSAP or reduced motion) shows every scene finished; hero items carry `data-kit-in` with a 2.6s CSS failsafe; generic reveals use `data-kit-rv`, counters `data-kit-to`. Without motion the run sheet is drawn and stamped in full.
- **Copy rule:** facts only from the kit deck; time savings carry the "illustrative, validated in your pilot" note; lanes are labelled "Coming next".

## Logos
- **Accolades:** light-surface variants live in `images/accolades/light/` (white text recoloured to ink, brand colours kept). Use these on white; the originals are for dark surfaces.
- **Tools and integrations:** brand marks from Simple Icons (CC0 paths). Each page embeds one hidden SVG sprite containing only the icons it uses (`<symbol id="i-slug">`), referenced by `<use>`. `.logo` tiles show monochrome and reveal the brand colour on hover; `.logo--sm` is used in strips and inside dark bands. `.stack` (categorised rows) and `.tool-strip` ("Connects to") are the two layouts. Every logo wall carries the trademark disclaimer: compatibility, not partnership.

## Page build
V4 pages are generated by the Python files in [`tools/v4-build/`](../tools/v4-build/) (committed 2026-10-06, not deployed): `chrome.py` (shared head/nav/footer, URL map, tracking head, `LIVE` flag, cache-busters `V`/`CHAT_V`/`CTA_V`), `build_home.py` (homepage), `build_aine.py` (AI-Native Engineering), `build_results.py`, `build_about.py` (About), `build_security.py`, `build_contact.py`, `build_gov.py` (AI Governance), `build_bpa.py` (Business Process Automation, `/business-process-automation`), `build_fao.py` (Fractional AI Officer), `build_404.py`, `build_guide.py` + `build_compare.py` (article pages, layout in `article.py`), `build_insights.py` (the Insights hub), `build_all.py` (runs every builder), `calm.py` (shared calm-page parts: heroes, section heads, results band, FAQ, final CTA), `segments.py` + `segment_copy.py` (who-we-help pages), `v4parts.py` (trust strip, testimonials, FAQ, CTA band), `frameworks.py` (Upcore frameworks) and `tools.py` (tool logos from `si/icons.json`). Run from the repo root: `python tools/v4-build/build_home.py && python tools/v4-build/build_aine.py && python tools/v4-build/segments.py`. `LIVE = True` writes final paths with canonical/index and the GTM-only tracking head; `LIVE = False` writes noindex previews under `/preview/`. Never hand-edit the generated HTML.

**Consent banner & Cookie settings:** `.consent` (bottom-left card, Decline/Accept equal width) and the footer `.foot-link[data-consent-open]` button; script at the end of `js/upcore-v4.js`. Behaviour: [TRACKING.md §4](TRACKING.md#4-consent-consent-mode-v2).

**Copy facts used across V4 pages:** pod role "Claude Certified Architect" (every Upcore architect holds the certification); pilot duration and commercials are agreed on the discovery call; discovery calls are led by Gaurav or Saswata (no title or surname published for Saswata until confirmed).

## Upcore frameworks (custom visuals)
Built by `frameworks.py` (generator, kept outside the repo) into static HTML; animated by `js/upcore-v4.js` via a `.play` class.
| Framework | Discipline | Visual | Lineage cited on page |
|---|---|---|---|
| Automation Fit Matrix | Strategy | `.mx` 2x2, volume × rule-clarity, dots fly to position | Hayes & Wheelwright, HBR 1979 |
| Agent Control Loop | Computer science | `.lp` sense→reason→act→verify→learn ring with human gate | Kephart & Chess, IEEE Computer 2003 |
| Autonomy Ladder | Behavioural science | `.ld` L0–L4 bars; evidence meter promotes the agent | Parasuraman, Sheridan & Wickens 2000; Lee & See 2004 |
| Lead-time Compression | Operations science | `.cp` work vs waiting bars collapse to the reported result | Little, Operations Research 1961 |
| The effort principle | Consumer behaviour | `.ef` customer steps before/after + effort meter | Dixon, Freeman & Toman, HBR 2010 |
Homepage shows four as an auto-advancing tab suite (`[data-fw]`, pauses on hover, stops on click). Segment pages show one each (`.fw-single`): ecommerce → effort, operations-heavy → compression, professional services → ladder, tech → loop.

## Motion rules (post-audit)
- State class for running steps is `is-run` (never `run`; `.run` is the hero panel).
- Every looping region pauses off-screen (`.is-off`), when the tab is hidden, and via its Pause button (`.run-toggle`). Loops settle: CTA pulse twice, then rest.
- Animate `transform`/`opacity`/`clip-path` only. The spotlight moves via `translate3d`, the pipeline fill via `scaleY(--pp)`, the ladder meter via `scaleX(--ev)`.
- Framework panels are stacked in one grid cell (`.fw-stage`) so tab changes never shift the page; autoplay is off on touch and stops on focus.
- Reveal travel 14px, 0.7s, `--ease-out`. Hero items animate on load (no opacity fade) so the LCP is not delayed. The headline word reveal waits for fonts (`.fonts-ready`, 700ms cap).
- Surfaces: one dark color (`--band`) for bands, footer, announcement and flagship card. Rounded bands float with equal inset. Consecutive white sections share a hairline (no paper/grey sections).

## Accessibility & performance checklist
- Contrast: all text tokens ≥ 4.5:1 on their surface; focus ring `--focus`.
- Each animated visual has `role="img"` + `aria-label`; tabs are real `role="tab"` with arrow-key support.
- Canvas pauses off-screen and on hidden tabs; DPR capped at 2.
- Reduced motion: transitions/animations disabled, canvas hidden, all states shown final.
- Two font families, Geist and Geist Mono, self-hosted since 2026-12-04 in `fonts/` (variable woff2, latin preloaded, latin-ext fetched only for characters such as the rupee sign; `@font-face` comes from `chrome.FONTS`, `font-display: swap`). Never add a Google Fonts link back.
