# Phase 08 — Anti-AI-design check

**Goal:** catch the habits that make an interface look machine-made or interchangeable, before anyone sees it.
**Output:** a short check report: the tells found and fixed, Reflex waivers with their reasons, and the Polish items answered.

These rules apply all through Phases 06–07 and to Quick changes; Phase 08 is the formal pass. This file names the tells. The craft that replaces them is in `visual-design-intelligence.md` (VDI).

For every element, the question is the same: what job does it do for the user?

## Contents
- The three tiers
- Reflex tells
- Polish checklist
- Calibration list
- Contested rules: our position
- The check

## The three tiers

| Tier | What it covers | Can it be waived? |
|---|---|---|
| **Floor** (F1–F10) | Access, honesty and correctness. Stated in SKILL.md | Never on your own judgement. If the user insists on breaking an access item, explain who it excludes and which WCAG criterion, offer the nearest compliant option, and record it as a known defect. Never fabricate data or results for anyone |
| **Reflex** (R1–R43) | Defaults that generators fall into | Yes, with a reason specific to this screen, recorded in the decision log. The user asking for it is a valid reason |
| **Polish** (P1–P16) | What separates finished from almost finished | Not blocking. Answer each item: fixed, or why not |

**Waivers.** Record each as `Waive R17 — [screen] — [reason]`. The reason must be about this screen. Boilerplate ("fits the brand") or a reason copied from another waiver doesn't count. Three waivers of the same rule across a project make it a house style: write it into DESIGN.md's Do's and Don'ts and stop waiving it.

## Reflex tells

### Colour and surface

| # | Tell | Why it hurts | Do instead |
|---|---|---|---|
| R1 | Purple-to-blue, purple-to-pink or cyan-on-dark gradients | The most recognisable generated look; says nothing about the product | Colour from the brand and the World line. A gradient only with a reason, such as a data scale or one brand moment |
| R2 | Gradient-filled text | Decoration standing in for typography; often fails contrast | Solid colour; emphasis through weight, size or the display face |
| R3 | Glassmorphism as the surface system | Lowers contrast, muddles hierarchy, costs rendering time | Solid surfaces with clear elevation. Translucency only for transient overlays where the context behind helps |
| R4 | Glows, orbs, aurora or mesh blobs, coloured zero-offset glow shadows, glowing borders | Atmosphere without information | A solid or grained surface; shadows with offset and blur (VDI §8) |
| R5 | A framework's default palette used as is (Tailwind's indigo, violet, slate) | Instantly recognisable as a default | A palette mixed for this product in OKLCH (`scripts/palette.py`) |
| R6 | The category's colour by default: blue for finance or software, green for health | Every competitor made the same choice | Colour from the World line, the brand and the context of use (VDI §5.5) |
| R7 | Dark mode as a "premium" shortcut, or light or dark chosen by category | Ignores the usage context; often fails contrast | Choose from usage and preference; design both properly if both exist (VDI §5.6) |

### Layout and composition

| # | Tell | Why it hurts | Do instead |
|---|---|---|---|
| R8 | The template page: hero, three feature cards, testimonials, call to action, four-column footer | Every generated landing page has it; ignores what users need first | Structure from the IA, the content and the user's first need |
| R9 | Identical icon-above-heading cards in equal columns; icons in tinted circles or tiles | The template card | Vary size and structure; inline icons; or no cards |
| R10 | Cards for everything; a card inside a card | Boxes flatten hierarchy and waste space | Spacing, alignment and type do the grouping (DDI §5); one containment layer |
| R11 | Everything centred | Breaks the reading line; weakens hierarchy | A left-aligned reading line on a grid. Centre only short, standalone moments |
| R12 | The same layout on every screen | Screens have different jobs | Each composition follows its screen's job, in one system (Phase 07 §7.1) |
| R13 | The hero-metric template: big numbers in identical stat cards with decorative sparklines | Numbers without a decision, often invented | Only the numbers that drive a decision, each with its comparison |
| R14 | A modal by reflex | Interrupts and hides the context | Inline editing, a side panel or a page. A modal only when the task must block |
| R15 | Floating buttons or floating navigation without need | Covers content; unclear priority | Fixed, predictable placement. Floating only for one dominant, frequent action |
| R16 | Oversized headings | Push useful content off the screen | Size from the hierarchy and the screen's job (VDI §6.2) |

