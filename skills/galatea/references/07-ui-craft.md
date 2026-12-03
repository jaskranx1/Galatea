# Phase 07 — High-fidelity UI craftsmanship & design execution

**Goal:** turn the approved strategy, flows, screen structure and visual direction into a polished, coherent, production-quality interface.
**Output:** a resource shortlist (when new dependencies are needed) · the benchmark screen (**Gate 3**) · the remaining screens · design review notes (critique rounds and the final quality gate).

Start only after Gate 2 — or, at Focused depth, inside the existing design system after Gate 1.

The target and the execution standard for every idiom are in `current-craft.md`. Don't sacrifice usability for visual experimentation, or visual quality for implementation convenience without explaining the trade-off.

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

Don't generate the whole product in one pass. Start with the most important or most representative screen and build it to full quality: realistic content, the final type and colours, the relevant components and interactions, and its key states.

This screen becomes the visual benchmark for the rest of the product. Critique and refine it (§7.10) before scaling: spreading an unfinished direction across the product multiplies every flaw.

**Gate 3.** When there's more than one screen to build, show the benchmark, summarise the decisions it sets (composition, density, component treatment) and get the go-ahead before extending it. A request for a defined set of screens in one go counts as the go-ahead: still build, critique and refine the benchmark first, and say you worked in that order. With a single screen, the benchmark is the deliverable.

## 7.3 UI composition

Apply the composition rules, layout patterns, hierarchy order, component structures and density factors in `design-decisions.md` §2–6, and check:
- **Layout:** a consistent grid, precise content widths and exact alignment; no arbitrary containers or unnecessary cards.
- **Hierarchy:** the primary information reads first, with one obvious primary action per view, in the order of the Phase 04 content ranking.
- **Content:** the product's real language, labels and values. Where sample content is needed, make it plausible for the domain, with worst cases such as very long names and empty values, and label it illustrative. Empty states give useful guidance. Data-heavy screens have aligned columns, consistent formats and scannable numbers. A chart belongs only if it answers a question from the research with data the product will actually have (F8).
- **Components:** consistent control sizes, proper variants and the density the task needs; experts doing repetitive work usually want more. No mixed component styles.
- **Refinement:** baselines · text alignment · icon alignment (optical, not only mathematical) · line heights · column widths · padding · border contrast · divider placement · hover, focus and selected states · content wrapping · overflow and truncation. An interface isn't finished just because all the elements are present.

## 7.4 Component and UI library discovery

Find what the build needs with `07-resource-discovery.md`: it owns the library policy (§7), the evaluation criteria, the guardrails for effects and the approval rules. Implement the creative opportunities the user approved at Gate 2, and only those.

A component library is an implementation resource, not a visual direction. Primitives are fine; their default styling is not. Style every component to the approved direction, and build custom components where libraries can't deliver the visual or behavioural quality needed. Don't install unnecessary dependencies.

## 7.5 Iconography and visual assets

Use one consistent icon family. Evaluate candidates on stroke weight, visual weight, proportions, optical alignment, corner treatment, filled versus outlined styles (and how active and inactive states use them) and semantic clarity. Choose a family that complements the visual direction, and record why. Sizes, stroke and alignment rules are in VDI §9.1.

For product-specific actions that no existing icon communicates, draw custom SVG icons on the same grid, stroke and corner treatment as the family.

For illustrations and images, start from the material inventory and apply the deletion test (VDI §9.2). Every visual asset needs a purpose.

## 7.6 Interaction and micro-interaction design

Design how the interface behaves, not only how it looks. Consider, where they serve the task: contextual actions · inline editing · progressive disclosure · smart defaults · keyboard shortcuts · search and filtering · bulk actions · drag and drop (with a single-pointer alternative) · expandable content · contextual tooltips · confirmation patterns · undo · persistent selections · meaningful loading feedback · context-sensitive navigation.

For every significant interaction, specify:

