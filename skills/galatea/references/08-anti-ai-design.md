# Phase 08 — Anti-AI-design check

**Goal:** remove the few habits that are almost never right, and check that every overused idiom is built the crafted way, before anyone sees the screen.
**Output:** a short check report: the hard tells found and fixed, waivers with their reasons, the idioms checked against the execution table, and the Polish items answered.

**Use it when** you build or review any visual: through Phases 06–07, in Quick visual changes, and for the formal pass in Phase 08. It owns the hard tells, waivers, the allowed idioms, the Polish checklist and the calibration list. What good looks like is in `current-craft.md`; values in `visual-design-intelligence.md` (VDI).

## Contents
- The tiers
- Hard tells (Reflex)
- Allowed when executed well (Review)
- Polish checklist
- Calibration list
- The check

## The tiers

| Tier | What it covers | Can it be waived? |
|---|---|---|
| **Floor** (F1–F10) | Access, honesty and correctness. Stated in SKILL.md | Never on your own judgement. If the user insists on breaking an access item, explain who it excludes and which WCAG criterion, offer the nearest compliant option, and record it as a known defect. Never fabricate data or results for anyone |
| **Reflex** (R1–R12) | Hard tells: almost never right | Yes, with a reason specific to this screen, recorded in the decision log. The user asking for it is a valid reason |
| **Review** | Idioms generators overuse that good products also use | Nothing to waive: build the crafted column of the idiom's row in `current-craft.md` §4 |
| **Polish** (P1–P16) | What separates finished from almost finished | Not blocking. Answer each item: fixed, or why not |

**Waivers** apply to hard tells only. Record each as `Waive R7 — [screen] — [reason]`. The reason must be about this screen. Boilerplate ("fits the brand") or a reason copied from another waiver doesn't count. Three waivers of the same rule across a project make it a house style: write it into DESIGN.md's Do's and Don'ts and stop waiving it.

## Hard tells (Reflex)

| # | Tell | Why it's almost never right | Do instead |
|---|---|---|---|
| R1 | Purple-to-blue, purple-to-pink or cyan-on-dark gradients | The most recognisable generated look; says nothing about the product | Colour from the brand and the World line. A brand violet is fine; the default gradient isn't. A gradient only with a reason, such as a data scale |
| R2 | Gradient-filled text | Decoration standing in for typography; often fails contrast | Solid colour; emphasis through weight, size or the display face |
| R3 | The template page: hero, three feature cards, testimonials, call to action, four-column footer | Ignores what users need first | Structure from the IA, the content and the user's first need |
| R4 | Template feature cards: an icon in a tinted circle above a heading, repeated in equal columns | The most generated component there is | Size and structure from the content; icons inline with text; or no cards |
| R5 | A card inside a card | Boxes flatten hierarchy and waste space | One containment layer; spacing, alignment and type group the rest (DDI §5) |
| R6 | The hero-metric template: big numbers in identical stat cards with decorative sparklines | Numbers without a decision. Invented values also break F8 | Only the numbers that drive a decision, each with its comparison |
| R7 | One accented word in a headline, by colour, weight, italic or highlight | The most common machine-made headline | The whole headline one way; a line break; a second line at a second size |
| R8 | Emoji as interface icons | Uneven across platforms; screen readers read them oddly | One icon family or custom SVG, with accessible names. Emoji as content, such as reactions, is fine |
| R9 | Buzzword copy: "Unlock the power of…", seamless, elevate, supercharge, empower, next-generation | Says nothing; wastes attention | Specific words about this product (DDI §7) |
| R10 | Placeholder content: lorem ipsum, Jane Doe, Acme, round fake numbers | Hides real layout problems | Plausible domain content with worst cases, labelled as illustrative |
| R11 | `transition: all`; animating width, height, top, left, margin or padding | Janky; animates things you didn't intend | List the properties; animate `transform` and `opacity` (VDI §10.3) |
| R12 | Celebration for routine work: confetti, success toasts for results the user can already see | Noise; slows experts down | Silent success when the result is visible. Toasts for failures and invisible effects |

## Allowed when executed well (Review)

These look machine-made only when they're built the default way. Use them when they fit the direction, and build the crafted column of the row named here, in `current-craft.md` §4.

