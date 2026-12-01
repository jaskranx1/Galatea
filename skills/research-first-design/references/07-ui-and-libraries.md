# Phase 07 — UI design & component library selection

**Goal:** build the approved experience in the approved visual direction, using deliberately chosen and properly licensed libraries.
**Output:** a library shortlist (presented at Gate 2), then the real screens, components and tokens.

## Contents
1. Research libraries before implementing
2. The default-avoid list
3. Evaluation criteria
4. Seed list — starting points, not recommendations
5. Shortlist format
6. Design the actual screens
7. Component and token consistency
8. Design with genuine visual intention
9. Output by environment

## 1. Research libraries before implementing

Research free and open-source options for what the design actually needs: UI components, icons, illustrations, images, typography, charts and data visualisation, animation and motion, background textures, maps, tables, calendars, and complex enterprise interactions. Skip categories the design doesn't need.

Don't automatically use the most familiar library. Explore established and lesser-known options through GitHub, official documentation, npm, open-source directories and design communities, and check what's current — this landscape changes fast.

Before adding any dependency, ask whether the platform already does it. Native HTML and CSS now cover a lot: `<dialog>`, the Popover API, `<details>`, built-in form validation, CSS grid, container queries, `:has()`, view transitions. Fewer dependencies mean less weight, fewer licence questions and fewer upgrade problems. Don't introduce unnecessary dependencies into the project.

## 2. The default-avoid list

Don't use these as the default design foundation:
- **Lucide**
- **Phosphor Icons**
- **shadcn/ui**
- **Radix UI**
- **Base UI**

Don't use them simply because they are familiar or convenient. Use one only if the user explicitly approves an exception. Familiar defaults are a large part of why AI-generated products look and behave alike; avoiding them forces a deliberate choice.

Raise these related cases with the user rather than deciding alone:
- Ports and derivatives, such as shadcn-vue, shadcn-svelte, or Reka UI (the successor to Radix Vue).
- An existing codebase that already uses one of the five. Don't silently remove it or silently build more on it — ask.

## 3. Evaluation criteria

Check each candidate against official sources:

1. Is it free?
2. Is it genuinely open source (an OSI-approved licence), or only free to use?
3. Is commercial use permitted? Are there attribution, field-of-use or redistribution restrictions?
4. Which licence applies to the exact version you'd install? Read the LICENSE file in the official repository and the package metadata — not a blog post or a directory listing.
5. Is it actively maintained (recent releases, responsive issues, more than one maintainer)?
6. Does it support the project's framework and rendering approach (e.g., server-side rendering)?
7. Can it be customised to the approved visual direction without fighting it?
8. Does it support accessibility — keyboard use, focus management, ARIA, screen readers? Look for documented accessibility behaviour.
9. What does it add in dependencies, bundle size and peer requirements?
10. Is it suitable for the project's complexity (not a heavy kit for two components)?
11. Are there better alternatives?

Why this matters — licences differ and they change. Examples worth knowing (verify the current terms yourself; these may have changed since this was written):
- **Remix Icon:** older versions were Apache-2.0; later versions use its own "Remix Icon License", which was updated again in January 2026, and some Linux distributions have treated its status as unclear.
- **GSAP:** became free for commercial use in 2025 after Webflow acquired it, but under its own "Standard 'No Charge' License" with restrictions — free, but not open source.
- **Highcharts and Handsontable** require a commercial licence for commercial use. **AG Grid** Community is open source while its Enterprise features are paid. **FullCalendar** keeps some views in paid premium plugins.
- **Image licences:** "free" photo licences such as the Unsplash License are not CC0 and restrict some uses.

## 4. Seed list — starting points, not recommendations

Use these to widen the search, then look for current alternatives. Verify licence, maintenance and fit before shortlisting anything.

