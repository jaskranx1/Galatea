# Phases 06–07 — Creative resources and library discovery

**Use it when** you choose a library, font, icon set, asset or technique: in Phase 06, before the directions are final (creative opportunities), and in Phase 07, before the build (the shortlist). It owns the library policy (§7), evaluation and licences (§8) and resource approval (§11).

**Use technology to expand design possibilities, not to replace design judgement.**

## Contents
1. When to use it
2. Resource categories and starting points
3. Discovery directories, and beyond
4. Exploration rules
5. Creative opportunities: at least three per project
6. Guardrails for effects, motion, sound and haptics
7. Library policy
8. Evaluate every shortlisted resource
9. Compare alternatives
10. Design first, fewer dependencies
11. Resource approval

## 1. When to use it

| When | What to do |
|---|---|
| Phase 06, before the directions are final | Scan the categories this product needs (§2). Find at least three creative opportunities (§5); the promising ones become signature candidates. Present them at Gate 2 |
| Phase 07, before implementing | Shortlist what the build needs, evaluate and compare it (§8–9), and get approval before significant new dependencies (§11) |

At **Full** depth, all of this file. At **Focused** depth, opportunities and resources work inside the existing design system; still find at least three opportunities. At **Quick** depth, skip it and keep to what the project already uses.

## 2. Resource categories and starting points

Starting points for a search, not recommendations and not a new default set: search again for each project, because this landscape changes fast, and explore only the categories the product needs. Links checked on 2 December 2026.

