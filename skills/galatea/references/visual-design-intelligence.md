# Visual design intelligence (VDI)

**Use it whenever the interface's look is decided or changed:** the Phase 06 directions and samples, every Phase 07 screen, Quick-depth visual changes, and visual reviews.

People judge a product by what they see before they understand what it does. Visual quality therefore has the same priority as research: a well-researched product that looks generic or unfinished loses the trust the research earned. This file decides how the interface looks and feels, with exact values where values help.

## What this file owns

| Concern | Owner |
|---|---|
| How it looks and feels: ambition, the rut, direction lines, colour, type, space, surfaces, icons, imagery, motion, browser surfaces, visual QA lenses | This file |
| What to build and why: purpose, hierarchy, composition choice, component structure, density, cognitive load, interaction, writing, the decision record | `design-decisions.md` (DDI) |
| The tells, their tiers and waivers, and the calibration list | `08-anti-ai-design.md` |
| The build loop: render, inspect, list defects, fix, re-render | `implementation-workflow.md` |
| Independent review and multi-agent reasoning | `design-council.md` |
| What each phase produces, and the gates | The phase files |

The values below are defaults for when the project has none. A brand guide, an approved direction or an existing design system overrides them. Record each override in DESIGN.md.

## Contents
1. Set the ambition by surface mode
2. Name the rut
3. Write the direction lines
4. Where the richness goes
5. Colour
6. Typography
7. Space and rhythm
8. Surfaces, depth and shape
9. Icons and imagery
10. Motion
11. Browser and system surfaces
12. Visual QA lenses
13. Scale it to the depth

## 1. Set the ambition by surface mode

Choose a mode for each surface before choosing any style. The mode sets how bold the visual expression can be.

| Mode | Typical surfaces | What leads | Where boldness goes | Motion budget | Typical failure |
|---|---|---|---|---|---|
| **Operate** | Apps, dashboards, admin, tools used daily | Precision, scanning speed, clear state | Typography, data presentation, one signature interaction | Feedback only, under 200 ms | Marketing heroes, big cards and display type inside a work tool |
| **Read** | Docs, articles, help, long reports | Measure, rhythm, type | The type itself; one figure or diagram style | Almost none | Cramped measure, small body text, decorative chrome |
| **Persuade** | Marketing and landing pages, pricing, sign-up | One idea per section, proof, the action | One signature moment: the hero, a product demonstration, a typographic statement | One orchestrated moment | The template page: hero, three cards, testimonials, call to action |
| **Experience** | Games, portfolios, campaigns, brand moments | Atmosphere and the subject | The whole canvas | Rich, with a reduced-motion path | Effects that hide the content or the controls |

- Choose the mode per surface, not per product. One SaaS product usually has a Persuade site and an Operate app.
- When a surface mixes modes, such as a pricing page inside an app, the mode of the user's task wins.

## 2. Name the rut

Before any direction, write down the page every generator would make for this brief, in two or three lines. Then write its predictable opposite: the "different" version everyone also reaches, such as going dark with a neon accent. Set both aside. They are the baseline to beat, not candidates.

Check the rut against the calibration list in `08-anti-ai-design.md`: the current looks generators fall into when told to avoid generic design.

**The standing exit.** The category standard, played straight and executed superbly, is a legitimate destination when research shows users rely on it. Choose it on purpose, say so, and make the craft visibly better than the default. The signature then lives in typography, data presentation or interaction rather than novelty.

## 3. Write the direction lines

Write every direction as five lines before drawing anything. Phase 06 §6.2 uses them to define each art direction.

| Line | What it states | Rules |
|---|---|---|
| **Product** | What it is, for whom, and the job, in one sentence | From the approved problem statement |
| **Character** | Two or three concrete words, plus what it is not | Banned, because they describe every product: clean, modern, sleek, minimal, premium, intuitive, seamless. Prefer words with a material sense: "ledger-precise", "workshop-warm", "broadsheet-dense" |
| **World** | Where the visual language comes from: the subject's own materials, tools, places and printed matter | From the audience's culture and the subject, never the product category. Borrow discipline, not costume: a timetable's density, a map's legend. On Operate surfaces, never dress the interface as the audience's own tools, like a fake terminal for developers |
| **Moments** | The one to three places where the design gets richer | Each tied to a screen and a reason from research |
| **Signature** | The one thing a user would remember and recognise | A typographic treatment, a data presentation, an interaction or a composition. Never decoration added to look different |

