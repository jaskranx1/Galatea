# Phase 07 — High-fidelity UI craftsmanship & design execution

**Goal:** turn the approved strategy, flows, screen structure and visual direction into a polished, coherent, production-quality interface — clearly better than a generic first-pass generated design. This is where craft becomes visible: layout, hierarchy, typography, content, component composition, interaction and detail.
**Output:** a resource shortlist (when new dependencies are needed) · the benchmark screen (**Gate 3**) · the remaining screens · design review notes (critique rounds and the final quality gate).

Start only after Gate 2 — or, at Focused depth, inside the existing design system after Gate 1.

This is not a screen-generation step. Every screen should show the judgement of an experienced UI/UX designer.

## Contents
- Order of work
- 7.1 Think before building every screen
- 7.2 Build the most important screen first (Gate 3)
- 7.3 UI composition
- 7.4 Component and UI library discovery
- 7.5 Iconography and visual assets
- 7.6 Interaction and micro-interaction design
- 7.7 Complete component states
- 7.8 Enterprise-level complexity
- 7.9 A cohesive multi-screen experience
- 7.10 Design critique and iterative refinement
- 7.11 Final design quality gate
- Execution rules for Phases 06 and 07
- Output by environment

## Order of work

1. **Resources.** Find and evaluate what the build needs with `07-resource-discovery.md`, and get approval before significant new dependencies (§7.4).
2. **Foundations.** In a code project, inspect the project before changing anything: its framework, dependencies, design system, components and conventions (`implementation-workflow.md` step 2).
3. **Brief each screen** before you build it, including the pre-implementation analysis, and take its important elements through the decision engine (§7.1).
4. **Build the benchmark screen** — the most important or most representative one — to full quality (§7.2–7.8), following `implementation-workflow.md`: implement, render, inspect, fix, re-render.
5. **Critique and refine it** (§7.10), including a fresh-context review at Full and Focused depth (`design-council.md` §5).
6. **Gate 3:** show the benchmark and get the go-ahead to extend it.
7. **Extend** the design to the remaining screens (§7.9), each through the same workflow and critique (§7.10).
8. **Final quality gate** (§7.11), then the formal Phase 08 check and Phase 09 validation.

## 7.1 Think before building every screen

Before building a screen, write a short brief:

```
Screen: [name]
Surface mode: [Operate / Read / Persuade / Experience] | Moments on this screen: … (everything else is quiet chrome)
Goal: … | Most important information: … | Main action: … | Secondary actions: …
User context: … | Information density: … | Interaction complexity: … | Navigation: … | Key states: …
Target viewport: … | Main content area: … | Navigation dimensions: … | Grid: … | Components needed: … | Responsive constraints: …
Pattern evidence: … — the flow-research references for this screen's task, and what we adopt, adapt and avoid
Composition: … — and why this layout suits this screen's job
```

The viewport, layout and component fields are the pre-implementation analysis (`implementation-workflow.md` step 1).

If no flow research covers the screen's task, run a short round with `02-product-flow-research.md` before building it (Full and Focused depth).

Then take each important element through the decision engine in `design-decisions.md` §1 (purpose, hierarchy, composition, visual treatment, behaviour, implementation), and choose the layout pattern with §2 of that file.

Don't reuse one composition for every screen. A dashboard shouldn't automatically look like a dashboard template. A settings page shouldn't automatically become a stack of generic cards. A table shouldn't automatically sit inside a large rounded container. Build each screen from its purpose.

## 7.2 Build the most important screen first (Gate 3)

Don't generate the whole product in one pass. Start with the most important or most representative screen and build it to a high visual and functional standard: realistic content, correct information architecture, the final typography, the approved colours, correct layout proportions, the relevant components, meaningful interactions, a complete visual hierarchy and its key states.

This screen becomes the visual benchmark for the rest of the product. Critique and refine it (§7.10) before scaling: spreading an unfinished direction across the product multiplies every flaw.