- **Real product interfaces.** Use the sources and evidence rules in `02-product-flow-research.md` §4: in Phases 06–07, to see how shipped products handle density, states and detail.
- **Visual references.** Build the board with `reference-taste.md`: it says where to look and which sources are weak.
- **CSS and layout techniques.** [MDN CSS reference](https://developer.mozilla.org/en-US/docs/Web/CSS) · [Chrome for Developers blog](https://developer.chrome.com/blog) · [Utopia](https://utopia.fyi/) (fluid type and space scales) · [Modern CSS Solutions](https://moderncss.dev/). Check browser support before relying on a new feature.
- **Components**
  - Headless primitives, fine when they save accessibility work (§7): [Radix UI](https://www.radix-ui.com/primitives) · [Base UI](https://base-ui.com/) · [React Aria Components](https://react-aria.adobe.com/) · [Ark UI](https://ark-ui.com/) · [Headless UI](https://headlessui.com/) · [Ariakit](https://ariakit.com/) · [Kobalte](https://kobalte.dev/) (Solid) · [Melt UI](https://melt-ui.com/) and [Bits UI](https://bits-ui.com/) (Svelte) · [Angular CDK](https://material.angular.dev/cdk/categories). Or native HTML with careful ARIA.
  - Design systems: **learn behaviour, accessibility and states from these, not their look.** [IBM Carbon](https://carbondesignsystem.com/) · [PatternFly](https://www.patternfly.org/) · [Microsoft Fluent 2](https://fluent2.microsoft.design/) · [Adobe Spectrum](https://spectrum.adobe.com/) · [GOV.UK Frontend](https://frontend.design-system.service.gov.uk/) · [USWDS](https://designsystem.digital.gov/).
  - Styled kits: [Web Awesome](https://webawesome.com/) · [Mantine](https://mantine.dev/) · [Chakra UI](https://chakra-ui.com/) · [PrimeReact](https://primereact.dev/) / [PrimeVue](https://primevue.dev/). Each brings a recognisable look: restyle it to the approved tokens, or use primitives.
  - Calendars and dates: [FullCalendar](https://fullcalendar.io/) (standard edition) · [Schedule-X](https://schedule-x.dev/) · [React DayPicker](https://daypicker.dev/) · [Cally](https://wicky.nillia.ms/cally/).
- **Typography.** [Fontshare](https://www.fontshare.com/) · [Google Fonts](https://fonts.google.com/) · [Velvetyne](https://velvetyne.fr/) · [Fontsource](https://fontsource.org/) (self-hosting) · [Bunny Fonts](https://fonts.bunny.net/) · [Collletttivo](https://www.collletttivo.it/) · [The League of Moveable Type](https://www.theleagueofmoveabletype.com/) · [Atkinson Hyperlegible](https://www.brailleinstitute.org/freefont/).
- **Icons.** [Lucide](https://lucide.dev/) and [Phosphor](https://phosphoricons.com/) (§7) · [MingCute](https://www.mingcute.com/) · [Iconoir](https://iconoir.com/) · [Tabler Icons](https://tabler.io/icons) · [Remix Icon](https://remixicon.com/) · [Material Symbols](https://fonts.google.com/icons) · [Iconify](https://iconify.design/) (an index; licences vary per set). One family, one style. Draw custom icons on the family's grid, stroke and corners (`07-ui-craft.md` §7.5) and optimise them with [SVGO](https://github.com/svg/svgo) or [SVGOMG](https://svgomg.net/).
- **Textures.** [fffuel](https://www.fffuel.co/) (SVG generators) · [Pattern Monster](https://pattern.monster/) · SVG noise with [`feTurbulence`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence) for grain. A texture needs a purpose, and text on it keeps full contrast (§6).
- **Illustration and photos.** The product's own or commissioned material comes first (`visual-design-intelligence.md` §9.2). Photos: [Pexels](https://www.pexels.com/) · [Unsplash](https://unsplash.com/) · [Wikimedia Commons](https://commons.wikimedia.org/) · [Openverse](https://openverse.org/). Licences vary per image: suggest individual photos for the user to download, or use the site's official API or connector with its attribution rules. Never scrape or bulk-download: Pexels' terms forbid automated collection.
- **Dated styles: use only on purpose.** [unDraw](https://undraw.co/), [Humaaans](https://www.humaaans.com/), [Open Peeps](https://www.openpeeps.com/), [Open Doodles](https://www.opendoodles.com/), [DrawKit](https://www.drawkit.com/), [Hero Patterns](https://heropatterns.com/) and [Haikei](https://haikei.app/). Their flat people, blobs, waves and repeating patterns filled late-2010s templates, so they now read as template: the generated column of the Illustrations row in `current-craft.md` §4. Use one only when a direction wants that look on purpose, and record why.
- **Shaders, WebGL and creative coding.** [The Book of Shaders](https://thebookofshaders.com/) (for learning) · [Paper Shaders](https://shaders.paper.design/) · [three.js](https://threejs.org/) · [Shadertoy](https://www.shadertoy.com/) (many shaders are non-commercial, §8) · [p5.js](https://p5js.org/) · [PixiJS](https://pixijs.com/) · [Babylon.js](https://www.babylonjs.com/) · [Spline](https://spline.design/) (hosted, free and paid plans; not open source). Read §6 first: shaders are the easiest way to hurt performance and readability.
- **Motion.** CSS transitions and the [View Transitions API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API) first. Then [Motion](https://motion.dev/) · [AutoAnimate](https://auto-animate.formkit.com/) · [Rive](https://rive.app/) · [Anime.js](https://animejs.com/) · [GSAP](https://gsap.com/) (licence, §8) · [Lottie](https://lottie.airbnb.tech/). [Easings.net](https://easings.net/) for curves.
- **Data visualisation.** [Apache ECharts](https://echarts.apache.org/) · [Observable Plot](https://observablehq.com/plot/) · [uPlot](https://github.com/leeoniya/uPlot) · [visx](https://visx.airbnb.tech/) · [Vega-Lite](https://vega.github.io/vega-lite/) · [D3](https://d3js.org/). Choosing a chart: [FT Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary) · [From Data to Viz](https://www.data-to-viz.com/) · [Datawrapper](https://www.datawrapper.de/) (hosted; not open source).
- **Tables and data grids.** [TanStack Table](https://tanstack.com/table/) · [AG Grid](https://www.ag-grid.com/) · [React Data Grid](https://github.com/Comcast/react-data-grid) · [Tabulator](https://tabulator.info/) · [Glide Data Grid](https://grid.glideapps.com/) (canvas, for very large datasets) · [RevoGrid](https://rv-grid.com/).
- **AI-native interfaces.** Patterns before kits: [Shape of AI](https://www.shapeof.ai/) · [People + AI Guidebook](https://pair.withgoogle.com/guidebook/) · [HAX Toolkit](https://www.microsoft.com/en-us/haxtoolkit/). Design for uncertainty and sources, correction and undo, streaming, and failure. Many AI chat kits are built on shadcn/ui (§7).
- **Maps.** [MapLibre](https://maplibre.org/) · [Leaflet](https://leafletjs.com/) · [OpenLayers](https://openlayers.org/) · [deck.gl](https://deck.gl/) · [Protomaps](https://protomaps.com/). Check the tile provider's terms, for example [OpenStreetMap's tile usage policy](https://operations.osmfoundation.org/policies/tiles/).
- **Tokens and colour.** [Design Tokens Community Group](https://www.designtokens.org/) · [Style Dictionary](https://styledictionary.com/) · [Terrazzo](https://terrazzo.app/) · [Leonardo](https://leonardocolor.io/) · [OKLCH colour picker](https://oklch.com/) · [Huetone](https://huetone.ardov.me/). Check every pair with `scripts/contrast_check.py`.
- **Sound and haptics.** [Web Audio API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API) · [Tone.js](https://tonejs.github.io/) · [Freesound](https://freesound.org/) (a licence per sound) · Apple's [Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics) · Android's [haptics design principles](https://developer.android.com/develop/ui/views/haptics/haptics-principles) · the [Vibration API](https://developer.mozilla.org/en-US/docs/Web/API/Vibration_API) (mainly Chromium on Android; not Safari or Firefox).
- **Mock data.** [Faker](https://fakerjs.dev/) · [Mock Service Worker](https://mswjs.io/) (slow and failing responses too) · [Big List of Naughty Strings](https://github.com/minimaxir/big-list-of-naughty-strings). Generated data is illustrative: label it, include worst cases, and never let it pose as real metrics (Floor F8).
- **Browser support.** [Baseline](https://web.dev/baseline) · [Can I use](https://caniuse.com/). Testing tools and methods are in Phase 09; emulators don't replace a real phone for touch, performance and haptics.

## 3. Discovery directories, and beyond

Checked on 2 December 2026. Directories list entries without evaluating them: apply §8 to anything you find.
- [buildcool.sh/resources](https://buildcool.sh/resources): about 100 tools for motion, effects, textures and 3D. Many component entries are built on shadcn/ui (§7); "liquid glass" effects follow the Glass and blur row of `current-craft.md` §4. Some tools copy existing websites: never use them on someone else's product.
- [designresources.dev](https://designresources.dev/): a searchable site built from an MIT-licensed list of about 1,250 resources, marked free, open source or no-signup.
- [Open Source Design — links](https://opensourcedesign.net/resources/links/): about 140 openly licensed tools and assets; some carry their own licences.

Then look beyond the lists: GitHub topics and "awesome" lists, npm, open-source design systems and Figma Community. Check who maintains a list and when it last changed. Prefer a specialist to a general-purpose kit: a data grid for tables, a visualisation engine for charts, an animation runtime for complex motion, AI pattern guides before any chat kit.

## 4. Exploration rules

- Start from the product's needs (the blueprint, the research and the direction), not a gallery of effects.
- Never choose a resource because it's impressive or popular: it has to do a job for the user.
- Try the official demos with a keyboard, at 200% zoom, with reduced motion on and at a narrow width.
- Verify licence, commercial use, maintenance and framework fit (§8), and tell open source apart from free commercial products.
- Don't keep recommending the same libraries: search again for each project.
- Never let an effect cost usability, accessibility or performance (§6).

## 5. Creative opportunities: at least three per project

At Full and Focused depth, find **at least three opportunities** where an alternative resource or technique could improve the product, each tied to a screen, moment or problem from the research: a typographic composition instead of a generic heading, a custom data presentation instead of a stock chart, a meaningful transition instead of a static change. They are options, not requirements; finding that one isn't worth it is a valid result.

| Opportunity | Where (screen or moment) | The default it replaces | What it does for the user (trace it to research) | Techniques or resources | Costs and risks: performance, accessibility, effort, licence | Recommendation |
|---|---|---|---|---|---|---|

**Experiment before proposing** an uncertain one, in a throwaway prototype (`design/explorations/experiments/`): check the frame rate with the CPU throttled, reduced motion, keyboard and screen-reader access, contrast over the busiest area, and failure to load. Report what you learned.

**Where they go.** In Phase 06 the strongest become signature candidates (`06-visual-direction.md`, "Going beyond average", step 4); list all of them at Gate 2 with your recommendation. In Phase 07, implement only the ones the user approved, critique them like everything else (`07-ui-craft.md` §7.10), and drop any that hurts usability.

## 6. Guardrails for effects, motion, sound and haptics

Every effect must do a job you can name, and must not cost usability, accessibility or performance.
- **Performance.** Load heavy libraries (WebGL, 3D, big chart engines) only where they're used. Pause animation off screen, cap canvas resolution, and test with the CPU throttled. Effects never slow repetitive work.
- **Fallbacks.** A static fallback when WebGL is unavailable or fails; the content stays complete and usable without the effect.
- **Motion** follows Floor F4 (WCAG 2.2.2 and 2.3.1).
- **Contrast.** Text over a texture, image, blur or shader meets contrast against the busiest part behind it.
- **Sound** never autoplays, is off by default unless audio is the core, can be paused after three seconds (1.4.2), and is never the only signal. **Haptics** reinforce other feedback, never replace it.
- **Custom data visualisation** needs a text summary or data table, keyboard access, and meaning beyond colour.

## 7. Library policy

Primitives are fine; their default styling and shadcn/ui's default look are not; every component is styled to the approved direction.

| Library | Rule |
|---|---|
| Headless primitives: Radix UI, Base UI, React Aria and the others in §2 | Use them when they save accessibility work: focus management, keyboard support, ARIA. Style every component to the approved tokens |
| shadcn/ui, Radix Themes and other styled kits | Their default look is not acceptable: it is the generated column of the Type, Radius, Colour and Cards rows (`current-craft.md` §4). Use the code only restyled to the approved tokens, and get approval as for any significant dependency (§11) |
| Lucide, Phosphor Icons | Allowed when chosen deliberately to fit the direction (stroke, corners, weight), with the reason recorded in the decision log |
| Ports and derivatives (shadcn-vue, shadcn-svelte, Reka UI and others) | The same rule as the original |
| Already in the codebase | Keep it. If its default look is shipping, point that out and propose restyling; don't silently remove it |

## 8. Evaluate every shortlisted resource

Check each candidate against official sources (the documentation and live examples, the LICENSE in the official repository, the package metadata for the exact version), not a blog post or a directory:
1. Maintenance: recent releases, responsive issues, more than one maintainer.
2. Licence: open source (OSI-approved) or only free? Attribution, field-of-use or redistribution limits? Paid features?
3. Framework fit and rendering approach, such as server-side rendering.
4. Accessibility: documented keyboard, focus, ARIA and screen-reader behaviour.
5. Customisation: can it take the approved direction without a fight?
6. Weight: dependencies, size, peer requirements; fit with the project's complexity.
7. Known limitations and better alternatives.

**Third-party agent skills, design kits and MCP servers** change how the agent works: read every file before installing (scripts and hooks run code; hooks can change the agent's settings), install hooks only with the user's explicit approval, adopt a kit's methods rather than its house style, and check who runs an MCP server and what it can read and write.

### Kinds of licence, and examples worth knowing

Licences differ and change: verify the current terms yourself.
- **Open-source software licences** (OSI-approved: MIT, Apache-2.0, BSD, ISC, MPL) cover most libraries above. Still read the LICENSE for the version you'd install.
- **Custom licences** are free but not open source, often with conditions: **GSAP** (free for commercial use since 2025, its own "Standard 'No Charge' License"), **Remix Icon** (Apache-2.0 in older versions, now its own licence, updated January 2026), **Fontshare** (the foundry's own licence, not the SIL OFL).
- **Free asset licences.** Most Google Fonts families use the SIL OFL; check each. Unsplash and Pexels are free but not CC0: both bar compiling a competing service, and Pexels bars scraping and machine-learning use; Unsplash+ bars AI use. Creative Commons licences vary per file.
- **Licences per item.** Many **Shadertoy** shaders carry the non-commercial CC BY-NC-SA 3.0, widely reported as the site's default unless the author says otherwise: check the shader's header. **Freesound** sounds are CC0, attribution or non-commercial, per file.
- **Free tiers and paid features.** Rive (open-source runtimes, paid editor plans); Spline and Datawrapper (check commercial use on the free plan); AG Grid (Enterprise paid); RevoGrid (paid Pro); FullCalendar (paid premium plugins); Motion (paid Motion+); Highcharts and Handsontable (commercial licence for commercial use).
- **A design system's code licence doesn't cover everything it shows:** Fluent 2's typeface, Segoe UI, is a Microsoft font, not an open font.

## 9. Compare alternatives

For each important category, compare two or three candidates when they exist:

| Resource | Category | Best use | Licence (link to the official text) | Advantages | Limitations |
|---|---|---|---|---|---|

Then say which are worth using here and why. "None: native HTML and CSS" is a valid answer when it works.

## 10. Design first, fewer dependencies

Before adding a dependency, ask whether the platform already does it: `<dialog>`, the Popover API, `<details>`, form validation, grid, container queries, `:has()` and view transitions cover a lot. One component foundation, one icon family, specialists only where needed. Never two libraries for the same problem.

## 11. Resource approval

Before installing unfamiliar dependencies or making major architectural changes, present the resources and why they're needed, their licences (links to the official texts), their limitations and the combination you recommend. Get approval right after Gate 2, or at Gate 2 if you already know what the recommended direction needs.
- Native HTML and CSS need no approval.
- When the user has delegated a choice ("pick the icon set yourself"), make it and verify the licence from the official source. Report the name, your reason, the licence link and whether commercial use is allowed. No separate stop is needed.

```markdown
## Recommended resources
| Need | Choice | Version | Licence (link) | Commercial use | Why | What we customise |
|---|---|---|---|---|---|---|
## Creative opportunities — what we're pursuing, and what we dropped and why
## Not needed — and why
## Decisions I need from you
```

In a code project, save this as `design/07-resources.md`.
