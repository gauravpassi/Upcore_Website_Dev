# Design System

> **Canonical source:** the `:root` block and the `<nav>` block in [`index.html`](../index.html). Every other page **must** mirror these byte-for-byte. This document records the values; if you change them, update `index.html` first, then every other page via `apply_minimax.py`, then this file.
>
> **Current design system: MiniMax white-canvas** — applied 2026-07-01. Previous system was dark charcoal; see CHANGELOG for history.

## 1. Color tokens

Every page declares the same `:root`:

```css
:root {
  /* Backgrounds — white canvas */
  --bg:     #ffffff;   /* Page background */
  --bg2:    #f7f8fa;   /* Lifted surface / secondary sections */
  --bg3:    #f2f3f5;   /* Deliberate section break */
  --card:   #ffffff;   /* Card background */
  --card2:  #f7f8fa;   /* Elevated / featured card */

  /* Brand teal — used selectively for accents */
  --teal:   #0ABFCC;
  --teal2:  #089AAA;
  --mint:   #0ABFCC;   /* alias */

  /* Status — RAG (red/amber/green) severity coding, risk/security widgets only */
  --green:  #22C55E;
  --red:    #EF4444;
  --amber:  #d97706;          /* light-background badges (e.g. rm-alert.medium) */
  --amber-bright: #fbbf24;    /* dark-background widgets (e.g. FAO Explorer "review" status) */
  --violet: #7c3aed;          /* insight/optimisation status, distinct from risk severity */

  /* Text — dark on white */
  --txt:    #0a0a0a;   /* Near-black — primary headings */
  --txt2:   #45515e;   /* Muted — body / secondary */
  --txt3:   #8e8e93;   /* Dimmer tertiary */
  --ink:    #0a0a0a;   /* Alias for --txt; NOT the button fill color (that's teal, see §4.2) */
  --ink-press: #222222;

  /* Borders — light hairline */
  --border: #e5e7eb;
  --bh:     #d1d5db;
  --glow:   rgba(0,0,0,0.04);

  /* Gradients — for accents only, not buttons */
  --grad:       linear-gradient(135deg,#0891b2,#0ABFCC);
  /* --grad-amber removed (2025-07); use --grad for teal gradient */

  /* Layout */
  --ff:    "DM Sans", sans-serif;
  --nav-h: 64px;
  --max:   1240px;
}
```

**Rules**
- Don't introduce new hex values. Use a token or extend `:root` (propagate via `apply_minimax.py`).
- Backgrounds are white-canvas — never add dark/navy backgrounds to content sections.
- Borders use solid light hairlines (`#e5e7eb`), not white-alpha. White-alpha borders are only appropriate on the dark footer.
- **Amber/violet are risk-status colors only, reintroduced 2026-07-22** for RAG (red/amber/green) severity coding in security/governance widgets (e.g. the homepage Risk Monitor and FAO Explorer) — use `--amber`/`--amber-bright`/`--violet`. Everywhere else (headings, links, general accents, buttons) still uses `--teal`/`--teal2` only — do not use amber/violet as a general branding color.
- **Footer** is always dark (`background:#0a0a0a`) — MiniMax footer-region token. Footer text uses explicit `rgba(255,255,255,…)` overrides since `--txt` is now dark.

## 2. Typography

**Rules**

1. **Hero H1**: thin weight (`300–400`) + `<strong>` for emphasis. Large, spare. No gradient text.
2. **Hero H1 `<strong>`**: `font-weight:700; color:var(--txt)` — do NOT use `color:#fff` (page bg is now white).
3. **Section H2**: weight `600–700`, `letter-spacing:-0.5px`, color `var(--txt)`.
4. **Gradient text** (`.grad-text`): **BANNED** on headings.
5. **Body**: `17px`, weight `400`, `line-height: 1.75`, color `var(--txt2)`.
6. **Eyebrows**: `10–12px`, weight `600`, `letter-spacing: 0.5px`, uppercase. Shape: **9999px pill** (not 6px sharp).
7. **Stat numbers**: weight `700–800`, color `var(--teal)`. No gradient on numbers.

