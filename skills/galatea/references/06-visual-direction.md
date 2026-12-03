# Phase 06 — Art direction & visual design exploration

**Goal:** develop a distinctive, high-quality visual identity that fits the product's purpose, audience, industry and usability needs — explored, compared and chosen deliberately, not settled on at the first acceptable idea.
**Output:** a visual design audit, a category cliché list, a reference board, eight quick sketches with the three most predictable dropped, three distinct art directions each with its own greyscale composition, one pushed signature and a locked token set, each shown as one finished key-moment screen refined against references and scored, a colour architecture, a typography system, layout principles and component styling — presented at **Gate 2** with your recommendation. After the user chooses, the design-system foundation (§6.7).

Only start this phase after the user has approved the experience structure (Gate 1), and make no sketches, directions or token sets without taste input (`reference-taste.md` §1).

Work as a senior product designer and creative director. **Explore, compare, challenge, refine — then let the user decide.** The first acceptable idea is usually the most generic one, because every generator reaches it first.

This file is the procedure: what to produce and when. The craft and exact values are in `visual-design-intelligence.md` (VDI), the target and the execution table in `current-craft.md`, and references and taste in `reference-taste.md`. Read them before starting.

## Contents
- Scale it to the depth
- 6.1 Visual design audit
- Going beyond average
- 6.2 Three distinct art directions
- Lock the visual system
- 6.3 Real visual explorations
- 6.4 Colour architecture
- 6.5 Typography and editorial hierarchy
- 6.6 Layout and composition
- 6.7 Design system architecture (after Gate 2)
- 6.8 Gate 2 — visual direction approval
- Output: visual direction document

## Scale it to the depth

| Situation | What to do |
|---|---|
| Full depth, no established visual identity | Everything below, with three directions |
| Full depth, existing brand or design system (for example, a redesign) | Start from the brand. The directions explore what the brand leaves open — composition, density, typographic emphasis, component treatment, signature elements — and say what is fixed. Fewer than three only with a stated reason |
| Focused depth | No new art direction: work inside the existing system. If a new screen's layout is a genuinely open question, show two composition options using the existing tokens (§6.6) |
| Quick | Skip this phase |
| The user asks for a single direction or no exploration | Do it, and say in a sentence what that risks (anchoring on the first idea), as with any waived gate |

## 6.1 Visual design audit — before designing anything

Revisit the approved research, flows, screen inventory, competitor analysis and requirements, and work out what the product needs visually:
- What should the product communicate visually?
- What should users feel when they use it — and what must it not feel like?
- Which visual characteristics suit the industry, and which conventions should stay because users rely on them?
- How much information has to be on screen, and what density do users expect?
- Which elements deserve visual prominence, and which should stay quiet?
- How will users tell primary actions from secondary ones?
- Where can the product establish its own visual identity?

**Set the surface mode** for each surface in the screen inventory (VDI §1): Operate, Read, Persuade or Experience. It sets how bold the visual expression can be.

Draft the Character line (VDI §3) and trace each word to research: who the users are and what they need to feel in order to act (the Feeling lines draw on this too). Take into account the brand identity, business positioning, existing design assets (brand guide, design system, tokens in the codebase), competitors' visual language (Phase 02) and what the product actually does.

Don't choose a style because it's popular: popular is the average. Choose references with `reference-taste.md`. If the user has brand guidelines or a design system, start from them; where they cause a usability or accessibility problem, show the evidence and propose the smallest change that fixes it.

### Visual references

Build the reference board with `reference-taste.md`: start from the user's taste (`taste.md`, `benchmarks/notes.md`), take at least half the references from outside UI, name one quality per reference, and turn each quality into a rule or token.

## Going beyond average

The first idea is the average of everything the model has seen. These steps turn it into a choice. They include naming the rut (VDI §2) and the creative resource exploration.