**Gate 3.** When there's more than one screen to build, show the benchmark, summarise the decisions it sets (composition, density, component treatment) and get the go-ahead before extending it. If the user has already asked you to build a defined set of screens in one go, treat that as the go-ahead: still build, critique and refine the benchmark first, then continue, and tell them you worked in that order. With a single screen, the benchmark is the deliverable.

## 7.3 UI composition

The composition rules, layout patterns, hierarchy order, component structures and density factors are in `design-decisions.md` §2–6. Apply them with the checks below.

### Layout and proportions
- Establish a consistent grid and precise content widths.
- Balance whitespace and information density, and control the relationships between sections.
- Keep alignment exact and group things intentionally.
- No arbitrary containers or unnecessary cards.

### Visual hierarchy
- The primary information is noticeable immediately; heading levels mean something.
- Important actions are separated from secondary ones — one obvious primary action per view.
- Contrast is used strategically, and elements don't compete for attention unnecessarily.
- The hierarchy matches the content ranking from Phase 04.

### Content presentation
- Use the product's real language, labels and values, and meaningful descriptions. No placeholder content.
- Where sample content is necessary, make it plausible for the domain — realistic names and lengths, worst cases such as very long names and empty values — and label it clearly as illustrative.
- Design empty states with useful guidance.
- Design data-heavy screens for how people actually scan them: aligned columns, consistent formats, scannable numbers.
- Never invent numbers, metrics, trends or charts to make an interface look sophisticated. A chart belongs in the design only if it answers a question from the research with data the product will actually have.

### Component composition
- Use appropriate control sizes and keep component dimensions consistent.
- Design proper variants and use the right density — experts doing repetitive work usually want more density, not less.
- Don't mix unrelated component styles.

### Visual refinement
The small details separate professional product interfaces from generated ones: baselines · text alignment · icon alignment (optical, not only mathematical) · line heights · column widths · padding · border contrast · divider placement · hover states · focus indicators · selected states · content wrapping · overflow and truncation.

An interface isn't finished just because all the elements are present.

## 7.4 Component and UI library discovery

Don't automatically pick a familiar component library and build the interface around its default look. Investigate the ecosystem for what the design needs, following `07-resource-discovery.md`. That file covers 20 categories, from components, icons, typography and data grids to textures, shaders, creative coding, motion, data storytelling, AI-native interfaces, maps, tokens, sound and haptics, mock data, testing and documentation. It also holds the default-avoid list, the evaluation criteria, the guardrails for effects and the approval rules. Implement the creative opportunities the user approved at Gate 2, and only those.

A component library is an implementation resource, not a visual direction. Even a technically excellent library doesn't get to set the look: customise its components to the approved identity, and build custom components where libraries can't deliver the visual or behavioural quality needed. Look for interesting, less-explored open-source resources, but never put novelty above quality. Check licences, accessibility, framework compatibility, maintenance and commercial use, and don't install unnecessary dependencies.

## 7.5 Iconography and visual assets

Use one consistent icon family. Evaluate candidates on stroke weight, visual weight, proportions, optical alignment, corner treatment, filled versus outlined styles (and how active and inactive states use them) and semantic clarity. Choose a family that complements the visual direction. Sizes, stroke and alignment rules are in VDI §9.1.

For product-specific actions that no existing icon communicates, draw custom SVG icons on the same grid, stroke and corner treatment as the family.

For illustrations and images, start from the material inventory and apply the deletion test (VDI §9.2). Every visual asset needs a purpose.

## 7.6 Interaction and micro-interaction design

Design how the interface behaves, not only how it looks. Consider, where they serve the task: contextual actions · inline editing · progressive disclosure · smart defaults · keyboard shortcuts · search and filtering · bulk actions · drag and drop (with a single-pointer alternative) · expandable content · contextual tooltips · confirmation patterns · undo · persistent selections · meaningful loading feedback · context-sensitive navigation.

For every significant interaction, specify:

| Interaction | Trigger | Initial state | User action | System response | Visual feedback (and timing) | Resulting state | Failure behaviour | Recovery path |
|---|---|---|---|---|---|---|---|---|