| Interaction | Trigger | Initial state | User action | System response | Visual feedback (and timing) | Resulting state | Failure behaviour | Recovery path |
|---|---|---|---|---|---|---|---|---|

Motion follows VDI §10: a function for every animation, decided by how often the user sees it. Motion that slows productive work or distracts is a defect.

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

Use only the locked tokens (VDI §13): no arbitrary values ("padding: 13px"), no stray radii. A new value joins the system deliberately or isn't used. In code, `scripts/design_lint.py` reports stray spacing, radius, shadow and colour values.

## 7.10 Design critique and iterative refinement

This step is mandatory. After each major screen, critique it as a strict senior product designer reviewing someone else's work (`design-decisions.md` §11): assume there are problems and find them, but record only real ones.

Look at the real thing, next to a reference. Run the comparison loop in `implementation-workflow.md` steps 4–8: render the screen, place it beside the approved sample or the closest benchmark, list the five biggest craft differences, fix them and re-render. Run at least two rounds on the benchmark screen and record each in the design review notes. Then, not instead, run `scripts/design_lint.py`, `scripts/contrast_check.py` and the visual QA lenses (VDI §12). Never judge a screen from its code alone, and never claim it works because the code was generated.

**Get a fresh pair of eyes.** For the benchmark at Full and Focused depth, convene the review round in `design-council.md` §5: a design director who didn't build the screen, a usability and access lens, and an evidence checker. Without subagents, run it in-thread and say so.

Put the findings in the defect list (`implementation-workflow.md` step 6), three most significant first, and fix them as `design-decisions.md` §11 describes until the completion criteria are met (`implementation-workflow.md` step 9). Run the differentiation check (`design-decisions.md` §8) before you call a screen finished. In a code project, keep each round in `design/07-design-review.md`.

## 7.11 Final design quality gate

Before presenting the final screens, check that each one met the completion criteria (`implementation-workflow.md` step 9). Then audit the complete design:
- **Product relevance:** it solves the approved problem.
- **Visual identity:** one distinctive, consistent visual language that still matches the approved direction lines (no drift), with the signature where the direction placed it.
- **Craft:** intentional composition, a readable type hierarchy, consistent and accessible colour, precise spacing, the right component variants with consistent behaviour, clear and predictable interactions.
- **Creative techniques:** each one does a job, has a fallback and reduced-motion behaviour, and costs no usability, accessibility or performance (`07-resource-discovery.md` §6).
- **Content and density:** realistic, meaningful content at the density the actual tasks need.
- **Responsiveness, accessibility and edge cases:** the layout adapts to the target devices; controls and content are accessible; important states and exceptions are covered.

If an area is weak, improve it before presenting. Check the major decisions against the final decision standard (`design-decisions.md` §12): a screen isn't complete just because it renders without errors. At Full and Focused depth, run the council's final review across the whole set of screens (`design-council.md` §5). Don't claim the design is production-ready or user-validated unless that has been demonstrated.

Present the final design with: what was designed · the key design decisions (from the decision record, `design-decisions.md` §9) · important interactions · reusable components · remaining limitations · what was checked and what couldn't be validated (`implementation-workflow.md` step 9) · items that need user or stakeholder validation. Then run the Phase 08 check and the Phase 09 validation.

## Output by environment

- **Code project:** implement in the existing stack and conventions, after inspecting them (`implementation-workflow.md` step 2); tokens as CSS custom properties (or the project's theming system); semantic HTML first; components with all their states; responsive through fluid layout plus container and media queries. With no project, build a standalone HTML/CSS/JS prototype — one folder, no build step — and keep sample data in a separate, clearly named file so it's obviously illustrative.
- **claude.ai / Claude Design canvas:** build the screens as the design or artifact, using the approved tokens — benchmark screen first. Don't start from generic templates.
- **Figma** (when connected and wanted): variables for tokens, components with variants for states.

For every screen, include the states that matter (at least default, loading, empty and error) and both desktop and mobile layouts.
