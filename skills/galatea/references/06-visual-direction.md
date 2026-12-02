# Phase 06 — Art direction & visual design exploration

**Goal:** develop a distinctive, high-quality visual identity that fits the product's purpose, audience, industry and usability needs — explored, compared and chosen deliberately, not settled on at the first acceptable idea.
**Output:** a visual design audit and reference analysis, a creative resource exploration with at least three creative opportunities, three distinct art directions shown as real sample screens, a colour architecture, a typography system, layout principles, component styling and proposed tokens — presented at **Gate 2** with your recommendation. After approval, the design-system foundation (§6.7).

Only start this phase after the user has approved the experience structure (Gate 1).

Work as a senior product designer, creative director, visual design specialist and design systems architect at once. **Explore, experiment, compare, challenge, refine — then decide.** The first visually acceptable idea is usually the most generic one, because it's the idea every generator reaches first. The aim is an interface that looks intentionally designed by an experienced product designer, not assembled from a conventional AI template.

This file is the procedure: what to produce and when. The visual craft (surface modes, the rut, direction lines, colour, type, space, surfaces, motion and the QA lenses) is in `visual-design-intelligence.md` (VDI). Read it before starting.

## Contents
- Scale it to the depth
- 6.1 Visual design audit
- Creative resource exploration
- 6.2 Three distinct art directions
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

**Name the rut** (VDI §2): the page every generator would make for this brief, and its predictable opposite. Check it against the calibration list in `08-anti-ai-design.md`. The directions must beat it, or take the standing exit on purpose.

Write the personality as two or three words plus what it is not — "calm, precise, trustworthy — not playful, not flashy" — and trace each word to research: who the users are and what they need to feel in order to act. Take into account the brand identity, business positioning, existing design assets (brand guide, design system, tokens in the codebase), competitors' visual language (Phase 02) and what the product actually does.

Don't choose a style because it's trending. Don't use dark mode merely to look premium — offer it when the usage context or user preference calls for it, and design it properly. If the user has brand guidelines or a design system, start from them; where they cause a usability or accessibility problem, show the evidence and propose the smallest change that fixes it.

### Visual references