Example, for an expense-approvals tool:

```
Product: an approvals queue for finance leads who clear 40–80 claims a day.
Character: ledger-precise, unhurried, plain-spoken. Not playful, not corporate blue.
World: double-entry ledgers and bank statements: ruled lines, tabular figures, marginal notes.
Moments: the amount and policy check on each claim; the cleared-queue end state.
Signature: amounts as the typographic anchor of every row, with policy notes set in the margin.
```

## 4. Where the richness goes

- **Quiet chrome.** Navigation, toolbars, settings and table structure stay quiet: neutral surfaces, one accent, hairlines.
- **Rich moments.** The moments named in the direction lines get the colour, scale, imagery and motion.
- **One bold place per view.** Spend boldness once. One bright element per view.
- **Remove one accessory.** Before finishing a view, remove one decorative element. If nothing is lost, leave it out.
- **Commit inside a moment.** When torn between a refined and a committed version of a moment, commit. Never commit in the chrome.

## 5. Colour

### 5.1 Structure

- One neutral ramp carries 80–90% of the interface.
- One accent ramp. The accent covers about 5% of any view and 8% at most, unless the direction is declared colour-led.
- Zero to four status ramps: danger, warning, success, info. Each sits at least 15° of OKLCH hue from the accent, and each status also carries an icon or text.
- A data-visualisation palette only when charts exist. Series stay distinguishable without colour.
- Each ramp has 11 steps, 50–950. Typical roles, to confirm with the scripts:

| Steps | Role |
|---|---|
| 50–100 | Page and subtle backgrounds, selected-row tints |
| 200–300 | Hairlines, dividers, disabled fills |
| 400–500 | Strong borders, input outlines (measure 3:1), icons |
| 600–700 | Solid fills with text, links, focus rings |
| 800–950 | Text, dark surfaces |

### 5.2 Build ramps in OKLCH

Generate them with `scripts/palette.py`, then adjust by eye in a rendered screen:

```
python3 scripts/palette.py "<brand colour>" --status --dark
```

