# Phases 06–07 — Creative resource exploration & library discovery

**Objective:** before finalising the visual direction and before implementing the interface, actively explore modern, free, open-source and lesser-known resources, and find the right ones for this product. That means neither the most familiar ones nor as many as possible. Don't restrict yourself to conventional UI component libraries or to the libraries you already know. Discover, investigate, compare and recommend high-quality resources and creative techniques (established, niche, experimental, emerging) that improve the visual design, component craft, interaction quality and implementation.

This is the skill's library research policy: the default-avoid list, the evaluation rules and the approval rules all live here.

**Use technology to expand design possibilities, not to replace design judgement.**

## Contents
1. When to use it
2. Resource categories and starting points
3. Discovery directories, and looking beyond them
4. Exploration rules
5. Creative opportunities: at least three per project
6. Guardrails for effects, motion, sound and haptics
7. The default-avoid list
8. Evaluate every shortlisted resource
9. Compare alternatives
10. Design first, library second
11. Avoid unnecessary libraries and combinations
12. Resource approval
13. The aim

## 1. When to use it

| When | What to do |
|---|---|
| Phase 06, before finalising the visual direction | Scan the categories this product needs (§2). Identify at least three creative opportunities (§5), let the art directions use the promising ones, and present them at Gate 2 |
| Phase 07, before implementing | Shortlist the specific resources the build needs, evaluate and compare them (§8–9), and get approval before introducing significant new dependencies (§12) |

**By depth:**
- **Full:** everything in this file.
- **Focused:** there's no new art direction, so opportunities and resources have to work inside the existing design system. Still look for at least three opportunities.
- **Quick:** skip it, and keep to what the project already uses.

## 2. Resource categories and starting points

These are initial discovery references, not recommendations and not mandatory dependencies. Use them to widen the search, then look for current alternatives, because this landscape changes fast. Explore the categories the product actually needs and skip the rest. The links were checked on 2 December 2026.

**1. Real product interfaces and user flows.** Use the libraries and evidence rules in `02-product-flow-research.md` §4. In Phases 06–07, use them to see how shipped products handle density, states and detail.