Study **5–8 visual references from real products** when enough good ones exist. Don't restrict yourself to the same industry: exceptional products from other fields often show exactly the craft you need — a timetable's density, a newspaper's typographic hierarchy, a music app's handling of long lists. Real product sources (Pixlpin, public design systems, the products themselves, and Mobbin or Refero through the user's connector — see `02-product-flow-research.md` §4) show shipped screens at real density. Inspiration galleries (Godly, Awwwards, SiteInspire — see Phase 02) help for craft, though they are weak evidence for usability.

For each reference, investigate: (1) layout composition, (2) typography, (3) content hierarchy, (4) information density, (5) colour relationships, (6) component treatment, (7) interaction design, (8) use of whitespace, (9) navigation and (10) visual differentiation. Don't just collect screenshots: explain what makes the reference successful, which specific principles are worth adapting, and what isn't.

| Reference (product · screen) | Industry | Source and date viewed | What works, and why | Principle to adapt | What not to take |
|---|---|---|---|---|---|

The evidence rules apply here too. Analyse only what you actually saw: pages you rendered or browsed, screenshots the user gave you or that you could view, app-store screenshots, and public design-system documentation (which often documents type scales, colour and spacing precisely). If you could only read text about a product, analyse only what that text documents — never describe a visual design from memory as if you had looked at it. Note anything behind a login.

Never copy an existing product's complete visual identity. Adapt principles, not appearances.

### Creative resource exploration

Before you finalise the directions, explore resources and techniques beyond the conventional UI kit, following `07-resource-discovery.md` §1–6:
- Scan the categories this product actually needs: typography, textures, motion, data storytelling, shaders, sound and others.
- Identify **at least three creative opportunities** where an alternative resource or technique could improve the product, each tied to a screen or moment.
- Prototype the uncertain ones before proposing them.

The directions can use the promising opportunities, often as signature elements (§6.2 F). These are opportunities to investigate, not requirements to implement. None may cost usability, accessibility or performance.

## 6.2 Three distinct art directions

Don't go straight to a single direction. Develop **three genuinely different directions** wherever the scope allows — different design philosophies, not the same interface in three colourways.

Possible starting points, not templates — choose what suits this product: editorial minimalism · Swiss international design · modern neo-brutalism · contemporary enterprise · quiet luxury · data-driven precision · functional minimalism · neo-futurism · modernist typography · asymmetric grid systems · experimental information design · refined industrial aesthetics.

**Start from different worlds, not different colours.** Give each direction a different World line (VDI §3): the subject's own material culture, an unrelated field with the right discipline, or the standing exit. Keep the three as far apart as the brief allows. At Full depth, the direction round in `design-council.md` §4 can generate candidates in parallel, from independent agents.

Give each direction a short descriptive name, its **five direction lines** (VDI §3: product, character, world, moments, signature), and define:

**A. Colour philosophy** — colour relationships, background and surface treatment, accent usage, text contrast, semantic colours, the harmony type (VDI §5.5), and light and dark behaviour where relevant.

**B. Typography philosophy** — typefaces, typographic personality, heading structure, body text, labels and metadata, numeric typography, text density and readability.

**C. Layout philosophy** — grid system, alignment, content width, whitespace, information density, section composition, navigation placement.

**D. Component aesthetics** — buttons, inputs, dropdowns, tables, cards, tabs, navigation, filters, dialogs, data visualisation.

**E. Signature visual elements** — expand the Signature line: what makes the product recognisable beyond its logo, and where it appears. The creative opportunities are a good source.

**F. Principles** — three or four design principles the direction lives by, each with what it means and what it doesn't:

| Principle | This means | This doesn't mean |
|---|---|---|
| Numbers first | The key figures are the most prominent elements on the screen; labels support them | Decorative big numbers with no decision attached |
| Quiet until it matters | Neutral interface; colour reserved for status and the primary action | Everything grey and low-contrast |

**Are they genuinely different?** Imagine swapping the palettes between two directions. If they would then look alike, they are one direction in two colours. Real alternatives differ in at least three of: typography, grid and composition, density, component treatment, colour philosophy and signature element.

**Same problem, different expression.** All three solve the approved problem with the approved information architecture, content and functionality. Don't turn the exploration into three different product concepts.

**When the user asked for a specific look** (their colours, a gradient, "make it feel like X"), make one direction that look done as well as it can be done. If research raises a usability or positioning concern about it, make another direction the research-supported alternative and compare them openly (§6.4). Never silently replace the user's preference, and never silently comply against the evidence.

## 6.3 Real visual explorations — not written descriptions

This is the heart of the phase. Mood words like "clean, modern, bold" mean something different to everyone; the user needs to **see** the differences, not imagine them.

For each direction, build at least one representative sample screen: a high-priority screen from the approved screen inventory — usually the one users spend the most time on, or the one that decides whether the product succeeds. Each sample shows the real information architecture, realistic content, the typography, colour system, component styling, navigation, layout composition, information hierarchy, and the main interactive elements (with hover and focus states visible).

Keep the screen, content and functionality identical across the three samples so the comparison is fair: only the visual direction changes. Use realistic, domain-plausible content — long names, realistic amounts and dates, an edge case or two — and label illustrative data as illustrative.

Samples are explorations, not production. Build one screen per direction, to a quality that lets the user judge typography, colour, density and components, and don't extend them to other screens before Gate 2.

Before building, score each sample's plan with the six-axis critique in `design-decisions.md` §11. Every sample is built with the decision checks in `design-decisions.md` and the craft in VDI, and follows the anti-AI-design rules (Phase 08) and the default-avoid list. For icons, use a candidate family that isn't on the list, or a few purposeful inline SVGs; the final family is confirmed in Phase 07. Measure the contrast of each sample's palette. Build and check each sample with the implementation workflow at exploration quality (`implementation-workflow.md`): render it at desktop and mobile widths, look at the result before presenting it, and critique what you see, not what you intended. If you can't render, say so.

Where the samples go:
- **Code project or Claude Code:** `design/explorations/direction-a-[name].html`, `direction-b-[name].html` and `direction-c-[name].html` — standalone, no build step — plus `design/explorations/index.html` linking the three with a one-line summary of each, so the user can open and compare them in a browser.
- **claude.ai:** an artifact per direction, or one artifact with a switcher between the three.
- **Claude Design:** the three versions of the same screen side by side on the canvas.
- **Figma** (when connected and wanted): three frames side by side.
- **No file or artifact tools:** give each sample as a self-contained HTML block the user can save and open, and tell them that's how to view it.

## 6.4 Colour architecture

Go beyond a primary, a secondary and an accent colour. Ground colour in the product's purpose, industry, brand, the psychology and context of use, and the research — not habit — and define a complete architecture:
- Brand colours
- Primary and secondary action colours
- Background hierarchy (page and sections) and surface hierarchy (raised, sunken, overlay)
- Border hierarchy (subtle dividers, component boundaries, strong borders)
- Typography colours — primary, secondary, disabled, and text on coloured backgrounds
- Interactive state colours — hover, pressed, selected, focus, disabled
- Status colours — success, warning, error and information, each with text, background and border variants
- A data-visualisation palette if needed — distinguishable for people with colour-vision deficiencies, and never the only way to tell series apart
- Light and dark values, where relevant

Build tonal scales for the main hues, so hover, pressed and subtle-background states come from the system instead of ad-hoc tints. Generate them with `scripts/palette.py` from the brand or direction's seed colour (`--status --dark` adds status and dark roles, `--css` prints tokens), then adjust by eye in the sample. The rules for ramps, the brand fill step, neutrals and harmony are in VDI §5. Always give **hex values**, and record the seed and flags so the palette can be regenerated.

| Token | Hex | Role | Used on / with | Measured contrast |
|---|---|---|---|---|
| `--color-text` | #26221E | Primary text | `--color-bg` #FBFAF8 · `--color-surface-sunken` #F1EEE9 | 15.13:1 · 13.64:1 |
| `--color-border-strong` | #8C877F | Input outlines | `--color-surface` #FFFFFF | 3.56:1 — passes for UI boundaries (3:1), fails as text (4.5:1) |

Show the colours working in the real screens — the samples — and note where each accent appears and why ("accent only on the primary action and the selected row").

At Gate 2, show the full architecture for your recommended direction and the core palette, with its key pairs measured, for the other two. Complete the architecture for whichever direction, or combination, the user approves.

### When the user has requested specific colours or an aesthetic

Investigate whether the requested look supports the intended experience. If research points elsewhere — for example, a purple-blue gradient requested for a product whose users need restraint, trust and professionalism — explain the conflict and present both directions. Don't silently override the user's preference, and don't silently comply against the evidence either:

| | Your requested direction | Research-supported alternative |
|---|---|---|
| What it is | | |
| What it supports | | |
| Risks and costs | | |
| Accessibility (measured contrast) | | |
| Where it could still work | | |

Give your recommendation and let the user make the final decision. Then implement their choice as well as it can be done — for example, keeping their gradient for one brand moment instead of every surface, if they agree.

### Accessibility of colour

- Use **WCAG 2.2 Level AA** as the baseline. When the project starts, check https://www.w3.org/WAI/standards-guidelines/wcag/ for the current version, and ask whether a legal requirement applies (for example the ADA in the US, the European Accessibility Act via EN 301 549 in the EU, or Section 508 for US federal work). WCAG 3 was still a working draft when this skill was written and does not replace WCAG 2. Content that meets 2.2 AA also meets 2.1 AA.
- **Text contrast** ≥ 4.5:1. **Large text** (≥ 24 px regular, or ≥ 18.66 px bold) ≥ 3:1 (SC 1.4.3).
- **Non-text contrast** ≥ 3:1 against adjacent colours for UI component boundaries, focus indicators, icons and chart elements needed to understand the content (SC 1.4.11).
- **Don't use colour as the only way to communicate status or meaning.** Add text, an icon, a pattern or position (SC 1.4.1).
- Check every text/background pair you define, in every theme and in every exploration, with `scripts/contrast_check.py` (`--matrix palette.json` checks a whole palette at once). Record the ratios in the visual direction document.

## 6.5 Typography and editorial hierarchy

Typography is a major part of the visual identity, not a font-picking exercise. Choose typefaces for the product's personality, readability and information density — not popularity. If you choose a ubiquitous typeface (Inter, Roboto and the like), have a reason beyond "it's the default". Use free, commercially usable typefaces unless the user has licensed others, and check each licence: most Google Fonts families use the SIL Open Font License, while Fontshare uses its own free licence — verify each family.

Explore typography in the interface itself — in the samples, and in a short specimen set in real content (a table row with a long name, an amount, a date, a percentage) — rather than as a list of font names.

Define every role:

| Role | Family | Size | Weight | Line height | Letter spacing | Notes |
|---|---|---|---|---|---|---|
| Display | | | | | | Only where a screen has a genuine display moment |
| Page title | | | | | | |
| Section heading | | | | | | |
| Subheading | | | | | | |
| Body | | | | | | |
| Supporting text | | | | | | |
| Field label | | | | | | |
| Navigation | | | | | | |
| Table header | | | | | | |
| Table data | | | | | | |
| Numeric data | | | | | | Tabular figures |
| Caption | | | | | | |
| Microcopy | | | | | | |

Also specify, using the values in VDI §6:
- **Families and weights**, with the reason for each family.
- **Scale:** the ratio for each surface mode, and fluid sizes for display.
- **Metrics:** measure, line heights, tracking, and the space around headings.
- **Numerals:** tabular figures where numbers align or change; clear differences between 0/O and 1/l/I; a tabular or mono option for codes and IDs.
- **Data-heavy products:** test the scale at real density, with worst-case content.
- **Practicalities:** language and character support, licence, loading strategy and the fallback stack.

Sources to explore — verify each licence: Fontshare, Google Fonts, Velvetyne, Fontsource (self-hosting packages), Bunny Fonts, Collletttivo, The League of Moveable Type, Atkinson Hyperlegible (designed for legibility). Links are in `07-resource-discovery.md`.

## 6.6 Layout and composition

Don't fall back on conventional layouts by default. Choose each screen's composition for its purpose, from strategies such as: asymmetric layouts · split layouts · editorial grids · layered information hierarchy · dense functional layouts · spatial grouping · horizontal and vertical content flows · contextual navigation · variable-width sections · sticky elements · adaptive content regions · intentional whitespace · progressive disclosure.

The aim isn't to make every screen experimental; it's to find the most appropriate composition for the user's task. An analytics dashboard, a CRM table, an onboarding flow and a checkout have different jobs and shouldn't automatically share a layout. Each screen gets its own composition logic inside one unified design language.

For each key screen type, write a short composition note: grid and columns, content width, regions and their priority, what is sticky, what is progressively disclosed, density, and how it adapts on small screens.

## 6.7 Design system architecture — after Gate 2

Once the direction is approved, turn it into the foundation Phase 07 builds on.

**Design tokens:** colour · typography · spacing (a 4- or 8-based scale) · radius (two or three values, each with a defined use) · border · elevation (only where it shows layering) · motion (named by purpose, such as `state-change` and `surface-enter`, with durations and easings from VDI §10) · grid and layout (breakpoints, columns, container widths) · icon sizes. In code, use CSS custom properties or the project's theming system; the W3C Design Tokens Community Group format works well for interchange.

**Component foundations,** for the components the screens actually need: buttons · input fields · select menus · search · navigation · tabs · tables · cards · badges · tooltips · dialogs · drawers · toasts · pagination · date pickers · filters. The list is a checklist, not a quota. Don't create components for the sake of having a library: every component needs a clear usage context.

**Component variants,** where they're used: primary · secondary · tertiary · destructive · disabled · selected · compact · expanded.

Keep components visually and behaviourally consistent. Their full states are designed in Phase 07 (§7.7). In a code project, write this up in `design/06-design-system.md` alongside the tokens file.

**DESIGN.md.** Also write the system as a `DESIGN.md` at the project root, so later agents and design tools apply it without this conversation. Use the open DESIGN.md format (`google-labs-code/design.md`, version alpha): YAML front matter with the tokens, then Markdown sections in this order, omitting any that don't apply:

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

**Stop here.** Present:
1. The visual design audit
2. The visual reference analysis
3. The three art directions (or why there are fewer)
4. The sample screens — links, or the artifacts themselves
5. The colour architecture
6. The typography exploration
7. The layout exploration
8. Component styling
9. The creative opportunities: at least three, each with its costs and your recommendation (`07-resource-discovery.md` §5)
10. The council's ranking and the director's notes, when a direction round ran (`design-council.md` §4), or a note that it ran in-thread
11. The proposed design tokens
12. Your recommended direction and the reasoning behind it

Compare the directions honestly:

| | A — [name] | B — [name] | C — [name] |
|---|---|---|---|
| The philosophy in one sentence | | | |
| Strengths | | | |
| Weaknesses and risks | | | |
| Fit with the research and the users' tasks | | | |
| Accessibility (measured) | | | |
| Implementation effort | | | |

Recommend one, with reasons drawn from the research, the users' tasks and the principles — the final direction should be a deliberate design decision, not your default taste. Recommend the direction a strong design lead would fight for, not the safest average of the three, as long as the research supports it. Then ask the user to choose a direction, request changes, or combine elements from several. If they combine, check that the parts still work together (typefaces and palettes interact), update the sample to show the combination, and confirm it before building.

If you already know which significant libraries the recommended direction needs (for example, a data grid for a table-heavy product), you may include the resource shortlist from `07-resource-discovery.md` so both can be approved at once.

Don't start full screen production until the direction is approved. Record the decision, the alternatives and the reasons in the decision log.

## Output: visual direction document

```markdown
# Visual direction — [project]
## Visual design audit — what the product must communicate; personality and what it is not (with the research behind it); the surface modes; the rut
## Visual references — table, and the principles worth adapting
## Creative opportunities — at least three: where, what each replaces, what it does for the user, techniques or resources, costs and risks, recommendation
## Art directions — A, B, C: direction lines, colour, typography, layout, components, signature elements, principles
## Sample screens — links or artifacts
## Comparison and recommendation
## Your requested direction vs the research-supported alternative (if they differ) — decision needed
## Colour architecture — roles, tonal scales, tokens with hex values, light/dark, measured contrast
## Typography — families, licences, role table, numerals, loading
## Layout and composition — notes per key screen type
## Component styling
## Proposed design tokens
## Decisions I need from you
```

After approval, add the design-system foundation and DESIGN.md (§6.7).