1. **Concept line.** One sentence about what this product should feel like, taken from the product itself, not its category.
2. **Category clichés.** Before any references or sketches, write 5–8 clichés of this specific category, each a look you could sketch: a layout, a colour habit, a component, a kind of image. A world taken from the category's own culture counts as a cliché. Each direction may use at most one, only on purpose, named in its direction lines with the reason. The rut (VDI §2) draws on this list.
3. **Reference board** (§6.1, "Visual references").
4. **Diverge.** Sketch 8 quick directions: a World line, a few character words and a rough layout each (a box diagram is enough). Mark the 3 most predictable and drop them: they are the rut, the average. Of the other 5, keep the 3 furthest apart, or take the standing exit on purpose (VDI §2).
5. **Signature.** For each remaining direction, pick ONE element to push to 100%: type, layout, colour, an interaction or motion. Keep everything else simple and precise (`current-craft.md` §1). Look beyond the usual kit for it (`07-resource-discovery.md` §1–6): find at least three creative opportunities, each tied to a screen or moment, and prototype the uncertain ones. None may cost usability, accessibility or performance.
6. **Compose in greyscale.** Draw three greyscale wireframes of the key moment's screen (§6.3), one per direction: boxes, real copy and real type sizes, with no colour and no imagery. Each has a different lead element (what the eye lands on first), structure (how the regions are arranged, how the content flows, what is hidden) and density. Put them side by side. If two look alike without colour, redo one before any colour or token work.
7. **Build 3 samples** (§6.3), each through the reference comparison loop (`implementation-workflow.md` step 5), then have them scored (`design-council.md` §4).
8. **The user chooses** (§6.8). You recommend; you never pick the final direction yourself.

## 6.2 Three distinct art directions

Develop **three genuinely different directions** wherever the scope allows — different design philosophies, not the same interface in three colourways.

Each direction's world comes from the concept line, the user's taste and the reference board, never from a list in this skill.

**Start from different worlds, not different colours.** Give each direction a different World line (VDI §3) and its own three references (`reference-taste.md` §6). Keep the three as far apart as the brief allows. Apply the patterns in `taste.md`, and say which shaped each direction. At Full depth, the direction round in `design-council.md` §4 can generate candidates in parallel, from independent agents.

Give each direction a short descriptive name, its **direction lines** (VDI §3), and define:

**A. Colour philosophy** — colour relationships, background and surface treatment, accent usage, text contrast, semantic colours, the harmony type (VDI §5.5), and light and dark behaviour where relevant.

**B. Typography philosophy** — typefaces, typographic personality, heading structure, body text, labels and metadata, numeric typography, text density and readability.

**C. Layout philosophy** — grid system, alignment, content width, whitespace, information density, section composition, navigation placement.

**D. Component aesthetics** — buttons, inputs, dropdowns, tables, cards, tabs, navigation, filters, dialogs, data visualisation.

**E. Signature** — the element pushed to 100% ("Going beyond average", step 5): what it is, where it appears, and how a user would recognise the product by it.

**F. Principles** — three or four design principles the direction lives by, each with what it means and what it doesn't:

| Principle | This means | This doesn't mean |
|---|---|---|
| [two to four words] | [what it changes on the screen, specific enough to check] | [the misreading it rules out] |

**Are they genuinely different?** Imagine swapping the palettes between two directions. If they would then look alike, they are one direction in two colours. Then view them in greyscale ("Going beyond average", step 6): if two look alike without colour, they are one layout in two styles. Real alternatives differ in at least three of: typography, grid and composition, density, component treatment, colour philosophy and signature element.

**Same content, different composition.** All three carry the approved content, tasks and IA; the composition differs. Same IA means the same information and actions are available, not the same layout. Don't turn the exploration into three different product concepts.

**When the user asked for a specific look** (their colours, a gradient, "make it feel like X"), make one direction that look done as well as it can be done (§6.4).

## Lock the visual system

Before building samples, propose 2–3 small token sets per direction (VDI §13): font pair, type scale, radius set, shadow, palette seed and spacing base, each as a compact specimen. Ask the user to pick one set per direction. If they've delegated choices or asked you not to stop, pick the set you'd recommend, say why, and let them swap it at Gate 2. From then on each sample uses only its set.