### Type and labels

| # | Tell | Why it hurts | Do instead |
|---|---|---|---|
| R17 | Eyebrows: a small label above a heading that announces it | Template chrome; repeats the heading | Let the heading do the job. Allowed when it orients, like a category in a long document |
| R18 | Tracked all-caps labels, chips and table heads | Template chrome; harder to read | Sentence case in the body face, a step smaller, untracked |
| R19 | One accented word in a heading, by colour, weight, italic or highlight | The most common machine-made headline | The whole heading one way; a line break; a second line at a second size |
| R20 | Mono as costume: monospace on labels and meta that aren't code, figures or measurements | Signals "technical" without a reason | Labels in the body face |
| R21 | Template punctuation: `A · B · C` meta, `Learn more →`, `WORD — fragment` labels, decorative status dots | Chrome a generator adds by habit | Line breaks, columns, plain words. A dot only for a live status |
| R22 | Numbered section markers (01, 02, 03) for things that aren't a sequence | Fake structure | Numbers only for real steps |
| R23 | A system or default face as the display face on a Persuade surface | No character where character is the job | A display face chosen for the World line (VDI §6.1) |

### Icons, imagery and content

| # | Tell | Why it hurts | Do instead |
|---|---|---|---|
| R24 | Emoji as interface icons | Uneven across platforms; screen readers read them oddly | One icon family or custom SVG with accessible names. Emoji as content, such as reactions, is fine |
| R25 | Mixed icon styles, or two icon libraries | Looks assembled from parts | One family, one stroke, consistent sizes (VDI §9.1) |
| R26 | Generic 3D blobs, abstract shapes, stock illustration unconnected to the product | Decoration with no meaning | The product's own material, or nothing (VDI §9.2) |
| R27 | A drawn mock of the product, or hand-drawn browser chrome, where a real capture belongs | Reads as fake | Capture the real product in a telling state |
| R28 | Filler microcopy and buzzwords: "Unlock the power of…", seamless, elevate, supercharge, empower, next-generation | Says nothing; wastes attention | Specific words about this product (DDI §7) |
| R29 | Placeholder content: lorem ipsum, Jane Doe, Acme, round fake numbers | Hides real layout problems | Plausible domain content with worst cases, labelled as illustrative |
| R30 | "New ✨" badges, BETA pills and version tags as decoration | Noise dressed as news | A fact only when it is true and useful |

### Motion and interaction

| # | Tell | Why it hurts | Do instead |
|---|---|---|---|
| R31 | Fade-up on every section; a scroll reveal on every block | Motion as wallpaper; slows reading | One orchestrated moment (VDI §10) |
| R32 | The same hover lift or scale on every card; hover effects on non-interactive elements | Noise and false affordance | One hover signal per interactive element, on its container |
| R33 | Bounce or overshoot easing on UI state | Feels toy-like and slow | Ease-out curves (VDI §10.2) |
| R34 | `transition: all`; animating width, height, top, left, margin or padding | Janky; animates things you didn't intend | List the properties; animate `transform` and `opacity` |
| R35 | Pulsing, pinging or bouncing decorative elements | Pulls attention without a cause | Motion only for a status that needs attention |
| R36 | Celebration for routine work: confetti, success toasts for visible results | Noise; slows experts | Silent success when the result is visible. Toasts for failures and invisible effects |

### Craft and process

