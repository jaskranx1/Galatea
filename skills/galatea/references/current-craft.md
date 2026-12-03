# Current craft

**Use it when** you set a visual direction (Phase 06), build or review a screen (Phase 07, Quick visual changes), or meet an idiom on the "Allowed when executed well" list in `08-anti-ai-design.md`. This file owns the target: the principle, the benchmark products, the current conventions and the execution table. Exact values stay in `visual-design-intelligence.md` (VDI).

## Contents
1. The principle
2. Benchmark products
3. Current conventions
4. The execution table

## 1. The principle

**Be current by default, and distinctive in the signature.**
- About 90% of the interface follows current conventions (§3), executed precisely. Users already know them; doing them well is most of the craft.
- One element per product is pushed hard: the signature (VDI §3), chosen in `06-visual-direction.md`, "Going beyond average". It's type, layout, colour, an interaction or motion, never added decoration.
- Idioms rarely make a screen look generated; careless execution does. The same idiom can look either way (§4).
- Avoiding tells is not a target: bans alone lead back to pre-2015 flat design. Aim at the benchmarks.

## 2. Benchmark products

Checked 3 December 2026. Refresh every three to four months: confirm each product is still current, replace any that has gone stale, and update the date.

| Product | The one thing to learn |
|---|---|
| [Linear](https://linear.app/now/behind-the-latest-design-refresh) | The chrome steps back so content leads: a dimmer sidebar, warmer low-chroma greys, softer separators, fewer and smaller icons, density kept (refresh of March 2026) |
| [Vercel dashboard](https://vercel.com/geist/colors) (Geist) | Every colour step has one job: 1–3 component backgrounds, 4–6 borders, 7–8 high-contrast backgrounds, 9–10 text and icons |
| [Raycast](https://manual.raycast.com/action-panel) | Every action shows its shortcut beside it, so people learn to skip the menu (Raycast 2.0, August 2026) |
| [Stripe Dashboard](https://stripe.com/blog/accessible-color-systems) | Contrast built into the colour scale: any two steps five or more apart pass for small text. Described in 2019; whether today's Dashboard still follows it `needs checking` |
| [Notion](https://www.notion.com/blog/updating-the-design-of-notion-pages) | Spacing set by the neighbouring block: consecutive list items get less padding, so they read as one group (March 2026) |
| [Framer](https://www.framer.com/blog/framer-3/) | Controls appear where the request is made: its AI agent answers a visual change with live design controls in the chat (Framer 3.0, June 2026) |
| [Things 3](https://culturedcode.com/things/blog/2025/09/things-for-os-26/) | Restraint with a new material: glass on a few buttons and a touch in the sidebar, none on the content |
| [Apple Liquid Glass](https://developer.apple.com/design/human-interface-guidelines/materials) (iOS 26 and later) | Glass is a layer for controls and navigation, never for content; control corners stay concentric with their container; the glass adapts when people reduce transparency or increase contrast |
| [Material 3 Expressive](https://developer.android.com/reference/kotlin/androidx/compose/material3/MotionScheme) | Motion split by property: spatial springs for position, size and shape; effects springs for colour and opacity, which never overshoot. Expressive motion for hero moments, standard for routine ones |

Open the product and study the screen closest to yours; use it in the comparison loop (`implementation-workflow.md` step 5) when no closer reference exists. Take the craft, never the identity (`reference-taste.md` §8).

## 3. Current conventions

What a current, well-crafted interface does by default (checked 3 December 2026). Values are in VDI.

| Area | Convention | Values |
|---|---|---|
| Type | A variable font; display tracked tighter as it grows; a 4–5 step scale in app UI, each jump visible | VDI §6 |
| Surfaces | Layered neutrals; a 1 px border plus a soft tinted shadow on raised and floating surfaces; blur only on floating chrome, with a solid fallback | VDI §8 |
| Shape | A concentric radius set that grows with element size | VDI §8 |
| Motion | Springs without bounce, or ease-out, on panels, sheets and dialogs; instant for actions repeated all day | VDI §10 |
| Details | On Operate surfaces, a command palette on ⌘K (Ctrl K elsewhere), as in Linear, Vercel, Raycast, Notion and Framer, with each action's shortcut shown beside it. A designed dark appearance. Designed empty, loading and error states | VDI §5.6, §11 |

## 4. The execution table

The same idiom can look AI-generated or crafted. Build the crafted version; if it doesn't fit the direction, leave the idiom out.

| Idiom | AI-generated version | Crafted version |
|---|---|---|
| Gradient and glow | A purple-blue wash behind the hero; orbs, aurora or mesh blobs; coloured glows around cards | A barely visible tonal shift on one surface, like light: about 0.02–0.04 OKLCH L. A glow only on something that emits light, such as a live indicator |
| Glass and blur | Every card blurred | Only floating chrome (toolbar, menu, sheet), with a solid fallback and text contrast measured over what passes beneath (VDI §8) |
| Cards | A grid of identical cards with icons in tinted circles | Grouping by spacing; a card only when the item is an object you act on: open, drag, select or compare |
| Type | Inter at one weight, a huge centred hero | A chosen display face, a clear scale, left-aligned; headings sized to their rank, so content starts above the fold (VDI §6) |
| Radius | 16 px on everything | A small concentric set by element size (VDI §8) |
| Colour | The accent everywhere; a framework's default palette; decorative side stripes and status dots | About 90% neutrals, the accent on the one main action, ramps built for this product (VDI §5). A stripe or dot only where it marks a state the user acts on, with a text label too |
| Bento grid | Equal tiles filled with decoration; logo marquees; cards that tilt on hover | Tiles sized by content importance, each with real content: a screenshot, a real figure, a working control. Logos static and in one tone |
| Copy | "Supercharge your workflow"; "New" and BETA badges as decoration | Real product words and realistic data (DDI §7); a badge only when it's true and useful |
| Eyebrows and all-caps labels | A tracked eyebrow over every heading; `A · B · C` meta lines; `Learn more →` everywhere; 01–03 markers on things that aren't steps | All caps at one level only, such as table headers, at 11–12 px with +0.05 to +0.12em tracking (VDI §6.3). An eyebrow only when it says something the heading doesn't. Numbers only on real sequences. Links name their destination |
| Mono labels | Mono on labels, dates and numbers to look technical | Mono only for code, identifiers, shortcuts and file names; numbers in the text face with tabular figures (VDI §6.4) |
| Pill buttons | Pills on every button, beside square cards | Either a capsule system used throughout (buttons, inputs, chips), like iOS 26's capsule controls, or pills only for small controls and tags (VDI §8) |
| Dark mode | The light theme inverted: near-black, saturated accents, chosen to look premium | Designed: raised surfaces lighter, accents about 15% less vivid, every pair measured again; offered from the context of use, with `color-scheme` set (VDI §5.6) |
| Motion | Fade-up on every section; hover lifts on every card; pulsing badges; bounce on routine state | Motion by frequency: none on actions repeated all day; a spring or ease-out on panels and dialogs; bounce only at the end of a gesture; one orchestrated moment per page (VDI §10) |
| Illustrations | Generic flat people, 3D blobs and isometric scenes from a kit | Real material first: the product in a telling state, real photos, real data. Illustration only in a style made for this product (VDI §9.2) |

Component and icon libraries: their default look is the AI-generated version of the Type, Radius, Colour and Cards rows. Policy: `07-resource-discovery.md` §7.