**2. Creative visual inspiration.** [Godly](https://godly.website/) · [Awwwards](https://www.awwwards.com/) · [SiteInspire](https://www.siteinspire.com/) · [Minimal Gallery](https://minimal.gallery/) · [Are.na](https://www.are.na/) · [Cosmos](https://www.cosmos.so/). These are mostly marketing sites and moodboards: good for craft and ideas, weak evidence for product usability.

**3. Experimental CSS and layout techniques.** [MDN CSS reference](https://developer.mozilla.org/en-US/docs/Web/CSS) · [Chrome for Developers blog](https://developer.chrome.com/blog) (new CSS and UI features) · [Utopia](https://utopia.fyi/) (fluid type and space scales) · [Modern CSS Solutions](https://moderncss.dev/) · [Ahmad Shadeed's articles](https://ishadeed.com/articles/) · [CodePen](https://codepen.io/) (live experiments; check the licence before reusing code). Check browser support (category 19) before relying on a new feature.

**4. Advanced UI component libraries**
- Accessible, unstyled primitives: [Ark UI](https://ark-ui.com/) · [React Aria Components](https://react-aria.adobe.com/) · [Headless UI](https://headlessui.com/) · [Ariakit](https://ariakit.com/) (React) · [Kobalte](https://kobalte.dev/) (Solid) · [Melt UI](https://melt-ui.com/) and [Bits UI](https://bits-ui.com/) (Svelte) · [Angular CDK](https://material.angular.dev/cdk/categories). Or use native HTML elements with careful ARIA.
- Design systems to learn from or build on: [IBM Carbon](https://carbondesignsystem.com/) · [PatternFly](https://www.patternfly.org/) · [Microsoft Fluent 2](https://fluent2.microsoft.design/) · [Adobe Spectrum](https://spectrum.adobe.com/) · [GOV.UK Frontend](https://frontend.design-system.service.gov.uk/) · [USWDS](https://designsystem.digital.gov/).
- Styled kits and web components: [Web Awesome](https://webawesome.com/) (formerly Shoelace) · [Mantine](https://mantine.dev/) · [Chakra UI](https://chakra-ui.com/) · [PrimeReact](https://primereact.dev/) / [PrimeVue](https://primevue.dev/). Kits bring a recognisable look: theme them to the approved direction, or use primitives instead.
- Calendars and dates: [FullCalendar](https://fullcalendar.io/) (standard edition) · [Schedule-X](https://schedule-x.dev/) · [React DayPicker](https://daypicker.dev/) · [Cally](https://wicky.nillia.ms/cally/).

**5. Typography and editorial design.** [Fontshare](https://www.fontshare.com/) · [Google Fonts](https://fonts.google.com/) · [Velvetyne](https://velvetyne.fr/) · [Fontsource](https://fontsource.org/) (self-hosting packages) · [Bunny Fonts](https://fonts.bunny.net/) · [Collletttivo](https://www.collletttivo.it/) · [The League of Moveable Type](https://www.theleagueofmoveabletype.com/) · [Atkinson Hyperlegible](https://www.brailleinstitute.org/freefont/). For editorial craft, see [Fonts In Use](https://fontsinuse.com/) (typefaces in real editorial and product work) and [Practical Typography](https://practicaltypography.com/). See Phase 06 §6.5.

**6. Iconography and custom SVG assets.** [MingCute](https://www.mingcute.com/) · [IconPark](https://iconpark.oceanengine.com/) · [Iconoir](https://iconoir.com/) · [Tabler Icons](https://tabler.io/icons) · [Remix Icon](https://remixicon.com/) · [Hugeicons](https://hugeicons.com/) (free set) · [Heroicons](https://heroicons.com/) · [Material Symbols](https://fonts.google.com/icons) · [Fluent UI System Icons](https://github.com/microsoft/fluentui-system-icons) · [Carbon icons](https://www.carbondesignsystem.com/building-blocks/foundations/icons/library) · [Bootstrap Icons](https://icons.getbootstrap.com/) · [Akar Icons](https://akaricons.com/) · [Iconify](https://iconify.design/) (an index across many sets; the licence varies per set). Use one family and one style. Draw custom icons on the family's grid, stroke and corner treatment (`07-ui-craft.md` §7.5), and optimise them with [SVGO](https://github.com/svg/svgo) or [SVGOMG](https://svgomg.net/).

**7. Textures, patterns and backgrounds.** [Haikei](https://haikei.app/) (SVG background generator) · [Hero Patterns](https://heropatterns.com/) · [fffuel](https://www.fffuel.co/) (SVG generators) · [Pattern Monster](https://pattern.monster/) · SVG noise with [`feTurbulence`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence) for grain. Use a texture only with a purpose, and keep any text on top at full contrast (§6).

**Also: illustrations, images and photos.** The product's own or commissioned work comes first.
- Illustration: [Open Doodles](https://www.opendoodles.com/) · [unDraw](https://undraw.co/) · [Open Peeps](https://www.openpeeps.com/) · [Humaaans](https://www.humaaans.com/) · [DrawKit](https://www.drawkit.com/). Avoid generic illustration with no connection to the product.
- Photos: [Pexels](https://www.pexels.com/) · [Unsplash](https://unsplash.com/) · [Wikimedia Commons](https://commons.wikimedia.org/) · [Openverse](https://openverse.org/). Licences vary per image. Suggest individual photos and let the user download them, or use the site's official API or connector and follow its attribution rules. Never scrape or bulk-download: Pexels' terms forbid automated collection. Photos come after the material inventory in `visual-design-intelligence.md` §9.2.

**8. Shader and WebGL effects.** [The Book of Shaders](https://thebookofshaders.com/) (for learning) · [Paper Shaders](https://shaders.paper.design/) · [three.js](https://threejs.org/) · [Shadertoy](https://www.shadertoy.com/), a huge gallery of shaders, many under a non-commercial licence (§8). Read §6 first: shaders are the easiest way to hurt performance and readability.

**9. 2D and 3D creative coding.** [p5.js](https://p5js.org/) · [PixiJS](https://pixijs.com/) (2D WebGL rendering) · [three.js](https://threejs.org/) · [Babylon.js](https://www.babylonjs.com/) · [Spline](https://spline.design/) (a hosted 3D design tool with free and paid plans; not open source).

**10. Motion and micro-interactions.** Start with CSS transitions and the [View Transitions API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API). Then consider [Motion](https://motion.dev/) · [AutoAnimate](https://auto-animate.formkit.com/) · [Rive](https://rive.app/) · [Anime.js](https://animejs.com/) · [GSAP](https://gsap.com/) (see the licence notes) · [Lottie](https://lottie.airbnb.tech/). [Easings.net](https://easings.net/) helps with easing curves. Always respect `prefers-reduced-motion`.

**11. Data storytelling and advanced visualisation**
- Engines: [Apache ECharts](https://echarts.apache.org/) · [Observable Plot](https://observablehq.com/plot/) · [uPlot](https://github.com/leeoniya/uPlot) · [visx](https://visx.airbnb.tech/) · [Chart.js](https://www.chartjs.org/) · [Vega-Lite](https://vega.github.io/vega-lite/) · [Nivo](https://nivo.rocks/) · [Recharts](https://recharts.org/) · [D3](https://d3js.org/).
- Choosing and telling: [Financial Times Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary) · [From Data to Viz](https://www.data-to-viz.com/) · [Scrollama](https://github.com/russellsamora/scrollama) (scroll-driven storytelling) · [Observable Framework](https://observablehq.com/framework/) · [Datawrapper](https://www.datawrapper.de/) (a hosted charting tool with free and paid plans; not open source) · [The Pudding](https://pudding.cool/) (visual essays, for inspiration).

**12. Enterprise tables and complex data grids.** [TanStack Table](https://tanstack.com/table/) · [AG Grid](https://www.ag-grid.com/) · [React Data Grid](https://github.com/Comcast/react-data-grid) · [Tabulator](https://tabulator.info/) · [Glide Data Grid](https://grid.glideapps.com/) (canvas-rendered, for very large datasets) · [RevoGrid](https://rv-grid.com/).

**13. AI-native product interfaces.** Start with patterns and guidance, not kits: [Shape of AI](https://www.shapeof.ai/) (AI UX patterns) · [People + AI Guidebook](https://pair.withgoogle.com/guidebook/) (Google PAIR) · [HAX Toolkit](https://www.microsoft.com/en-us/haxtoolkit/) (Microsoft's guidelines for human–AI interaction) · [Carbon for AI](https://www.carbondesignsystem.com/building-blocks/foundations/carbon-for-ai) (IBM). Design for what AI features need beyond a chat box:
- uncertainty and sources;
- correction, undo and user control;
- streaming and partial results;
- failure.

Several AI chat component kits are built on shadcn/ui or Radix UI, so check what a kit depends on before choosing it (§7).

**14. Maps and geographical visualisation.** [MapLibre](https://maplibre.org/) · [Leaflet](https://leafletjs.com/) · [OpenLayers](https://openlayers.org/) · [deck.gl](https://deck.gl/) (large-scale data layers) · [Protomaps](https://protomaps.com/) (self-hostable map tiles). Check the tile provider's terms and attribution rules too, for example [OpenStreetMap's tile usage policy](https://operations.osmfoundation.org/policies/tiles/).

**15. Design tokens and colour systems.** [Design Tokens Community Group](https://www.designtokens.org/) (the W3C community group's token format) · [Style Dictionary](https://styledictionary.com/) · [Terrazzo](https://terrazzo.app/) (token tooling) · [Leonardo](https://leonardocolor.io/) (contrast-based colour scales) · [OKLCH colour picker](https://oklch.com/) · [Huetone](https://huetone.ardov.me/) (accessible palettes). Check every pair with `scripts/contrast_check.py`.

**16. Accessibility and usability testing**
- Automated checks: [axe-core](https://github.com/dequelabs/axe-core) (also used inside Playwright tests and browser extensions) · [Accessibility Insights](https://accessibilityinsights.io/) · [WAVE](https://wave.webaim.org/) · [Pa11y](https://pa11y.org/).
- Screen readers: the [NVDA](https://www.nvaccess.org/) screen reader on Windows, and the built-in VoiceOver (Apple) and TalkBack (Android).
- Patterns: the [ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/).

Automated tools find only some of the problems. Phase 09 covers manual checks and usability evaluation.

**17. Sound and haptic feedback.** [Web Audio API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API) · [Howler.js](https://howlerjs.com/) · [Tone.js](https://tonejs.github.io/) · [Freesound](https://freesound.org/) (each sound has its own Creative Commons licence, some non-commercial) · Apple's [Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics) guidelines · Android's [haptics design principles](https://developer.android.com/develop/ui/views/haptics/haptics-principles) · the [Vibration API](https://developer.mozilla.org/en-US/docs/Web/API/Vibration_API). On the web, vibration works mainly in Chromium browsers on Android: Safari, including on iOS, doesn't support it, and Firefox removed it. See §6.

**18. Realistic mock data and content generation.** [Faker](https://fakerjs.dev/) (locale-aware names, addresses and dates) · [Mock Service Worker](https://mswjs.io/) (mock APIs, including slow and failing responses for loading and error states) · [Mockaroo](https://www.mockaroo.com/) (dataset generator with free and paid plans) · [Big List of Naughty Strings](https://github.com/minimaxir/big-list-of-naughty-strings) (edge-case input) · [Falsehoods programmers believe about names](https://www.kalzumeus.com/2010/06/17/falsehoods-programmers-believe-about-names/). Generated data is still illustrative data:
- label it as illustrative;
- include worst cases (long names, empty values, many items);
- never let it pose as real metrics (SKILL.md, Floor F8).

**19. Responsive testing and browser compatibility.** [Baseline](https://web.dev/baseline) · [Can I use](https://caniuse.com/) · [MDN browser compatibility data](https://github.com/mdn/browser-compat-data) · [Playwright](https://playwright.dev/) (screenshots in Chromium, Firefox and WebKit at any viewport size) · [Responsively App](https://responsively.app/) (many viewports side by side). Emulators don't replace a real phone for touch, performance and haptics.

**20. Design system documentation.** [Storybook](https://storybook.js.org/) · [Histoire](https://histoire.dev/) (Vue and Svelte) · [Ladle](https://ladle.dev/) (React) · [The Component Gallery](https://component.gallery/) (how other design systems name and document components) · [Adele](https://adele.uxpin.com/) (a repository of public design systems). The handoff (`10-handoff.md`) sets what the documentation must contain.

## 3. Discovery directories, and looking beyond them

Use these directories to discover more resources. They were checked on 2 December 2026.

| Directory | What it is | Use it for | Watch for |
|---|---|---|---|
| [buildcool.sh/resources](https://buildcool.sh/resources) | About 100 hand-picked tools (components, motion, visual effects, textures, 3D, AI tools, inspiration), filterable by free, free + paid, or open source | Emerging motion, effect and texture tools | Many component entries are built on shadcn/ui (§7). Trend-led effects such as "liquid glass" need the reason test (`08-anti-ai-design.md`). Some tools copy existing websites: never use them on someone else's product |
| [designresources.dev](https://designresources.dev/) | A searchable, independent site built from [bradtraversy/design-resources-for-developers](https://github.com/bradtraversy/design-resources-for-developers), an MIT-licensed list of about 1,250 resources. Marks entries as free, open source or no-signup | Broad sweeps: fonts, colours, icons, CSS, animation, design tools | Entries are listed, not evaluated: apply §8 |
| [Open Source Design — links](https://opensourcedesign.net/resources/links/) | About 140 openly licensed tools, icons, fonts, images and articles, from the Open Source Design community | Openly licensed assets and open-source design tools | Some works carry their own licences: check each one |
| [400 Free Design Resources](https://github.com/noahelhadedy/400-free-design-resources) | One designer's list of about 445 free resources: fonts, icons, illustrations, 3D, textures, mockups, colour, sound, accessibility | Free assets and small tools | "Free" here doesn't mean open source; licences vary per resource |

Then look beyond the lists:
- GitHub, including topic pages and curated "awesome" lists.
- npm.
- Official documentation, and open-source design systems.
- Figma Community and specialist design communities.
- Developer showcases, and new or emerging open-source projects.

Check who maintains a list and when it last changed. Prefer the original over copies: lists are often republished, and corrections land in the original.

Look for specialist solutions rather than always reaching for a general-purpose UI kit:

| If the product needs | Research |
|---|---|
| Advanced tables | Spreadsheet and data-grid libraries |
| Complex charts | Data-visualisation engines |
| A data story | Scroll-driven narrative tools and chart-choice guides |
| Enterprise forms | Accessible form components and validation |
| Sophisticated motion | Animation runtimes |
| Geographic interfaces | Mapping libraries and tile providers |
| AI features | AI interaction pattern guides, before any chat kit |
| A unique visual identity | Typography, icon, texture and shader resources |

## 4. Exploration rules

- **Start from the product's needs:** the blueprint, the research and the visual direction, not a gallery of effects.
- **Prefer original and less-explored solutions when they add meaningful value,** but never put novelty above quality.
- **Never choose a resource just because it's visually impressive.** It has to do a job for the user.
- **Investigate the official documentation and the live examples.** Try the demos with a keyboard, at 200% zoom, with reduced motion turned on and at a narrow width.
- **Verify licence, commercial use, maintenance and framework compatibility** (§8), and tell open-source resources apart from free commercial products.
- **Don't introduce unnecessary dependencies** (§11).
- **Don't keep recommending the same popular libraries.** The starting points in §2 are where a search begins, not a new default set. Search again for each project, and choose for this product's needs.
- **Never let a visual effect compromise usability, accessibility or performance** (§6).

## 5. Creative opportunities: at least three per project

For every project at Full or Focused depth, identify **at least three opportunities** where an alternative resource or creative technique could improve the product. Tie each one to a specific screen, moment or problem from the research. For example:
- a distinctive typographic composition instead of another generic heading;
- a custom data visualisation instead of a conventional chart;
- a meaningful transition instead of a static screen change;
- a carefully designed texture instead of a generic gradient;
- a contextual interaction instead of another generic button;
- a custom component instead of an unmodified library component.

These are opportunities to investigate, not requirements to implement. Some won't be worth it, and finding that out is a valid result.

| Opportunity | Where (screen or moment) | The generic default it replaces | What it does for the user (trace it to the research) | Techniques or resources | Costs and risks: performance, accessibility, effort, licence | Recommendation |
|---|---|---|---|---|---|---|

**Experiment before proposing.** When an opportunity is promising but uncertain, build a small throwaway prototype (in a code project, in `design/explorations/experiments/`). Check:
- the frame rate with the CPU throttled;
- reduced motion;
- keyboard and screen-reader access;
- contrast over the busiest area;
- what happens when it fails to load.

Report what you learned, including the limitations.

**Where they go**
- **Phase 06:** let the art directions use the promising opportunities. They often become signature elements (`06-visual-direction.md` §6.2 F). Show the strongest ones in the sample screens, and list all of them at Gate 2 with your recommendation.
- **Phase 07:** implement only the ones the user approved, and critique them like everything else (`07-ui-craft.md` §7.10). Drop any that hurts usability.

## 6. Guardrails for effects, motion, sound and haptics

Visual effects, creative coding, motion, sound and haptics must earn their place, and must not cost usability, accessibility or performance.

- **A job, not decoration.** Apply the reason test from `08-anti-ai-design.md` to every effect.
- **Performance**
  - Load heavy libraries (WebGL, 3D, large chart engines) only on the screens that use them.
  - Pause animation when it's off screen or the tab is hidden, and cap canvas resolution on high-density displays.
  - Test on a mid-range device, or with the CPU throttled.
  - On data-heavy and enterprise screens, effects must never slow down repetitive work.
- **Fallbacks.** Provide a static fallback when WebGL is unavailable or fails, and keep the content complete and usable without the effect.
- **Motion**
  - Respect `prefers-reduced-motion`.
  - Anything that moves, blinks or scrolls automatically for more than five seconds needs a way to pause, stop or hide it (WCAG SC 2.2.2).
  - Nothing flashes more than three times a second (SC 2.3.1).
- **Contrast.** Text over a texture, image or shader must meet contrast against the busiest part of the background behind it. Measure it there.
- **Sound**
  - Never autoplay sound. Keep it off by default unless audio is the product's core.
  - Audio that plays automatically for more than three seconds needs a way to pause it or control its volume (SC 1.4.2).
  - Never make sound the only signal: pair it with a visual one.
- **Haptics.** Use them to reinforce other feedback, never as the only feedback. Follow the platform guidelines, and remember that web support is limited (§2, category 17).
- **Custom data visualisation.** It needs the same accessibility as a standard chart: a text summary or a data table, keyboard access, and meaning that doesn't depend on colour alone.

## 7. The default-avoid list

Don't use these as the default design foundation:
- **Lucide**
- **Phosphor Icons**
- **shadcn/ui**
- **Radix UI**
- **Base UI**

Don't use them just because they're familiar or convenient. Use one only if the user explicitly approves an exception. Familiar defaults are a large part of why AI-generated products look and behave alike, and avoiding them forces a deliberate choice.

Raise these related cases with the user rather than deciding alone:
- Ports and derivatives, such as shadcn-vue, shadcn-svelte, or Reka UI (the successor to Radix Vue).
- Kits built on one of the five. Many AI chat kits and animated-component collections are built on shadcn/ui or Radix UI.
- An existing codebase that already uses one of the five. Don't silently remove it or silently build more on it: ask.

## 8. Evaluate every shortlisted resource

Check each candidate against official sources, not a blog post or a directory listing: the official website, documentation and live examples, the LICENSE file in the official repository, and the package metadata for the exact version you'd install.

1. Official website, documentation and live examples
2. Repository, latest release and maintenance activity (recent releases, responsive issues, more than one maintainer)
3. Licence and commercial use: is it genuinely open source (an OSI-approved licence) or only free to use? Are there attribution, field-of-use or redistribution restrictions?
4. Free versus paid features: which parts need a paid licence?
5. Framework compatibility and rendering approach (for example, server-side rendering)
6. Accessibility: keyboard use, focus management, ARIA, screen readers. Look for documented behaviour
7. Customisation: can it take the approved visual direction without a fight?
8. Design quality and visual flexibility
9. Performance and bundle impact: dependencies, size, peer requirements
10. Suitability for the project's complexity (not a heavy kit for two components)
11. Known limitations
12. Better alternatives

Never recommend a resource just because it's popular, and never assume something is open source because it's free.

**Third-party agent skills, design kits and MCP servers** need one more check, because they change how the agent works:
- Read every file before installing. Scripts and hooks run code, and hooks can change the agent's settings.
- Install hooks only with the user's explicit approval.
- Prefer adopting a kit's methods over installing its house style: a kit's fixed look (required hover lifts, banned hues, a single font list) can conflict with the approved direction and with this skill's rules.
- For an MCP server, check who runs it, what it can read and write, and its free limits.

### Kinds of licence, and examples worth knowing

Licences differ, and they change. These examples show the differences to look for. Verify the current terms yourself, because they may have changed since this was written.

- **Open-source software licences** (OSI-approved, such as MIT, Apache-2.0, BSD, ISC or MPL): most of the libraries above. Still read the LICENSE for the version you'd install.
- **Custom licences that allow commercial use:** free, but not open source, often with conditions.
  - **GSAP** became free for commercial use in 2025 after Webflow acquired it, under its own "Standard 'No Charge' License", with restrictions.
  - **Remix Icon:** older versions were Apache-2.0. Later versions use its own "Remix Icon License", which was updated again in January 2026, and some Linux distributions have treated its status as unclear.
  - **unDraw** has its own licence: commercial use without attribution, but with restrictions, for example on redistributing the illustrations as packs, replicating unDraw, or using them for machine learning.
  - **Fontshare** fonts use the foundry's own free font licence, not the SIL Open Font License.
- **Free asset licences:**
  - Fonts: most Google Fonts families use the SIL OFL, but check each family.
  - Photos: the Unsplash and Pexels licences are free but not CC0, and they restrict some uses. Both bar compiling photos into a competing service; Pexels also bars scraping, bulk or automated collection, and machine-learning use. Unsplash+ images carry a separate paid licence that bars AI and machine-learning use.
  - Creative Commons licences on Openverse and Wikimedia Commons vary per file (CC0, attribution-only, NonCommercial and others).
- **Licences that vary per item:**
  - **Shadertoy shaders:** many carry the non-commercial CC BY-NC-SA 3.0, which is widely reported as the site's default unless the author states otherwise. Check the shader's header and the site's terms before using one in a commercial product.
  - **Freesound** sounds are CC0, attribution or non-commercial, per file.
  - Check the individual item, not the site.
- **Free tiers with usage restrictions:**
  - Hugeicons offers a free set and a paid Pro set: check what the free licence allows before commercial use.
  - Map tile providers have their own usage terms.
  - Rive's runtimes are open source, while its editor is a separate product with its own plans.
  - Hosted tools such as Spline, Datawrapper and Mockaroo are free to start but aren't open source. Check what the free plan allows, including commercial use and export.
- **Paid features and premium dependencies:**
  - AG Grid: Community is open source; Enterprise features are paid.
  - RevoGrid: the core is MIT; RevoGrid Pro is paid.
  - FullCalendar: some views are paid premium plugins.
  - Motion: the library is open source; Motion+ is a paid toolkit on top.
  - Highcharts and Handsontable: a commercial licence is required for commercial use.
- **A design system's code licence doesn't cover everything it shows:** Fluent 2's typeface, Segoe UI, is a Microsoft font rather than an open font.

## 9. Compare alternatives

For each important category, compare two or three suitable candidates when they exist:

| Resource | Category | Best use | Licence (link to the official text) | Advantages | Limitations |
|---|---|---|---|---|---|

Then explain which resources are worth using for this project and why. "None: native HTML and CSS" is a valid answer when it's viable.

## 10. Design first, library second

This is mandatory. Never let a library dictate the product's visual identity. The design direction is established independently (Phase 06), and libraries serve it: interaction logic, accessibility, specialised functionality and efficient implementation. Customise their appearance to the approved design system, and don't accept default styles because they came in the box. A component library is a technical foundation, not a finished design.

## 11. Avoid unnecessary libraries and combinations

Before adding any dependency, ask whether the platform already does it. Native HTML and CSS now cover a lot: `<dialog>`, the Popover API, `<details>`, built-in form validation, CSS grid, container queries, `:has()` and view transitions. Don't introduce a dependency when a simple native implementation is enough.

Prefer:
- one appropriate component foundation;
- one consistent icon family;
- specialist libraries for charts, tables, maps, animation or creative effects only where they're needed;
- custom components when they add meaningful value.

Never install several libraries that solve the same problem. Every dependency must earn its place, because it brings weight, licence questions and upgrade work.

## 12. Resource approval

Before installing unfamiliar dependencies or making major architectural changes, present:
- the selected resources and why they're needed;
- their documentation and licences (links to the official texts);
- their limitations;
- the combination you recommend.

Get the user's approval before introducing significant new dependencies. Present this right after Gate 2, or at Gate 2 if you already know what the recommended direction needs.

- Native HTML and CSS need no approval.
- If the user has delegated a choice ("pick the icon set yourself"), make it and verify the licence from the official source. Report the name, your reason, the licence link and whether commercial use is allowed. No separate stop is needed.
- If the codebase already uses a default-avoided library, raise it (§7).

```markdown
## Recommended resources
| Need | Choice | Version | Licence (link) | Commercial use | Why | What we customise |
|---|---|---|---|---|---|---|
## Creative opportunities — what we're pursuing, and what we dropped and why
## Not needed — and why
## Decisions I need from you
```

In a code project, save this as `design/07-resources.md`.

## 13. The aim

Discover resources and techniques that help the product move beyond conventional AI-generated patterns. Choose them for visual freedom, component quality, interaction craft, accessibility, performance, maintainability and originality.

Don't just build interfaces with the tools that happen to be available. Explore what's possible, understand the limitations, experiment with suitable techniques, and create a distinctive experience.

**Use technology to expand design possibilities, not to replace design judgement.**