| # | Tell | Why it hurts | Do instead |
|---|---|---|---|
| R37 | Inconsistent spacing, radii and shadows; rounding everything; decorative shadows | Looks careless; fake depth confuses layering | Tokens: one spacing scale, a small radius set, elevation only for layering (VDI §7–8) |
| R38 | Side-stripe borders on cards and callouts as decoration | A template accent | A hairline, a tint, or nothing |
| R39 | The default-avoided libraries (Lucide, Phosphor Icons, shadcn/ui, Radix UI, Base UI) without approval | The most familiar defaults make products look alike | The policy in SKILL.md and `07-resource-discovery.md` §7 |
| R40 | Generator templates or a default generation flow (Claude Design's included) used as the method | The same look as everyone; skips the problem | This process. Design tools are the medium, not the method |
| R41 | Dribbble-style concepts with impractical interactions | Good in a still, fail in use | Validate feasibility, interaction and states with worst-case content |
| R42 | Consumer minimalism on expert tools, or enterprise complexity hidden in big cards | Experts pay the cost every day | Density from the tasks (DDI §6); keyboard support and bulk actions |
| R43 | Trendy components that solve nothing: bento grids, logo marquees, 3D tilt cards | Novelty over usability | Every component traces to a stated need |

Four confusions behind many of these: minimalism is not empty space · premium is not dark backgrounds and gradients · modern is not rounding everything · sophistication is not decoration.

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

Calibrated December 2026. These are the looks generators fall into when they are told to avoid generic design. Each is fine when chosen on purpose; as a default it reads machine-made. Don't land in one without a recorded reason.

1. **Cream and terracotta:** cream paper (about #F4F1EA), a high-contrast serif display, a terracotta or clay accent (about #D97757).
2. **Near-black and acid:** near-black (#0B0B0B, #111) with one acid-green or vermilion accent and mono labels.
3. **The broadsheet:** hairline rules, zero radius, dense columns, small caps.
4. **The SaaS card kit:** identical rounded cards, one radius everywhere, soft `rgba(0,0,0,.1)` shadows, gradient washes.
5. **Template chrome** on any of the above: tracked all-caps eyebrows, `A · B · C` meta, "WORD — fragment" labels, `→` on links.

Also watch for **drift**: a build sliding back toward cream paper or blue-black slate with rounded cards, even when the approved direction was different. The drift lens in VDI §12 checks for it.

Rules against generic design create new generic design. When this list stops matching what generators produce, update it and its date.

## Contested rules: our position

Other design skills and guides disagree on these. This skill's position:

| Rule seen elsewhere | Our position |
|---|---|
| Every card lifts on hover | Hover feedback only on interactive elements, one signal each (R32) |
| Title Case for buttons and headings | Sentence case, unless the product already uses Title Case consistently |
| Never use violet or purple | We avoid the default gradient and palette (R1, R5), not a hue. Violet derived from the brand or World line is fine |
| Only weights 400 and 500 | A good default for app UI. Display and Read surfaces may need more |
| Never an eyebrow | Reflex (R17): allowed when it orients the reader |
| One section per screen; at most about 80 words per screen | Heuristics for Persuade surfaces. Read and Operate surfaces need more |
| Lucide as the safe fallback icon set | Default-avoid list: choose the icon family deliberately |

## The check

Before presenting any screen, including the Phase 06 exploration samples:
1. In code, run `python3 scripts/design_lint.py <path>`. It tags each finding floor, reflex or polish. It is a heuristic: fix the real problems and explain the ones you keep on purpose.
2. Walk the Floor (SKILL.md), the Reflex tables and the calibration list against the rendered screens.
3. Run the visual QA lenses in VDI §12.
4. Answer each Polish item.
5. Record the tells fixed, the waivers and the Polish answers in the design review notes (`design/07-design-review.md` in a code project).

Background reading supplied by the skill's author: "10 Signs of AI-Generated Design and How to Make Yours Not Look Like It", Towards AI — https://pub.towardsai.net/10-signs-of-ai-generated-design-and-how-to-make-yours-not-look-like-it-482ff7da81fc. Other sources are credited in the README.

**Core principle: every visual and interaction decision must have a reason.**