| Idiom | Row |
|---|---|
| Glass, blur and translucency | Glass and blur |
| Glows, orbs, aurora and mesh backgrounds | Gradient and glow |
| Cards, and grids of them | Cards |
| Bento grids, logo marquees, tilt cards | Bento grid |
| Eyebrows, tracked all-caps labels, `A · B · C` meta, `Learn more →`, numbered section markers | Eyebrows and all-caps labels |
| Mono labels | Mono labels |
| Pill buttons | Pill buttons |
| Dark mode | Dark mode |
| Side stripes, status dots, a framework's default palette | Colour |
| Default typefaces, centred or oversized headings | Type |
| Hover lifts, scroll reveals, fade-ups, pulsing elements, springs with bounce | Motion |
| 3D shapes, stock and kit illustration | Illustrations |
| Component and icon libraries: shadcn/ui, Radix UI, Base UI, Lucide, Phosphor | Type, Radius, Colour and Cards; the policy is in `07-resource-discovery.md` §7 |

## Polish checklist

Answer each one for every finished screen: fixed, or why not.

| # | Check |
|---|---|
| P1 | Curly quotes and apostrophes, a real ellipsis (…), en dashes in ranges |
| P2 | `text-wrap: balance` on headings; no single-word last lines in short headings |
| P3 | Tabular figures for numbers that align or change |
| P4 | Browser surfaces set: `color-scheme`, `theme-color`, `::selection`, `caret-color`, `accent-color`, scrollbars (VDI §11) |
| P5 | A favicon, and a page title for each screen |
| P6 | One filled primary button per view; never two filled buttons side by side |
| P7 | Icons aligned optically with their text |
| P8 | Nested radii concentric: inner = outer − padding |
| P9 | Hairlines and shadows tinted with the neutral hue; floating surfaces use a hairline under a soft shadow |
| P10 | Hover, active and disabled states on every control |
| P11 | Long text truncates or wraps on purpose, with the full value available |
| P12 | Images have width and height; the largest image above the fold isn't lazy-loaded |
| P13 | Empty, loading and error states styled like the rest |
| P14 | Focus order matches the visual order |
| P15 | Copy is consistent: the same term for the same thing everywhere |
| P16 | Dark mode checked on its own, not assumed |

## Calibration list

Calibrated December 2026. These are the looks generators fall into when they are told to avoid generic design. Landing on one is allowed; landing on one by default is not. If a direction lands here, make it a deliberate choice backed by the concept line (`06-visual-direction.md`, "Going beyond average"), say so in the direction, and execute it better than the default: it must pass the date and average lenses (VDI §12).

1. **Cream and terracotta:** cream paper (about #F4F1EA), a high-contrast serif display, a terracotta or clay accent (about #D97757).
2. **Near-black and acid:** near-black (#0B0B0B, #111) with one acid-green or vermilion accent and mono labels.
3. **The broadsheet:** hairline rules, zero radius, dense columns, small caps.
4. **The SaaS card kit:** identical rounded cards, one radius everywhere, soft `rgba(0,0,0,.1)` shadows, gradient washes.
5. **Template chrome** on any of the above: tracked all-caps eyebrows, `A · B · C` meta, "WORD — fragment" labels, `→` on links.

Also watch for **drift**: a build sliding back toward cream paper or blue-black slate with rounded cards, even when the approved direction was different. The drift lens in VDI §12 checks for it.

Rules against generic design create new generic design. When this list stops matching what generators produce, update it and its date.

## The check

Before presenting any screen, including the Phase 06 samples:
1. Compare the render with its reference first (`implementation-workflow.md` step 5).
2. In code, run `python3 scripts/design_lint.py <path>`. It tags each finding floor, reflex, review or polish. It's a heuristic: fix the real problems and explain the ones you keep on purpose.
3. Walk the Floor (SKILL.md) and the hard tells against the rendered screens. For each idiom from the Review list, compare it with the crafted column of its row.
4. Run the visual QA lenses in VDI §12. If a direction lands on the calibration list, confirm that it's deliberate.
5. Answer each Polish item.
6. Record the tells fixed, the waivers, the idioms checked and the Polish answers in the design review notes (`design/07-design-review.md` in a code project).

Background reading supplied by the skill's author: "10 Signs of AI-Generated Design and How to Make Yours Not Look Like It", Towards AI — https://pub.towardsai.net/10-signs-of-ai-generated-design-and-how-to-make-yours-not-look-like-it-482ff7da81fc. Other sources are credited in the README.

**Core principle: every visual and interaction decision must have a reason.**