**Font loading:**
- Family: **DM Sans** from Google Fonts: `family=DM+Sans:wght@300;400;500;600;700`
- Use `var(--ff)` everywhere — never raw `font-family`.

**WCAG note:** `--txt2` (`#64748B`) on `--bg` (`#070B10`) yields contrast ratio ≈ 4.52:1 — passes WCAG AA (4.5:1 threshold). If lightened, keep above 4.5:1.

## 3. Spacing & layout

- Page horizontal padding: **48px desktop, 20px mobile** (≤768px). The nav uses the same.
- Standard section padding: `100px 48px` vertical/horizontal.
- Max content width: `var(--max)` = `1240px`, centered with `margin: 0 auto`.
- Border-radius scale: **`9999px`** (badge/pill/button CTA) · `16px` (card, panel) · `8px` (nav link hover, small chip).
- Cards: `box-shadow: rgba(0,0,0,.06) 0 4px 8px` on hover (replaces teal glow). No teal border accent on standard cards.

## 4. Components

### 4.1 Nav (most sensitive — pixel-perfect across all 65 pages)

This is the canonical nav. **Do not edit one page's nav in isolation.** Propagate via script.

**Nav is dark (`#0a0a0a`)** — the logo was designed for dark backgrounds; a white nav made logo elements invisible. The dark nav also reads as more authoritative for an enterprise governance product.

```css
nav{width:100%;background:#0a0a0a;border-bottom:1px solid rgba(255,255,255,.08);padding:0 48px;height:var(--nav-h);display:flex;align-items:center;justify-content:space-between;position:sticky;top:0;z-index:99;}
.nav-logo a{display:flex;align-items:center;}
.nav-logo img{height:60px;width:auto;}
.nav-links{display:flex;align-items:center;gap:4px;list-style:none;padding:0;margin:0;}
.nav-links a{display:inline-flex;align-items:center;padding:8px 16px;border-radius:6px;font-size:14px;font-weight:500;color:rgba(255,255,255,.65);transition:color .2s,background .2s;text-decoration:none;}
.nav-links a:hover{color:#ffffff;background:rgba(255,255,255,.07);}
.nav-links a.active{color:#ffffff;font-weight:600;}
.nav-dropdown-wrap{position:relative;}
.nav-dropdown-trigger{display:flex;align-items:center;}
.nav-dropdown-caret{font-size:9px;opacity:.55;margin-left:2px;transition:transform .15s;}
.nav-dropdown-wrap:hover .nav-dropdown-caret,.nav-dropdown-wrap:focus-within .nav-dropdown-caret{transform:rotate(180deg);}
.nav-dropdown-menu{position:absolute;top:100%;left:0;min-width:250px;background:#0a0a0a;border:1px solid rgba(255,255,255,.1);border-radius:10px;padding:6px;margin-top:8px;opacity:0;visibility:hidden;transform:translateY(-6px);transition:opacity .15s,transform .15s,visibility .15s;box-shadow:0 20px 40px rgba(0,0,0,.35);}
.nav-dropdown-wrap:hover .nav-dropdown-menu,.nav-dropdown-wrap:focus-within .nav-dropdown-menu{opacity:1;visibility:visible;transform:translateY(0);}
.nav-dropdown-menu a{display:block;padding:10px 12px;border-radius:6px;font-size:13px;font-weight:600;color:rgba(255,255,255,.75);white-space:nowrap;}
.nav-dd-desc{display:block;font-size:11px;color:rgba(255,255,255,.35);font-weight:400;margin-top:2px;white-space:normal;}
.nav-more-wrap{display:none;}
@media(max-width:1240px) and (min-width:769px){.nav-item-extra{display:none;}.nav-more-wrap{display:block;}}
@media(max-width:768px){.nav-dropdown-menu{position:static;opacity:1;visibility:visible;transform:none;background:none;border:none;padding:0 0 0 14px;margin-top:0;box-shadow:none;}.nav-dropdown-caret{display:none;}}
.nav-cta{display:inline-flex;align-items:center;gap:8px;background:#ffffff;color:#0a0a0a;font-size:14px;font-weight:600;padding:10px 22px;border-radius:9999px;text-decoration:none;white-space:nowrap;transition:background .2s,transform .2s;}
.nav-cta:hover{background:#f2f2f2;transform:translateY(-1px);}
.nav-right{display:flex;align-items:center;gap:8px;}
.nav-burger{display:none;/* becomes flex ≤768px */}
/* ≤768px: .nav-links becomes a fixed hamburger drawer toggled by .nav-burger — see index.html for the full mobile block */
```