## 6.3 Real visual explorations — not written descriptions

This is the heart of the phase. Mood words like "clean, modern, bold" mean something different to everyone; the user needs to **see** the differences, not imagine them.

For each direction, build **one screen of the key moment**: the moment that decides whether the product succeeds, at the product's primary viewport (a phone, for a mobile-first product). Finish it to Phase 07 quality: real states, visible focus, measured contrast. Add **a 2× close-up crop** of the signature area. No full dashboards and no desktop-plus-phone sets at Gate 2. The Floor still applies to samples: check reflow at 320 px (F5).

Keep the content, tasks and IA the same in all three samples; the composition differs (§6.2). Use realistic, domain-plausible content — long names, realistic amounts and dates, an edge case or two — and label illustrative data as illustrative, outside the sample (VDI §9.2).

Before building, score each sample's plan with the six-axis critique in `design-decisions.md` §11. Build it from its locked token set, with the decision checks in `design-decisions.md`, the craft in VDI and `current-craft.md`, and no hard tells (`08-anti-ai-design.md`). For icons, choose a family deliberately and record why (`07-resource-discovery.md` §7), or draw a few inline SVGs; Phase 07 confirms the family. Measure each palette's contrast. Run each sample through the implementation workflow (`implementation-workflow.md`), with at least two rounds of the comparison loop against its structure reference. If you can't render, say so.

Where the samples go: in a code project, `design/explorations/direction-[a|b|c]-[name].html`, standalone with no build step, plus an `index.html` linking the three with a one-line summary each; on claude.ai, an artifact per direction; in Claude Design or Figma (when connected and wanted), the three side by side; with no file or artifact tools, self-contained HTML blocks the user can save and open.

Each direction's sample starts from an empty file with its own tokens: no shared stylesheet, no shared component CSS, and no blocks copied from another direction. Only the separate `index.html` may link the three. In code, the lint checks this (`shared-exploration-base`).

## 6.4 Colour architecture

Ground colour in the product's purpose, brand, context of use and research, not habit, and define a complete architecture:
- Brand colours
- Primary and secondary action colours
- Background hierarchy (page and sections) and surface hierarchy (raised, sunken, overlay)
- Border hierarchy (subtle dividers, component boundaries, strong borders)
- Typography colours — primary, secondary, disabled, and text on coloured backgrounds
- Interactive state colours — hover, pressed, selected, focus, disabled
- Status colours — success, warning, error and information, each with text, background and border variants
- A data-visualisation palette if needed — distinguishable for people with colour-vision deficiencies, and never the only way to tell series apart
- Light and dark values, where relevant

Build tonal scales for the main hues with `scripts/palette.py` from the direction's palette seed (`--status --dark` adds status and dark roles, `--css` prints tokens), so hover, pressed and subtle states come from the system, then adjust by eye in the sample (rules: VDI §5). Always give **hex values**, and record the seed and flags so the palette can be regenerated.

| Token | Hex | Role | Used on / with | Measured contrast |
|---|---|---|---|---|
| `--color-[role]` | #[hex] | [role] | [each token it meets, with its hex] | [each ratio, and the use it passes or fails: text 4.5:1, UI boundaries 3:1] |

Show the colours working in the samples, and note where each accent appears and why ("accent only on the primary action and the selected row"). At Gate 2, show the full architecture for your recommended direction and the core palette, with its key pairs measured, for the other two. Complete it for whichever direction, or combination, the user chooses.

### When the user has requested specific colours or an aesthetic

If research raises a usability or positioning concern — for example, a purple-blue gradient requested for a product whose users need restraint, trust and professionalism — make another direction the research-supported alternative, explain the conflict and compare them openly. Never silently override the user's preference, and never silently comply against the evidence:

| | Your requested direction | Research-supported alternative |
|---|---|---|
| What it is | | |
| What it supports | | |
| Risks and costs | | |
| Accessibility (measured contrast) | | |
| Where it could still work | | |

Give your recommendation and let the user decide. Then implement their choice as well as it can be done — for example, keeping their gradient for one brand moment instead of every surface, if they agree.

