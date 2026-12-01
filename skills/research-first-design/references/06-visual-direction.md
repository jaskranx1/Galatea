# Phase 06 — Visual direction & design strategy

**Goal:** establish one coherent visual language before designing individual screens.
**Output:** a visual direction document — personality, colour system, typography, design principles and draft tokens — presented at Gate 2 together with the library shortlist.

Only start this phase after the user has approved the experience structure (Gate 1).

## 1. Brand and visual expectations

Consider the product personality, target audience, industry, brand identity, business positioning, user expectations, existing design assets (brand guide, design system, tokens in the codebase), the visual language of competitors (from Phase 02), and what the product actually does.

Decide how it should feel — professional, friendly, minimal, playful, premium, technical, enterprise-focused, editorial, futuristic, creative — in two or three words, plus what it must *not* feel like. For example: "calm, precise, trustworthy — not playful, not flashy". Each word should trace back to research: who the users are and what they need to feel in order to act.

Don't choose a visual style because it's trending. Don't use dark mode merely to make an interface look premium — offer it when the usage context or user preference calls for it, and design it properly.

If the user has brand guidelines or a design system, start from them and work within them. Where they cause a usability or accessibility problem, show the evidence and propose the smallest change that fixes it.

## 2. Colour

Develop the colour system from the product's purpose, industry, brand and research findings — not from habit.

Define roles, not just swatches:
- Primary, secondary and accent colours
- Background and surface colours (including raised and sunken surfaces)
- Text colours — primary, secondary, disabled, and text on coloured backgrounds
- Border and divider colours
- Semantic colours — success, warning, error and information, each with text, background and border variants
- A data-visualisation palette if needed — distinguishable for people with colour-vision deficiencies, and never the only way to tell series apart
- Light and dark mode values, where relevant

Build tonal scales for the main hues, so hover, pressed and subtle-background states come from the system instead of ad-hoc tints. Defining colours in OKLCH makes even lightness steps easier; provide hex values as well for tools that need them.

### When the user has requested specific colours

Investigate whether the requested colours support the intended experience. If research points elsewhere — for example, a purple-blue gradient requested for a product whose users need restraint, trust and professionalism — explain the conflict and present both directions. Don't silently override the user's preference, and don't silently comply against the evidence either:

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
- Check every text/background pair you define, in every theme, with `scripts/contrast_check.py` (`--matrix palette.json` checks a whole palette at once). Record the ratios in the visual direction document.

## 3. Typography

Select typography for the product's personality, readability and information density — not popularity. If you choose a ubiquitous typeface (Inter, Roboto and the like), have a reason beyond "it's the default".

Evaluate and specify:
- **Heading, body and UI fonts.** One family is often enough; two is the usual maximum.
- **Numeric readability.** Tabular figures for tables and changing numbers; clear differences between 0/O and 1/l/I; a monospaced or tabular option for codes and amounts.
- **Font weights** — use few.
- **Line heights** — body text around 1.4–1.6; headings tighter.
- **Letter spacing** — tighten large headings slightly if needed; don't track body text.
- **Responsive typography** — a modular type scale with fluid sizes (e.g., CSS `clamp()`); headings sized to their place in the hierarchy, not to fill space.
- **Practicalities** — language and character support, licence, loading strategy (subsetting, `font-display`, self-hosting vs CDN) and the fallback stack.
- Text must survive 200% zoom and user text-spacing overrides (SC 1.4.4, 1.4.12).

Sources to explore — verify each licence: Google Fonts, Fontsource (self-hosting packages), Bunny Fonts, Fontshare, Velvetyne, Collletttivo, The League of Moveable Type, Atkinson Hyperlegible (designed for legibility).

## 4. Visual design principles

Write 4–6 principles specific to this product, each with what it means and what it doesn't mean. They guide the whole interface and settle arguments later.

| Principle | This means | This doesn't mean |
|---|---|---|
| Numbers first | The key figures are the most prominent elements on the screen; labels support them | Decorative big numbers with no decision attached |
| Quiet until it matters | Neutral interface; colour reserved for status and the primary action | Everything grey and low-contrast |

Common principles to adapt (not copy): clear information hierarchy, intentional whitespace, consistent spacing, purposeful typography, meaningful interactions, strong contrast, minimal visual noise, predictable navigation, accessible controls, consistent component behaviour.

Create one coherent visual language rather than styling every screen independently.

## 5. Design tokens

Express the direction as tokens so every screen uses the same values: colour roles, a spacing scale (e.g., 4- or 8-based), the type scale, corner radii (two or three values, each with a defined use), border widths, elevation (only where it shows layering), motion durations and easings, breakpoints, container widths and icon sizes. In code, use CSS custom properties or the project's theming system; the W3C Design Tokens Community Group format works well for interchange.

## 6. Output: visual direction (presented at Gate 2)

```markdown
# Visual direction — [project]
## Personality — and what it is not (with the research it comes from)
## Colour system — roles, tonal scales, light/dark, measured contrast table
## Your requested direction vs the research-supported alternative (if they differ) — decision needed
## Typography — families, scale, numerals, loading, licence
## Visual design principles
## Design tokens (draft)
## Library shortlist (Phase 07, step 1)
## Decisions I need from you
```

Present it, list the decisions with your recommendation for each, and wait for approval before building screens.