```html
<!-- Canonical nav (2026-08-06, v2) — 4 always-visible links + 4 "extra" links that collapse into a
     More dropdown between 769-1240px. All links are inline-flex + vertically centered. -->
<nav>
  <div class="nav-logo"><a href="/"><img src="/upcore-logo.png" alt="Upcore Technologies"/></a></div>
  <ul class="nav-links">
    <li><a href="/">Home</a></li>
    <li><a href="/ai-engineering-governance">AI Governance</a></li>
    <li><a href="/ai-adoption-strategy">AI Strategy</a></li>
    <li><a href="/business-process-automation">AI Agents</a></li>
    <li class="nav-item-extra"><a href="/pricing">Pricing</a></li>
    <li class="nav-item-extra"><a href="/industries">Industries</a></li>
    <li class="nav-item-extra"><a href="/insights">Resources</a></li>
    <li class="nav-item-extra"><a href="/about">About</a></li>
    <li class="nav-dropdown-wrap nav-more-wrap"><a href="#" class="nav-dropdown-trigger" onclick="return false;">More<span class="nav-dropdown-caret">&#9662;</span></a>
      <div class="nav-dropdown-menu">
        <a href="/pricing">Pricing</a>
        <a href="/industries">Industries</a>
        <a href="/insights">Resources</a>
        <a href="/about">About</a>
      </div>
    </li>
  </ul>
  <div class="nav-right">
    <a href="#book-governance" class="nav-cta">Book a Governance Review</a>
    <button class="nav-burger" aria-label="Menu">&#9776;</button>
  </div>
</nav>
```

**Responsive behavior (2026-08-06 restructure):** Home, AI Governance, AI Strategy, and AI Agents are always directly visible on desktop. The four `.nav-item-extra` links are visible on wide viewports (>1240px) and collapse into the "More" dropdown between 769–1240px (`.nav-more-wrap` flips from `display:none` to `block`). On mobile (≤768px) the hamburger drawer shows all 8 links flat and the More item stays hidden. The old "Solutions" dropdown is gone — both flagship pages are now top-level links. `#book-governance` on the nav CTA is NOT a dead anchor: `chat-widget.js` intercepts clicks on `a[href="#book-governance"]` document-wide and opens the booking modal (intentional, do not "fix").

**Active class mapping:**
| URL prefix | Active element |
|---|---|
| `/` | Home |
| `/ai-engineering-governance` | AI Governance |
| `/ai-adoption-strategy` | AI Strategy |
| `/business-process-automation`, `/sdlc-agent`, `/agent-builder`, `/fde-engineers`, `/platform/*` | AI Agents |
| `/pricing` | Pricing |
| `/industries/*` | Industries |
| `/insights/*` | Resources |
| `/about` | About |

**When editing the nav:**
1. Edit `index.html` first.
2. Propagate to all 71 nav-bearing pages (the 3 `lp/*.html` ad pages deliberately have no nav — leave them alone). No `propagate_design.py` run currently covers the dropdown component; the 2026-08-06 rollout used a one-off idempotent PowerShell bulk-replace instead (see `docs/CHANGELOG.md`).
3. Update this section if the spec changes.

### 4.2 Buttons — 3 classes