### Accessibility of colour

Use **WCAG 2.2 Level AA** as the baseline. When the project starts, check https://www.w3.org/WAI/standards-guidelines/wcag/ for the current version, and ask whether a legal requirement applies (for example the ADA in the US, the European Accessibility Act via EN 301 549 in the EU, or Section 508 for US federal work). WCAG 3 was still a working draft when this skill was written and does not replace WCAG 2. Content that meets 2.2 AA also meets 2.1 AA.
- Text ≥ 4.5:1; large text (≥ 24 px regular, or ≥ 18.66 px bold) ≥ 3:1 (SC 1.4.3). Component boundaries, focus indicators, icons and chart elements needed to understand the content ≥ 3:1 against adjacent colours (SC 1.4.11). Never colour alone for status or meaning (SC 1.4.1; Floor F1 and F3).
- Check every pair, in every theme and every exploration, with `scripts/contrast_check.py` (`--matrix palette.json` checks a whole palette at once), and record the ratios in the visual direction document.

## 6.5 Typography and editorial hierarchy

Typography is a major part of the visual identity, not a font-picking exercise. Start from the direction's locked font pair and scale. Choose for the product's personality, readability and density, not popularity; a default face needs a reason (VDI §6.1). Use free, commercially usable typefaces unless the user has licensed others, and check each licence (`07-resource-discovery.md` §8). Explore type in the samples and in a short specimen set in real content (a table row with a long name, an amount, a date, a percentage), not as a list of font names.

Define every role in a table of family, size, weight, line height, letter spacing and notes: display (only where a screen has a genuine display moment) · page title · section heading · subheading · body · supporting text · field label · navigation · table header · table data · numeric data (tabular figures) · caption · microcopy.

Also specify, with the values in VDI §6: the families and weights, with a reason for each family; the steps for each surface mode, with fluid display sizes; the metrics (measure, line heights, tracking, space around headings); numerals (tabular figures where numbers align or change, clear 0/O and 1/l/I, a tabular or mono option for IDs); language support, licence, loading and the fallback stack. In data-heavy products, test the scale at real density with worst-case content.

## 6.6 Layout and composition

Don't fall back on conventional layouts by default. Choose each screen's composition for its purpose, from strategies such as: asymmetric layouts · split layouts · editorial grids · layered information hierarchy · dense functional layouts · spatial grouping · horizontal and vertical content flows · contextual navigation · variable-width sections · sticky elements · adaptive content regions · intentional whitespace · progressive disclosure.

The aim isn't experiment for its own sake: each screen gets the composition its task needs, inside one design language (`07-ui-craft.md` §7.1).

For each key screen type, write a short composition note: grid and columns, content width, regions and their priority, what is sticky, what is progressively disclosed, density, and how it adapts on small screens.

## 6.7 Design system architecture — after Gate 2

Once the user has chosen, turn the direction into the foundation Phase 07 builds on, starting from its locked token set.

**Design tokens:** colour · typography · spacing (a 4- or 8-based scale) · radius (two or three values, each with a defined use) · border · elevation (only where it shows layering) · motion (named by purpose, such as `state-change` and `surface-enter`, with durations and easings from VDI §10) · grid and layout (breakpoints, columns, container widths) · icon sizes. In code, use CSS custom properties or the project's theming system; the W3C Design Tokens Community Group format works well for interchange.

**Component foundations,** for the components the screens actually need: buttons · input fields · select menus · search · navigation · tabs · tables · cards · badges · tooltips · dialogs · drawers · toasts · pagination · date pickers · filters. The list is a checklist, not a quota. Don't create components for the sake of having a library: every component needs a clear usage context.

**Component variants,** where they're used: primary · secondary · tertiary · destructive · disabled · selected · compact · expanded.

Keep components visually and behaviourally consistent. Their full states are designed in Phase 07 (§7.7). In a code project, write this up in `design/06-design-system.md` alongside the tokens file.

