# Brand voice and design direction

The rulebook for every word and screen on upcoretech.com, and for the website assistant. Approved 2026-12-04.
Where this file and older docs disagree, this file wins. Copy mechanics also live in `tools/content/WRITER.md`
(rule 6) and are enforced by `tools/content/validate.py`.

## 1. Direction

| | |
|---|---|
| **Product** | Upcore builds software with AI under a governed process (a rulebook loaded before any code, 11 steps, four human gates) for CTOs and CIOs, plus AI governance, process automation and fractional AI leadership. |
| **Character** | Exact, accountable, calm. |
| **World** | A release control room on a night shift: sign-off sheets, instruments, the approval log. Petrol navy with one cyan signal light. |
| **Moments** | The live feature run where a gate opens is the one rich element on a page. The approval log is the second. |
| **Signature** | The word "approved" as a small mono stamp with a timestamp, wherever a person decides. Used nowhere else. |

The line that sums it up, from the AI Engineering Kit: **The AI executes. People decide.**

## 2. Voice

**Exact.** Name the thing: the step, the gate, the tool, the document. Give the number and where it comes from.
"Four human gates open only with the word approved", not "robust human oversight".

**Accountable.** Say who decides. Say what is illustrative, what is planned and what we don't do. Every claim can
be checked on the site or in a named source. Comparisons say when the alternative is the better choice.

**Calm.** Short declarative sentences. No hype, no urgency tricks, no exclamation marks. Confidence comes from
specifics, not adjectives.

### Patterns that work

- **Headlines** say what the reader gets, with our own nouns, in eight words or fewer: "A person at every risky step",
  "Checks that block, not suggest". Swap-test: if the headline still fits another company, rewrite it.
- **Change** is shown as was and now: "Was: standards checked at review. Now: loaded before any code."
- **Proof** is industry and country, never a client name: "A national food and fashion retailer in South Africa".
  Results carry "as reported from our engagements".
- **Estimates** carry their status: "illustrative, to be validated in your pilot". Planned work says "coming next".
- **Next steps** are one primary action (the 45-minute discovery call) and at most one low-effort secondary action.

### Words

| Use | Avoid |
|---|---|
| approve, gate, rulebook, check, logged, scope, pilot, measured, your team, your codebase, release | revolutionize, game-changer, unlock, unleash, supercharge, seamless(ly), cutting-edge, delve, magic, next-gen, world-class, best-in-class, "AI-powered" as filler, "10x", "in today's fast-paced world" |

## 3. Mechanics

- No em dashes anywhere. Use a comma, a colon, " - " or `&ndash;`, or rephrase.
- US spelling. No serial comma ("Claude, GitHub Copilot and Cursor").
- Sentence case for headings, labels, buttons and navigation. No uppercase labels with wide tracking.
- No trailing period on headlines that are one phrase, labels, buttons or captions. Two-sentence headlines keep
  their periods ("The AI executes. People decide.").
- No exclamation marks. No emoji in the interface.
- Numbers: one format per page, tabular figures in data, "$1,999", "45%", "70 tests". Statistics name the source
  and year next to the figure.

## 4. Claims

- Facts about Upcore come only from the live site and the AI Engineering Kit deck. Nothing invented.
- The only public price is the Fractional AI Officer, from $1,999 a month. Everything else: a written proposal with a
  fixed scope and price after the discovery call.
- No client names, anywhere. No SOC 2 statement either way (Upcore holds ISO 27001, ISO 9001 and CMMI Level 3).
- AI-Native Engineering is the kit's process: no auto-merge, no "installed in Jira or Linear", no feature-flag
  monitoring, no pods of three or fee-and-retainer model.

## 5. Visual language

From the unslop discipline by Damir Sokolovsky (CC BY 4.0, github.com/heydamir/unslop), applied to this direction:

- **Quiet chrome, one moment.** Navigation, buttons and text use the neutrals and the single cyan accent. Color,
  material and detail go into the page's one moment, usually the live feature run.
- **Surfaces.** Petrol navy and white, hairline borders at 6 to 10% opacity, depth from surface steps. No glows,
  colored shadows, gradient text, color blobs, particle lines or glossy orbs.
- **Type.** Geist for the interface, Geist Mono for figures, meta and the "approved" stamp. Weights 400 to 600.
- **Spacing.** A 4px grid. Equal things get equal sizes.
- **Motion explains, never decorates.** Keep scroll storytelling that shows how the process works (steps, gates,
  layers, documents, counters) and the assistant's face reacting to the visitor. Remove loops that run for no
  reason, shimmer, pulsing, breathing glows and parallax. One easing curve. Everything has a reduced-motion state.

## 6. The website assistant: Ari

The assistant is called **Ari** (launcher: "Ask Ari"), chosen 2026-12-04 for being short and plain. Same voice, in conversation. The assistant speaks as "I" and calls the company "we". It answers first, in two to four
sentences, from the site's own pages, and links the page it used. It never decides for the visitor: it suggests the
next step and hands decisions, quotes and anything binding to a person. Guardrails and retrieval are specified in
`docs/FEATURES.md` (C2) once the assistant v2 ships.