```css
/* Base — pill shape */
.btn       { font: 600 15px/1 var(--ff); padding: 12px 26px; border-radius: 9999px;
             cursor: pointer; transition: all 0.2s; display: inline-flex; align-items: center; border: none; }
/* Primary — teal pill (corrected 2026-07-22: every page's .btn-fill is teal, not black) */
.btn-fill  { background: #0ABFCC; color: #070B10; }
.btn-fill:hover  { background: #089AAA; transform: translateY(-1px); }
/* Secondary — ink outline pill */
.btn-ghost { background: transparent; color: #0a0a0a; border: 1px solid #0a0a0a; }
.btn-ghost:hover { background: rgba(0,0,0,.04); border-color: #222222; }
/* Teal accent — functionally identical to .btn-fill on most pages; a legacy alias, not a distinct style */
.btn-teal { background: var(--teal); color: #070B10; border-radius: 9999px; }
.btn-teal:hover { background: var(--teal2); transform: translateY(-1px); }
```

Usage:
- `.btn.btn-fill` — primary CTA (teal pill, `#0ABFCC` background / `#070B10` text). Used everywhere for the main action.
- `.btn.btn-ghost` — secondary action (ink outline pill).
- `.btn.btn-teal` — same teal fill as `.btn-fill`; kept for backwards compatibility on pages that already use it, don't introduce new usages.
- The nav CTA (`.nav-cta`) keeps its own scoped CSS and is NOT part of the `.btn` system.
- Every button on a page must use classes actually defined in that page's own `<style>` block — this is a static, no-build site, so CSS is per-page, not shared. A button referencing an undefined class (e.g. bare `.btn`/`.btn-fill` combos when only `.btn-primary`/`.btn-hero-primary` exist on that page) renders completely unstyled. This exact bug has recurred multiple times (`build-your-demo.html`, `agent-builder.html`) — always grep the target file's `<style>` block to confirm a class exists before using it.

### 4.3 Cards / surfaces

```css
/* Standard card */
background: var(--card);      /* #ffffff */
border: 1px solid var(--border);   /* #e5e7eb */
border-radius: 16px;
padding: 24px 28px;
transition: border-color 0.2s, box-shadow 0.2s;

/* Hover */
border-color: var(--bh);     /* #d1d5db */
box-shadow: rgba(0,0,0,.06) 0 4px 8px;
```

**Removed patterns — do not re-introduce:**
- Teal left-border accent on standard cards (`.hub-card`, `.uc-card`) — removed in MiniMax pass
- Gradient top-bar on hover (`::before` with gradient background)
- Teal glow `box-shadow`: `0 4px 28px rgba(10,191,204,0.3)` — BANNED
- Small border-radius (6–10px) on cards — use 16px
- `transform: translateY(-4px)` on card hover — too dramatic; use `-1px` max

### 4.4 Eyebrow / badge tag

```css
.badge-tag {
  display: inline-flex;
  align-items: center;
  background: rgba(10,191,204,0.1);
  border: 1px solid rgba(10,191,204,0.2);
  border-radius: 9999px;              /* pill — MiniMax style */
  padding: 4px 14px;
  font-size: 11px; font-weight: 600;
  letter-spacing: 0.5px;
  text-transform: uppercase;
  color: var(--teal);
}
```

Eyebrow/badge tags are **always pill-shaped** (`9999px`). The old sharp `6px` badges have been replaced site-wide.

### 4.5 Stat / proof row

Number: `font-size: clamp(32px,4vw,48px)`, weight `800`, color `var(--teal)`.
Label: `12–13px`, color `var(--txt3)`.
No card border around individual stats — use whitespace separation only.

### 4.6 Hero sections

**Removed:**
- Radial-gradient grid overlay `::before` on every hero — banned
- `backdrop-filter: blur(20px)` on nav — replaced with solid rgba background
- Animated pulse on every badge dot — keep only on the homepage hero badge

**New hero pattern:**
```css
.hero { padding: 100px 48px 80px; background: var(--bg); }
.hero h1 { font-size: clamp(48px,6vw,80px); font-weight: 300; color: var(--txt); }
.hero h1 strong { font-weight: 700; }
```

### 4.7 Insights article pages

Article pages under `insights/` use the `ARTICLE_BASE_CSS` canonical stylesheet injected via `fix_all.py`. Key elements:

```css
body { font-family: 'Poppins', sans-serif; background: var(--bg); color: var(--txt2); }
h1 { font-size: clamp(28px,5vw,42px); font-weight: 300; color: var(--txt); }
h1 strong { font-weight: 700; }
.category-badge { background: rgba(10,191,204,0.10); color: var(--teal); border-radius: 6px; }
.agent-card { background: var(--card); border: 1px solid var(--border); border-radius: 10px; }
.article-cta .btn-cta { background: var(--teal); color: #070B10; border-radius: 8px; }
```

## 5. Footer

**Background:** `#0a0a0a` (always dark — footer is a deliberate dark region on the white-canvas body)
**Top accent:** `border-top: 3px solid rgba(10,191,204,.2)` — thin teal line separates footer from content
**Canonical tagline:** `Govern Your AI. Then Build With It.` — `font-weight:600; color:rgba(255,255,255,.75)`
**Sub-line:** `Enterprise AI governance and agents, built for your org.` — `color:rgba(255,255,255,.35)`

**Key rule: never use `var(--txt)`, `var(--txt2)`, or `var(--txt3)` inside footer CSS.** These are now light-canvas values (`#0a0a0a`, `#45515e`, `#8e8e93`) — all invisible on the dark footer. Always use explicit `rgba(255,255,255,…)` values.

Footer color scale:
- Link text: `rgba(255,255,255,.52)` → hover `#ffffff`
- Social icon buttons: circular (`border-radius:50%`), `color:rgba(255,255,255,.55)` → hover `#ffffff`
- Review badges: `color:rgba(255,255,255,.45)` → hover `rgba(255,255,255,.85)`
- Column titles: `rgba(255,255,255,.4)`, `letter-spacing:2px`, uppercase, 10px
- Tagline: `rgba(255,255,255,.75)`, weight 600
- Sub-tagline: `rgba(255,255,255,.35)`
- Cert strip (footer-bottom left): `rgba(255,255,255,.28)`
- Copyright (footer-bottom right): `rgba(255,255,255,.25)`
- Divider (footer-bottom border-top): `rgba(255,255,255,.09)`

**Footer bottom** shows certifications on the left (`CMMI Level 3 · ISO 27001 · ISO 9001 · Nasscom Member`) and copyright on the right. No italic tagline.

## 6. Chat widget styling

The chat widget (`/chat-widget.js`) ships its own scoped CSS prefixed with `#upcore-chat-*`. It uses its own hardcoded colors intentionally — the widget must work even on pages that haven't loaded `:root`. When updating widget colors, edit `chat-widget.js` directly.

## 7. Propagation scripts

Two Python scripts in `upcore-website/`:

- **`propagate_design.py`** — replaces `:root`, nav CSS, and nav HTML on all 65 pages. Run after any change to the canonical nav or root tokens. SKIP set: `index.html`, `ai-engineering-governance.html`, `ai-adoption-strategy.html`, `sdlc-agent.html`, `platform.html`, `about.html` (manually redesigned).
- **`fix_all.py`** — comprehensive fix pass: footer tagline/hover, grad-text → `<strong>`, button class migration, insights article CSS injection.

## 8. Do / don't

**Do**
- Use existing tokens. Reach for `var(--card)` before typing `#171E2B`.
- Mirror nav/`:root` changes across every page via `propagate_design.py` in the same pass.
- Keep page-specific styles inline in that page's `<style>` block — that's the architecture.
- Use `border-left: 3px solid var(--teal)` for semantic accent on cards (not gradient top-bars).
- Use `<strong>` for emphasis in headings (not `.grad-text`).

**Don't**
- Introduce `.grad-text` spans in H1/H2 elements — banned. One-time exception allowed only for a single stat number on a flagship page if critically needed.
- Add teal glow box-shadows to cards or interactive elements.
- Use large border-radius (>10px on cards, >8px on buttons).
- Use `backdrop-filter: blur()` on the nav — replaced with solid background.
- Edit one page's `<nav>` or `:root` locally. Run the propagation script.
- Introduce a CSS framework, preprocessor, or shared stylesheet.
- Add new colors without extending `:root` everywhere (and updating this doc).