**DESIGN.md.** Also write the system as a `DESIGN.md` at the project root, so later agents and design tools apply it without this conversation. Use the open DESIGN.md format (`google-labs-code/design.md`, version alpha): YAML front matter with the tokens, then Markdown sections in this order, omitting any that don't apply.

Format example: never use its subject, world, look or values.
```markdown
---
version: alpha
name: [Project] design system
description: [one line: the direction's name and character]
colors:
  bg-page: "#F6F7F9"
  text: "#2F3237"
  accent-fill: "#1669E6"
typography:
  body: { fontFamily: "[family]", fontSize: 16px, fontWeight: 400, lineHeight: 1.55 }
rounded: { control: 8px, card: 14px }
spacing: { xs: 4px, sm: 8px, md: 16px, lg: 24px, xl: 48px }
motion:
  state-change: { duration: 120ms, timingFunction: "cubic-bezier(0.23, 1, 0.32, 1)" }
components:
  button-primary: { backgroundColor: "{colors.accent-fill}", textColor: "#FFFFFF", rounded: "{rounded.control}" }
---
## Overview
The direction lines and the surface modes.
## Colors
## Typography
## Layout
## Elevation & Depth
## Shapes
## Motion & Micro-interaction
## Voice & Content Strategy
## Components
## Do's and Don'ts
Rules learned from the user's corrections, house-style waivers, and what the brand must never do.
```

If the project already has a DESIGN.md, update it and keep its conventions. It grows through Phase 07 and is finalised in the handoff (Phase 10).

## 6.8 Gate 2 — visual direction approval

**Stop here.** Present the visual direction document (Output, below), with the sample screens as links or the artifacts themselves, and compare the directions honestly:

| | A — [name] | B — [name] | C — [name] |
|---|---|---|---|
| The philosophy in one sentence | | | |
| Strengths | | | |
| Weaknesses and risks | | | |
| Fit with the research and the users' tasks | | | |
| Accessibility (measured) | | | |
| Implementation effort | | | |

Recommend one, with reasons drawn from the research, the users' tasks and the principles. Recommend the direction a strong design lead would fight for, not the safest average of the three, as long as the research supports it. Then ask the user to choose a direction, request changes, or combine elements from several. **The user chooses:** never pick the final direction yourself, even when they delegated earlier choices. If they combine, check that the parts still work together (typefaces and palettes interact), update the sample to show the combination, and confirm it before building.

After they choose, record the pick and the rejects in `taste.md`, in their words (`reference-taste.md` §7), and the decision, the alternatives and the reasons in the decision log.

If you already know which significant libraries the recommended direction needs (for example, a data grid for a table-heavy product), you may include the resource shortlist from `07-resource-discovery.md` so both can be approved at once.

Don't start full screen production until the direction is approved.

## Output: visual direction document

```markdown
# Visual direction — [project]
## Visual design audit — what the product must communicate; personality and what it is not (with the research behind it); the surface modes; the concept line
## Reference board — `reference-taste.md` §9, with the share check and the taste patterns applied
## Sketches — the category clichés, the eight sketches, and the three dropped as predictable
## Creative opportunities — at least three (`07-resource-discovery.md` §5): where, what each replaces, what it does for the user, techniques or resources, costs and risks, recommendation
## Compositions — the three greyscale wireframes side by side, with each one's lead element, structure and density
## Art directions — A, B, C: direction lines, colour, typography, layout, components, signature, principles
## Token sets — per direction: the specimens and the pick
## Sample screens — per direction, the key-moment screen and its 2× crop as links or artifacts, with the comparison rounds
## Comparison and recommendation — the table above, and the Gate 2 scores table (`design-council.md` §4): every score, the fix rounds, any score under 4 with its reason, and whether the scorer ran in-thread
## Your requested direction vs the research-supported alternative (if they differ) — decision needed
## Colour architecture — roles, tonal scales, tokens with hex values, light/dark, measured contrast
## Typography — families, licences, role table, numerals, loading
## Layout and composition — notes per key screen type
## Component styling
## Decisions I need from you
```

After approval, add the design-system foundation and DESIGN.md (§6.7).