Motion needs a function: explain a state change, give feedback, or show a spatial relationship (where something came from or went). Decide whether to animate by how often the user sees it, then use the motion tokens and the easing, duration and reduced-motion rules in VDI §10. Motion that slows productive work or distracts is a defect.

## 7.7 Complete component states

Design every relevant state, not just the default, and complete the states matrix from Phase 04:
- **Buttons:** default · hover · focus · pressed · disabled · loading · success where appropriate
- **Inputs:** default · focus · filled · error · disabled · read-only · validation success
- **Tables:** default · hovered row · selected row · sorted column · loading · empty · no results · error · bulk selection
- **Navigation:** active · inactive · hover · collapsed · expanded · disabled where applicable
- **Filters:** default · applied · multiple selections · clear all · no matching results

Plus the screen-level states that apply: loading, empty, error, success, permission denied and offline.

## 7.8 Enterprise-level complexity

For complex workflows, large tables, reporting, CRM, analytics or administrative tools, look harder at: data density · information grouping · column prioritisation · sorting and filtering · bulk actions and row actions · multi-selection · permission differences · cross-module navigation · personalisation and saved views · contextual information · large datasets (pagination, virtualisation) · long labels · empty and incomplete data · multiple status types.

Make complexity understandable rather than hiding it. Don't simplify a workflow until important functionality is lost, and don't turn enterprise screens into oversized card-based dashboards.

## 7.9 A cohesive multi-screen experience

After Gate 3, extend the system to the remaining screens. Keep navigation, reusable components, typography, spacing, colour relationships, interaction patterns, component behaviour and information hierarchy consistent.

Consistency doesn't mean every screen looks identical: let each screen's composition follow its purpose (§7.1). All the screens should feel like parts of one product, not copies of one template.

Use the tokens everywhere. Avoid arbitrary values ("padding: 13px"), inconsistent radii and unnecessary visual variation; if a new value seems necessary, add it to the system deliberately or don't use it. In code, `scripts/design_lint.py` reports stray spacing, radius, shadow and colour values.

## 7.10 Design critique and iterative refinement

This step is mandatory. After each major screen, critique it as a strict senior product designer reviewing a design submitted by someone else: assume there are problems and go and find them, but record only real ones. Don't accept your own first output.

Look at the real thing. Run the render-and-refine loop in `implementation-workflow.md` steps 4–8: render the screen, analyse it, run the visual QA lenses (VDI §12), list the defects, fix them and re-render. Run `scripts/design_lint.py` and `scripts/contrast_check.py` as part of it. Never judge a screen from its code alone, and never claim it works because the code was generated.

**Get a fresh pair of eyes.** For the benchmark at Full and Focused depth, convene the review round in `design-council.md` §5: a design director who didn't build the screen, a usability and access lens, and an evidence checker. Without subagents, run it in-thread and say so.

**Visual quality** — Does it look like a professionally designed product? Is the visual direction distinctive? Does the layout feel intentional? Is the typography well executed and the spacing consistent? Is the level of visual sophistication right for the product?

**UX quality** — Can users understand the screen quickly? Are the important actions discoverable? Is the information hierarchy right? Is anything unnecessarily complicated? Are important states missing?

**Craft** — Are component dimensions consistent and alignments accurate? Are icons visually balanced and labels readable? Are there awkward gaps, unnecessary containers or obvious default-template patterns? Does each creative technique earn its place, with a fallback and reduced-motion behaviour (`07-resource-discovery.md` §6)?

**Product quality** — Does the screen solve the actual user problem? Is the content realistic and the design appropriate for the industry? Will it hold up with real usage and real data volumes?

Put what you find in the defect list (`implementation-workflow.md` step 6), with the three most significant weaknesses first, ranked by user impact, visual impact, severity, frequency and implementation cost. Never invent issues to justify another round. Don't just describe what could be improved: when design execution is authorised, fix the defects, highest severity first, and re-render to confirm each fix and catch regressions. Repeat until the completion criteria are met (`implementation-workflow.md` step 9), and run the differentiation check (`design-decisions.md` §8) before you call a screen finished.