- **Icons:** Iconoir, MingCute, IconPark, Remix Icon, Hugeicons (free set), Tabler Icons, Heroicons, Material Symbols, Fluent UI System Icons, Carbon icons, Bootstrap Icons, Akar Icons; Iconify as an index across many sets (the licence varies per set). Or purposeful custom SVG icons. Use one family and one style.
- **Accessible, unstyled component primitives:** React Aria Components, Ark UI, Headless UI, Ariakit (React); Kobalte (Solid); Melt UI and Bits UI (Svelte); Angular CDK; or native HTML elements with careful ARIA.
- **Styled component kits and web components:** Web Awesome (formerly Shoelace), Mantine, Chakra UI, PrimeReact / PrimeVue, Fluent UI, Carbon, Spectrum, GOV.UK Frontend, USWDS. Kits bring a recognisable look — theme them to the approved direction, or use primitives instead.
- **Charts and data visualisation:** Observable Plot, Apache ECharts, Chart.js, uPlot, Vega-Lite, visx, Nivo, Recharts, D3.
- **Tables and data grids:** TanStack Table, AG Grid Community, Tabulator.
- **Calendars and dates:** FullCalendar (standard edition), Schedule-X, React DayPicker, Cally.
- **Maps:** MapLibre GL JS, Leaflet, OpenLayers. Check the tile provider's terms and attribution rules too (e.g., OpenStreetMap's tile usage policy).
- **Animation and motion:** CSS transitions and the View Transitions API first; then Motion, GSAP (see the licence note), Anime.js, AutoAnimate, Lottie. Always respect `prefers-reduced-motion`.
- **Illustration:** the product's own or commissioned work first; libraries such as unDraw, Open Peeps, Humaaans, Open Doodles and DrawKit (check each licence and attribution rule). Avoid generic illustration with no connection to the product.
- **Images:** the product's real imagery first; then Unsplash, Pexels, Wikimedia Commons and Openverse (licences vary per image).
- **Typography:** see Phase 06.
- **Textures and patterns:** CSS or SVG patterns (e.g., Hero Patterns) — only with a purpose.

## 5. Shortlist format (present at Gate 2)

| Need | Option | Licence (link to the official text) | Commercial use | Maintenance | Framework fit | Accessibility | Size and dependencies | Why / concerns |
|---|---|---|---|---|---|---|---|---|

Give a recommendation for each need with your reason — including "no library, use native HTML/CSS" when that's viable.

## 6. Design the actual screens

Create screens according to the approved structure. Prioritise:
- **Realistic content.** Use the user's real product information, data shapes and copy whenever available. Where sample content is necessary, make it plausible for the domain — realistic names and lengths, edge cases like very long names and empty values — and label it clearly as illustrative.
- **A meaningful information hierarchy** that matches the content ranking from Phase 04.
- **Clear actions.** One obvious primary action per view; secondary actions visibly secondary.
- **Contextually relevant components**, chosen for the task rather than for variety.
- **Proper data density** for the users. Experts doing repetitive work usually want more density, not less.
- **Functional interactions and predictable behaviour**, including every state in the states matrix.
- **Consistent layout and responsive design** adapted to each device class, not just shrunk.

Never invent random numbers, metrics, trends or charts to make an interface look sophisticated. A chart belongs in the design only if it answers a question from the research with data the product will actually have.

## 7. Component and token consistency

Maintain one design system. Define reusable components, variants and tokens, and use them everywhere. Pay attention to: spacing scale · grid system · container widths · typography scale · corner radii · border weights · elevation · icon sizes · button dimensions · form controls · navigation patterns · component states.

Avoid arbitrary values ("padding: 13px"), inconsistent radii and unnecessary visual variation. If a new value seems necessary, add it to the system deliberately or don't use it. In code, `scripts/design_lint.py` reports stray spacing, radius, shadow and colour values.

## 8. Design with genuine visual intention

The UI should look like a considered product, not an automatically generated template. Use:
- strong visual hierarchy
- asymmetric layouts where they serve the content
- purposeful whitespace (for grouping, not filler)
- carefully selected typography
- relevant imagery from the product's world
- contextual visual details drawn from the domain (the shape of a receipt, a timeline that mirrors the real process)
- meaningful data visualisation
- well-designed interaction states
- distinctive but restrained visual elements

Don't introduce decoration that competes with the user's primary task. Before presenting anything, run the Phase 08 checks.

## 9. Output by environment

- **Code project:** implement in the existing stack and conventions; tokens as CSS custom properties (or the project's theming system); semantic HTML first; components with all their states; responsive through fluid layout plus container and media queries. With no project, build a standalone HTML/CSS/JS prototype — one folder, no build step — and keep sample data in a separate, clearly named file so it's obviously illustrative.
- **claude.ai / Claude Design canvas:** build the screens as the design or artifact, using the approved tokens; don't start from generic templates.
- **Figma** (when connected and wanted): variables for tokens, components with variants for states.

For every screen, include the states that matter (at least default, loading, empty and error) and both desktop and mobile layouts.