Ramp properties:
- **Lightness** is even in OKLCH L: steps 50–200 about 0.04–0.05 apart, mid-ramp 0.07–0.10. Drop a step when two neighbours differ by less than 0.03. Both ends stop short of pure white and black.
- **Hue** stays constant along a ramp.
- **Chroma** peaks mid-ramp and falls toward both ends.
- **Across hues**, match lightness exactly at each step and vividness relatively: the same share of each hue's maximum chroma.
- **Interpolate** in OKLab or OKLCH, never sRGB or HSL. HSL lightness is not perceptual: HSL yellow and blue at 50% differ hugely in brightness.
- **Audit before adding.** List every colour in use and collapse near-duplicates (palette.py's ΔE under 2). Report the merges before changing anything.

### 5.3 The brand colour

- The brand colour takes the solid-fill step. If 4.5:1 text fails on it, fills use the next step that passes, and the exact brand colour stays for large display moments. Say so in DESIGN.md.
- Never quietly darken or brighten the brand itself. Example: white text on #3b82f6 measures 3.68:1, so fills use the 600 step.
- Decide whether the brand value is **pinned** exactly at its step or **snapped** to the ramp, and record which.
- Yellow, amber and lime brands take dark text on the vivid step. Darkened for white text, they turn brown or olive.

### 5.4 Neutrals

- Tint neutrals toward the accent hue, or a deliberate warm or cool, at OKLCH chroma 0.005–0.02. Untinted greys beside a coloured accent often look unfinished.
- Keep the light end very lightly tinted: a strong tint on the page background reads as a colour, not a neutral.
- Avoid #000 for text and dark surfaces. Pure white is fine for raised surfaces and paper when chosen deliberately.

### 5.5 Harmony, mood and meaning

**Colour properties.** Hue is the colour family. Value is lightness. Saturation (chroma) is intensity. Temperature is warm or cool. In an interface, value carries hierarchy, chroma carries attention and temperature carries mood. Most colour changes are value or chroma decisions: decide the hue once.

| Harmony | Hues | Use it in an interface for |
|---|---|---|
| Monochromatic | One hue in many values | Chrome and calm product UI: the safest base, plus a status set |
| Analogous | Neighbours, about ±30° | Gentle mood shifts across sections; illustration |
| Complementary | Opposites, 180° | One accent against a field of its opposite. Sparingly: full-strength complements vibrate side by side |
| Split complementary | The base plus the two neighbours of its complement, ±150° | A softer two-accent scheme: an accent and a secondary highlight |
| Triadic | Three, 120° apart | Data series, illustration, brand moments. Too loud for chrome |
| Tetradic | Four: two complementary pairs | Rich illustration and categorical data. Let one hue dominate |

- These come from the painter's red-yellow-blue wheel. Compute them in OKLCH (`palette.py --harmony`), and judge the result rendered: OKLCH angles differ from both the painter's wheel and HSL.
- Harmony describes the palette, not the interface. Whatever the harmony, the chrome stays neutral plus one accent (§4).
- Use light tints for backgrounds and darker shades for text and actions. Several bright colours together overwhelm: add a neutral, or lower the value of all but one.

**Mood vocabulary.** Monochromatic, romantic, playful, vibrant, neutral, tranquil and seasonal are useful words for describing a direction's colour feeling at Gate 2. Use them as vocabulary, never as a lookup table.

**Associations are not laws.** "Dark blue reads as reliable" depends on culture and context. Picking the category's hue (blue for finance and software, green for health) produces the sameness this skill avoids. Derive colour from the World line, the brand and the context of use. Then check what the colour signals to this audience and culture.

### 5.6 Dark appearance

- Design it; don't invert it. Raised surfaces get lighter, and elevation comes from lightness steps because shadows show less.
- Reduce accent vividness by about 15% and measure every pair again.
- Use the neutral ramp's dark end, not #000, for large surfaces. Keep body text slightly below pure white.
- Choose light or dark from the usage context and user preference, never from the category ("developer tools are dark").
- Set `color-scheme` so native controls and scrollbars match.

### 5.7 Measure

Every text pair reaches 4.5:1; large text and UI boundaries 3:1; in every theme (`scripts/contrast_check.py`). Colour is never the only signal.

## 6. Typography

### 6.1 Families

- One family is often enough. Two is usual: display and text. Three is the maximum, and the third is mono only when code, figures or measurements are content.
- Choose for the World line and the reading conditions, not popularity.
- A default face (Inter, Roboto, Arial, the system stack) needs a stated reason. On Operate surfaces, legibility and a native feel can be that reason; record it in the decision log.
- A system or default face as the display face of a Persuade surface is a Reflex tell.
- Before choosing, check the licence, language coverage, weights, true italics and tabular figures.

### 6.2 Scale and size

| Mode | Scale ratio | Body text |
|---|---|---|
| Operate | 1.125–1.2 | 14–16 px; 13 px in dense tables |
| Read | 1.2–1.25 | 17–20 px |
| Persuade and Experience | 1.25–1.5 for display | 16–18 px; fluid display with `clamp()`, capped near 6rem |

- Running text never under 12 px. Functional labels never under 11 px.
- Size headings to their place in the hierarchy, not to fill space.

### 6.3 Metrics

- **Measure.** Prose 45–75 characters per line, 65ch by default. Ledes and captions from about 28ch.
- **Line height.** Body 1.45–1.65. UI labels 1.2–1.4. Headings 1.05–1.25, tighter as size grows. Uppercase display at least 1.0.
- **Tracking.** Body and UI text 0. Display may tighten to about −0.02em, never past −0.04em. Track only true small caps or deliberate uppercase.
- **Weights.** Few. App UI: regular and medium, plus semibold for headings if needed. No bold paragraphs.
- **Space around headings.** At least twice as much above a heading as below it.

### 6.4 Numbers and details

- Use tabular figures (`font-variant-numeric: tabular-nums`) in tables, prices, timers and anything that updates.
- Right-align amounts, with consistent decimals.
- Use curly quotes and apostrophes, a real ellipsis (…), en dashes in ranges (9–17), and non-breaking spaces between a number and its unit.
- Set `text-wrap: balance` on headings and `text-wrap: pretty` on body text.
- Load fonts with subsetting and `font-display: swap`, preload only the critical face, and use a metric-matched fallback to limit layout shift.
- Text survives 200% zoom and user text-spacing overrides (WCAG 1.4.4, 1.4.12).

### 6.5 Avoid

One accented word in a heading · tracked all-caps labels and eyebrows · mono as costume · numbered section markers for things that aren't a sequence · headings so large they push the content below the fold. The tiers and fixes are in `08-anti-ai-design.md`.

## 7. Space and rhythm

- **Base unit** 4 px. Scale: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128.
- **Proximity.** Space inside a group is clearly smaller than space between groups: at least 1.5–2 times.
- **Padding.** Compact controls 8–12 px. Cards and panels 16–24 px. Page edges 16 px on phones, 24–32 px on desktop.
- **App rows.** Navigation items 32–36 px tall. Table rows 36–44 px, or 28–32 px when dense. Touch targets 44 px.
- **Section rhythm.** Operate surfaces 24–48 px between groups. Persuade surfaces 96–160 px between sections, varied, never every gap identical.
- **Containers.** Prose is capped by its measure. Marketing content is capped at 1200–1520 px and centred. Data workspaces may use the full width.
- **Separation.** Vary how sections separate: whitespace, a hairline, a tinted band, a surface. Don't separate every section the same way.

**Robustness**, so the look survives real content:
- Grid tracks use `minmax(0, 1fr)`; flex children holding text get `min-width: 0`.
- Full-height areas use `dvh` or `svh`, never `vh`.
- Headings with long words get `overflow-wrap: break-word`.
- No fixed heights on text containers.
- No horizontal scrolling at any width from 320 px up. Fix the cause; `overflow-x: clip` on the page is a last resort.

## 8. Surfaces, depth and shape

- **Declare elevation once.** A few levels (page, raised, overlay, modal), each with one purpose.
- **Borders draw structure; shadows show elevation.** Don't use both at full strength on one element.
- **Hairlines.** 1 px at about 6–10% opacity of the text colour on light surfaces, slightly stronger in dark mode. A step-200 neutral works.
- **Shadows.** Offset and blur together, tinted with the neutral hue, never pure black at high opacity.
- **Floating surfaces.** Menus, popovers and dialogs can use a 1 px hairline under a wide soft shadow. Only things that float.
- **Radius.** A small set with defined uses: controls 6–10 px, cards 12–16 px, panels and dialogs 14–20 px. Pills only for small controls, tags and avatars.
- **Nested radius.** Inner radius = outer radius − padding, so curves stay concentric.
- **Radius is a product decision.** Sharp (0–4 px) reads precise or editorial; soft (12 px and up) reads friendly. Decide once, not per component.
- **Never:** zero-offset coloured glows, decorative side-stripe borders, a card inside a card.

## 9. Icons and imagery

### 9.1 Icons

- One family and one style. A filled variant may mark the active state.
- Sizes 16 and 20 px in UI, 24 px for touch-first navigation. Stroke matched to the text weight: about 1.5 px at 16–20 px.
- Align icons optically with the text's x-height or cap height, not the bounding box.
- Icon-only buttons need an accessible name and usually a tooltip.
- Never emoji as icons. Never two icon libraries on one page; brand marks are the exception.
- Don't put icons in coloured circles or tiles by default.
- Choose the family with `07-resource-discovery.md` (default-avoid list, licences).

### 9.2 Imagery

- **Take a material inventory first:** what real material exists (product screenshots, the user's photos, data, documents), what could be captured, and what is absent.
- **Real beats drawn.** Real material beats illustration. The running product beats a drawn mock of it: capture it in a telling state.
- **Deletion test.** If removing an image loses nothing, remove it.
- **No imitation.** No "product UI" of styled boxes where a screenshot belongs, no hand-drawn browser chrome, no AI-generated people or products presented as real.
- **Photo share.** On Persuade surfaces, photographs below the hero cover about a third of the page at most, unless the page is a gallery of the user's own work.
- **Alt text** says what the image shows in context, or `alt=""` when it is decorative.

## 10. Motion

### 10.1 Whether to animate

Decide by how often the user sees the motion:

| How often | Examples | Motion |
|---|---|---|
| 100+ times a day, or from the keyboard | Typing, list navigation, shortcuts, approving items in a queue | None. Instant |
| Tens of times a day | Menus, tabs, hover | Minimal: 100–150 ms, opacity and small transforms |
| Occasionally | Dialogs, drawers, page transitions | Standard: 200–300 ms |
| Rarely | First run, a finished milestone, an emptied queue | May delight: up to about 500 ms, once |

Every animation must show where something came from, show a state change, give feedback, or prevent a jarring jump. If it does none of these, remove it.

### 10.2 Easing and duration

| Motion | Easing |
|---|---|
| Entering or leaving | Ease-out: `cubic-bezier(0.23, 1, 0.32, 1)` |
| Moving or resizing on screen | Ease-in-out: `cubic-bezier(0.77, 0, 0.175, 1)` |
| Drawers and sheets | `cubic-bezier(0.32, 0.72, 0, 1)` |
| Hover and colour | `ease`, 150 ms |
| Constant (spinners, progress) | `linear` |

- Never ease-in for UI entering view. No bounce or overshoot on UI state.
- Durations: press 100–160 ms; tooltip 125–200 ms; dropdown 150–250 ms; dialog or drawer 200–300 ms, up to 500 ms for large drawers. Exits are faster than entrances. Keep UI motion under 300 ms.

### 10.3 Technique

- Animate `transform` and `opacity` only. Never `transition: all`. Never animate width, height, top, left, margin or padding.
- Scale from 0.95 (0.96 for a press), never from 0.
- Popovers grow from their trigger: set `transform-origin` at the anchor.
- Delay the first tooltip on hover (about 500–1000 ms). Show the next ones instantly while the pointer moves between triggers. On keyboard focus, show immediately.
- Prefer CSS transitions for interactive state, because they can be interrupted. Use `@starting-style` for entry.
- Focus rings appear instantly; never animate them in.
- Content is visible by default. Never hide content until a script reveals it.
- On Persuade surfaces, one orchestrated moment per page. No fade-up on every section and no scroll reveal on every block.
- Under `prefers-reduced-motion: reduce`, replace movement with an opacity change or nothing. The state change itself stays visible.
- Watch the motion at 10% speed in the browser's dev tools, and look at it again later with fresh eyes.

## 11. Browser and system surfaces

Generators skip these most reliably. Check each one:
- `color-scheme`, and `theme-color` with light and dark variants.
- `::selection` colours, `caret-color`, and `accent-color` for native checkboxes, radios and ranges.
- `scrollbar-color`, plus `scrollbar-gutter: stable` where the layout shifts when a scrollbar appears.
- `:focus-visible` rings: 2 px, at least 3:1 against what they sit on, offset from the control.
- Autofill styling that keeps contrast.
- Placeholder text that meets contrast, or isn't needed.
- A favicon, a page title per screen, and a social preview image when the page is public.
- Print styles when people print the content, such as invoices and reports.
- Empty, loading and error states styled like the rest, never browser defaults.

## 12. Visual QA lenses

Run these on the rendered screen, at the target viewport and a phone width, after the inspection checklist in `design-decisions.md` §10:

| Lens | How | Passes when |
|---|---|---|
| Squint | Blur the screenshot, or step back | The primary information and action still read first |
| Greyscale | View without colour | Hierarchy and every status still read |
| Swap | Imagine a competitor's logo on it | It wouldn't work unchanged for them: something is specific to this product |
| Calibration | Compare with the calibration list in `08-anti-ai-design.md` | It doesn't land in a current AI look without a recorded reason |
| Drift | Compare the build with the approved direction | It hasn't slid toward generator defaults (cream paper, blue-black slate, uniform rounded cards) while being built |
| Accent | Estimate the accent's share of the view; count filled buttons | Accent about 5%; one filled primary action |
| Deletion | Remove each decorative element in turn | Every remaining element would be missed |
| One accessory | Remove one more thing | If nothing is lost, it stays removed |
| Fold | Render at 1280 × 800 and 390 × 844 | Persuade: the main point and primary action are visible without scrolling. Operate: the working area starts without dead space |
| Stress | Long names, empty values, 200% zoom, 320 px wide | Nothing overflows, clips or overlaps |
| Surfaces | Walk §11 | Every item is set |

Record failures in the defect list (`implementation-workflow.md` step 6).

## 13. Scale it to the depth

| Depth | VDI work |
|---|---|
| Full | All of it: modes, the rut and direction lines for three directions (Phase 06), then every section for every screen (Phase 07) |
| Focused | Work inside the existing system. If it has no direction lines, write them once from what exists. Apply §5–11 to new screens and run the lenses on each |
| Quick | Use the existing tokens. Apply §5–11 to what you touch, and run the squint, accent, stress and surfaces lenses on the changed area. If you need a value the system lacks, add it to the system deliberately or ask |

Credits: the five direction lines (§3), quiet chrome and rich moments (§4), and the spacing, radius and hairline values (§7–8) are adapted, with changes, from [unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Other sources are credited in the project README.