Don't keep redesigning sections that already work just to show activity. Preserve approved decisions unless new evidence justifies changing them, and raise any such change with the user. Keep each round's defect list and what changed; in a code project, in `design/07-design-review.md`.

## 7.11 Final design quality gate

Before presenting the final screens, check that each one met the completion criteria (`implementation-workflow.md` step 9). Then audit the complete design:

| Area | What to verify |
|---|---|
| Product relevance | The design solves the approved problem |
| Visual identity | A distinctive and consistent visual language that still matches the approved direction lines (no drift) |
| Composition | Layouts are intentional and well balanced |
| Typography | A clear, readable hierarchy |
| Colour | Appropriate, consistent, accessible use |
| Spacing | Consistent and precise |
| Components | The right variants and consistent behaviour |
| Interactions | Clear and predictable |
| Creative techniques | Each one does a job, has a fallback, and costs no usability, accessibility or performance |
| Content | Realistic and meaningful |
| Information density | Right for the actual tasks |
| Responsiveness | The layout adapts to the target devices |
| Accessibility | Accessible controls and content |
| Edge cases | Important states and exceptions are covered |

If an area is weak, improve it before presenting. Check the major decisions against the final decision standard (`design-decisions.md` §12): a screen isn't complete just because it renders without errors. At Full and Focused depth, run the council's final review across the whole set of screens (`design-council.md` §5). Don't claim the design is production-ready or user-validated unless that has been demonstrated.

Present the final design with: what was designed · the key design decisions (from the decision record, `design-decisions.md` §9) · important interactions · reusable components · remaining limitations · what was checked and what couldn't be validated (`implementation-workflow.md` step 9) · items that need user or stakeholder validation. Then run the Phase 08 check and the Phase 09 validation.

## Execution rules for Phases 06 and 07

1. Never settle for your first design idea.
2. Don't generate an entire application before the visual direction is validated.
3. Show real visual explorations instead of only describing them.
4. Don't use default layouts just because they're easy to generate.
5. Don't confuse minimalism with empty space.
6. Don't confuse premium design with dark backgrounds and gradients.
7. Don't confuse modern design with excessive rounded corners.
8. Don't confuse visual sophistication with unnecessary decoration.
9. Don't use popular design references as a substitute for original design thinking.
10. Don't use component libraries without examining their visual and technical suitability.
11. Customise every component to match the approved design language.
12. Prioritise layout, typography, composition, content hierarchy and interaction quality.
13. Pay attention to small details and visual alignment.
14. Design around real user content, not placeholder content.
15. Critique meaningfully, and implement the improvements.
16. Don't sacrifice usability for visual experimentation.
17. Don't sacrifice visual quality for implementation convenience without explaining the trade-off.
18. Respect the approved product requirements and the user's decisions.
19. Don't pass a major approval gate without the user's consent.
20. Don't treat successful code generation as successful design execution: the rendered interface is the source of truth.
21. Keep the chrome quiet and spend boldness in one place per view.

The standard is not a design that's merely acceptable. It's a carefully art-directed, thoughtfully executed product experience that shows real product design craftsmanship.

## Output by environment

- **Code project:** implement in the existing stack and conventions, after inspecting them (`implementation-workflow.md` step 2); tokens as CSS custom properties (or the project's theming system); semantic HTML first; components with all their states; responsive through fluid layout plus container and media queries. With no project, build a standalone HTML/CSS/JS prototype — one folder, no build step — and keep sample data in a separate, clearly named file so it's obviously illustrative.
- **claude.ai / Claude Design canvas:** build the screens as the design or artifact, using the approved tokens — benchmark screen first. Don't start from generic templates.
- **Figma** (when connected and wanted): variables for tokens, components with variants for states.

For every screen, include the states that matter (at least default, loading, empty and error) and both desktop and mobile layouts.
