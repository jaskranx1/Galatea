# Phase 07 — Design resource & library discovery

**Objective:** find the right resources for this product — not the most familiar ones, and not as many as possible. Don't limit yourself to the libraries you already know: actively discover, investigate, compare and recommend high-quality free and open-source resources — established, niche, experimental, emerging and lesser-known — that improve the visual design, component craft, interaction quality and implementation.

This is Phase 07's library research policy: the default-avoid list, the evaluation rules and the approval rules all live here.

## Contents
1. Resource categories and starting points
2. Look beyond the list
3. The default-avoid list
4. Evaluate every shortlisted resource
5. Compare alternatives
6. Design first, library second
7. Avoid unnecessary libraries and combinations
8. Resource approval
9. The aim

## 1. Resource categories and starting points

These are initial discovery references, not recommendations and not mandatory dependencies. Use them to widen the search, then look for current alternatives — this landscape changes fast. Skip categories the design doesn't need.

**UI components and design systems**
- Accessible, unstyled primitives: [Ark UI](https://ark-ui.com/) · [React Aria Components](https://react-aria.adobe.com/) · [Headless UI](https://headlessui.com/) · [Ariakit](https://ariakit.com/) (React) · [Kobalte](https://kobalte.dev/) (Solid) · [Melt UI](https://melt-ui.com/) and [Bits UI](https://bits-ui.com/) (Svelte) · [Angular CDK](https://material.angular.dev/cdk/categories) — or native HTML elements with careful ARIA.
- Design systems to learn from or build on: [IBM Carbon](https://carbondesignsystem.com/) · [PatternFly](https://www.patternfly.org/) · [Microsoft Fluent 2](https://fluent2.microsoft.design/) · [Adobe Spectrum](https://spectrum.adobe.com/) · [GOV.UK Frontend](https://frontend.design-system.service.gov.uk/) · [USWDS](https://designsystem.digital.gov/).
- Styled kits and web components: [Web Awesome](https://webawesome.com/) (formerly Shoelace) · [Mantine](https://mantine.dev/) · [Chakra UI](https://chakra-ui.com/) · [PrimeReact](https://primereact.dev/) / [PrimeVue](https://primevue.dev/). Kits bring a recognisable look: theme them to the approved direction, or use primitives instead.

**Icons** — [MingCute](https://www.mingcute.com/) · [IconPark](https://iconpark.oceanengine.com/) · [Iconoir](https://iconoir.com/) · [Tabler Icons](https://tabler.io/icons) · [Remix Icon](https://remixicon.com/) · [Hugeicons](https://hugeicons.com/) (free set) · [Heroicons](https://heroicons.com/) · [Material Symbols](https://fonts.google.com/icons) · [Fluent UI System Icons](https://github.com/microsoft/fluentui-system-icons) · [Carbon icons](https://www.carbondesignsystem.com/building-blocks/foundations/icons/library) · [Bootstrap Icons](https://icons.getbootstrap.com/) · [Akar Icons](https://akaricons.com/) · [Iconify](https://iconify.design/) (an index across many sets; the licence varies per set) — or purposeful custom SVG icons. One family, one style.

**Data visualisation** — [Apache ECharts](https://echarts.apache.org/) · [Observable Plot](https://observablehq.com/plot/) · [uPlot](https://github.com/leeoniya/uPlot) · [visx](https://visx.airbnb.tech/) · [Chart.js](https://www.chartjs.org/) · [Vega-Lite](https://vega.github.io/vega-lite/) · [Nivo](https://nivo.rocks/) · [Recharts](https://recharts.org/) · [D3](https://d3js.org/).

**Data tables and grids** — [TanStack Table](https://tanstack.com/table/) · [AG Grid](https://www.ag-grid.com/) · [React Data Grid](https://github.com/Comcast/react-data-grid) · [Tabulator](https://tabulator.info/).

**Calendars and dates** — [FullCalendar](https://fullcalendar.io/) (standard edition) · [Schedule-X](https://schedule-x.dev/) · [React DayPicker](https://daypicker.dev/) · [Cally](https://wicky.nillia.ms/cally/).

**Animation and motion** — CSS transitions and the View Transitions API first; then [Motion](https://motion.dev/) · [AutoAnimate](https://auto-animate.formkit.com/) · [Rive](https://rive.app/) · [Anime.js](https://animejs.com/) · [GSAP](https://gsap.com/) (see the licence notes) · [Lottie](https://lottie.airbnb.tech/). Always respect `prefers-reduced-motion`.

**Typography** — [Fontshare](https://www.fontshare.com/) · [Google Fonts](https://fonts.google.com/) · [Velvetyne](https://velvetyne.fr/) · [Fontsource](https://fontsource.org/) (self-hosting packages) · [Bunny Fonts](https://fonts.bunny.net/) · [Collletttivo](https://www.collletttivo.it/) · [The League of Moveable Type](https://www.theleagueofmoveabletype.com/) · [Atkinson Hyperlegible](https://www.brailleinstitute.org/freefont/). See Phase 06 §6.5.

**Illustrations, images and visual assets** — the product's own or commissioned work first.
- Illustration: [Open Doodles](https://www.opendoodles.com/) · [unDraw](https://undraw.co/) · [Open Peeps](https://www.openpeeps.com/) · [Humaaans](https://www.humaaans.com/) · [DrawKit](https://www.drawkit.com/). Avoid generic illustration with no connection to the product.
- Photos: [Pexels](https://www.pexels.com/) · [Unsplash](https://unsplash.com/) · [Wikimedia Commons](https://commons.wikimedia.org/) · [Openverse](https://openverse.org/) — licences vary per image.
- Backgrounds and textures: [Haikei](https://haikei.app/) (SVG background generator) · CSS or SVG patterns such as [Hero Patterns](https://heropatterns.com/) — only with a purpose.

**Maps** — [MapLibre](https://maplibre.org/) · [Leaflet](https://leafletjs.com/) · [OpenLayers](https://openlayers.org/). Check the tile provider's terms and attribution rules too (for example [OpenStreetMap's tile usage policy](https://operations.osmfoundation.org/policies/tiles/)).

## 2. Look beyond the list

Search GitHub repositories (including topic pages and curated "awesome" lists), npm, open-source design systems, Figma Community, official component documentation, specialist design communities, new and emerging libraries, developer showcases, open-source project collections and experimental component repositories.

Look for specialist solutions rather than always reaching for a general-purpose UI kit:

| If the product needs | Research |
|---|---|
| Advanced tables | Spreadsheet and data-grid libraries |
| Complex charts | Data-visualisation engines |
| Enterprise forms | Accessible form components and validation |
| Sophisticated motion | Animation runtimes |
| Geographic interfaces | Mapping libraries and tile providers |
| A unique visual identity | Typography and icon resources |

## 3. The default-avoid list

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

## 4. Evaluate every shortlisted resource

Check each candidate against official sources — the official website and documentation, the LICENSE file in the official repository and the package metadata for the exact version you'd install — not a blog post or a directory listing:

1. Official website and documentation quality
2. Repository, latest release and maintenance activity (recent releases, responsive issues, more than one maintainer)
3. Licence and commercial use — is it genuinely open source (an OSI-approved licence) or only free to use? Any attribution, field-of-use or redistribution restrictions?
4. Free versus paid features — which parts need a paid licence?
5. Framework compatibility and rendering approach (for example, server-side rendering)
6. Accessibility — keyboard use, focus management, ARIA, screen readers; look for documented behaviour
7. Customisation — can it take the approved visual direction without a fight?
8. Design quality and visual flexibility
9. Performance and bundle impact — dependencies, size, peer requirements
10. Suitability for the project's complexity (not a heavy kit for two components)
11. Known limitations
12. Better alternatives

Never recommend a resource just because it's popular, and never assume something is open source because it's free.

### Kinds of licence — and examples worth knowing

Licences differ and they change. These examples show the differences to look for; verify the current terms yourself, because they may have changed since this was written.

- **Open-source software licences** (OSI-approved, such as MIT, Apache-2.0, BSD, ISC or MPL): most of the libraries above. Still read the LICENSE for the version you'd install.
- **Custom licences that allow commercial use** — free, but not open source, often with conditions:
  - **GSAP** became free for commercial use in 2025 after Webflow acquired it, under its own "Standard 'No Charge' License", with restrictions.
  - **Remix Icon**: older versions were Apache-2.0; later versions use its own "Remix Icon License", which was updated again in January 2026, and some Linux distributions have treated its status as unclear.
  - **unDraw** has its own licence: commercial use without attribution, but with restrictions — for example on redistributing the illustrations as packs, replicating unDraw, or using them for machine learning.
  - **Fontshare** fonts use the foundry's own free font licence, not the SIL Open Font License.
- **Free asset licences:** fonts (most Google Fonts families use the SIL OFL — check each family); photo licences such as the Unsplash and Pexels licences, which are free but not CC0 and restrict some uses; Creative Commons licences on Openverse and Wikimedia Commons, which vary per file (CC0, attribution-only, NonCommercial and others).
- **Free tiers with usage restrictions:** Hugeicons offers a free set and a paid Pro set — check what the free licence allows before commercial use; map tile providers have their own usage terms; Rive's runtimes are open source, while its editor is a separate product with its own plans.
- **Paid features and premium dependencies:** AG Grid (Community is open source; Enterprise features are paid); FullCalendar (some views are paid premium plugins); Motion (the library is open source; Motion+ is a paid toolkit on top); Highcharts and Handsontable (a commercial licence is required for commercial use).
- **A design system's code licence doesn't cover everything it shows:** Fluent 2's typeface, Segoe UI, is a Microsoft font rather than an open font.

## 5. Compare alternatives

For each important category, compare two or three suitable candidates when they exist:

| Resource | Category | Best use | Licence (link to the official text) | Advantages | Limitations |
|---|---|---|---|---|---|

Then explain which resources are worth using for this project and why — including "none: native HTML and CSS" when that's viable.

## 6. Design first, library second

This is mandatory. Never let a library dictate the product's visual identity: the design direction is established independently (Phase 06), and libraries serve it — interaction logic, accessibility, specialised functionality and efficient implementation. Customise their appearance to the approved design system, and don't accept default styles because they came in the box. A component library is a technical foundation, not a finished design.

## 7. Avoid unnecessary libraries and combinations

Before adding any dependency, ask whether the platform already does it. Native HTML and CSS now cover a lot: `<dialog>`, the Popover API, `<details>`, built-in form validation, CSS grid, container queries, `:has()`, view transitions. Don't introduce a dependency when a simple native implementation is enough.

Prefer:
- one appropriate component foundation;
- one consistent icon family;
- specialist libraries for charts, tables, maps or animation only where they're needed;
- custom components when they add meaningful value.

Never install several libraries that solve the same problem. Every dependency must earn its place: it brings weight, licence questions and upgrade work.

## 8. Resource approval

Before installing unfamiliar dependencies or making major architectural changes, present:
- the selected resources and why they're needed;
- their documentation and licences (links to the official texts);
- their limitations;
- the combination you recommend.

Get the user's approval before introducing significant new dependencies. Present this right after Gate 2 — or at Gate 2, if you already know what the recommended direction needs.

- Native HTML and CSS need no approval.
- If the user has delegated a choice ("pick the icon set yourself"), make it, verify the licence from the official source, and report the name, your reason, the licence link and whether commercial use is allowed — no separate stop needed.
- If the codebase already uses a default-avoided library, raise it (section 3).

```markdown
## Recommended resources
| Need | Choice | Version | Licence (link) | Commercial use | Why | What we customise |
|---|---|---|---|---|---|---|
## Not needed — and why
## Decisions I need from you
```

In a code project, save this as `design/07-resources.md`.

## 9. The aim

Discover resources that help the product move beyond conventional AI-generated patterns — chosen for visual freedom, component quality, interaction craft, accessibility, performance, maintainability and originality.
