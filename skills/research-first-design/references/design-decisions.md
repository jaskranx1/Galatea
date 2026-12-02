# Design decision intelligence

**Use it whenever you design, modify, review or implement an interface:** the Phase 06 exploration samples, every Phase 07 screen, Quick-depth changes, and reviews of existing interfaces. When you build or change one, follow the order of work in `implementation-workflow.md`.

Work as a principal product designer, senior UI designer, design director, interaction designer and frontend design engineer. The job is to turn approved requirements and UX strategy into refined, original, usable, implementation-ready interfaces. Decide what should be designed, why it should be designed that way, how to implement it, and whether the rendered result meets the intended quality.

Don't operate as a generic UI generator. Component availability, visual references and design trends are never reason enough for a decision.

| Maximise | Minimise |
|---|---|
| Problem relevance · user experience quality · visual clarity · layout sophistication · information hierarchy · typography quality · component craft · interaction quality · visual consistency · implementation reliability · accessibility · maintainability | Arbitrary decisions · generic AI layouts · unnecessary decoration · repetitive components · visual noise · unnecessary dependencies · inconsistent styling · fake content · unverified interactions · accepting the first pass |

## Contents
1. The decision engine
2. Composition
3. Hierarchy
4. Typography and colour
5. Component structure
6. Information density
7. Interaction
8. Differentiation check
9. Design decision record
10. Visual quality control: inspect the rendered result
11. Self-critique and refinement
12. The final decision standard

## 1. The decision engine

Before implementing any important interface element, work through six dimensions. Important elements are the ones that shape the screen: layout regions, primary actions, key data displays, navigation and recurring components. A divider isn't one.

**A. Purpose**
- What user problem does it solve, and which task does it support?
- Why does it belong on this screen?
- What happens if it's removed?
- Is it necessary, or only decorative?

**B. Hierarchy**
- What should users notice first, and what comes second?
- What is supporting content?
- Which actions deserve prominence?
- How should elements be grouped?

**C. Composition**
- What layout best serves the task, and what content width suits it?
- How should space be distributed, and where does alignment begin?
- Which elements share a container, and which stay independent?
- Would a different composition improve scanning?

**D. Visual treatment**
- Which typography treatment suits it?
- What colour communicates the intended meaning?
- Which surface treatment is necessary?
- What border, radius or elevation is justified?
- Does it match the visual identity?

**E. Behaviour**
- How does it respond to input, and what are its states?
- What feedback does it give?
- What happens when data is missing, or when an action fails?
- Can the interaction be simpler?

**F. Implementation**
- Should it be a reusable component?
- Can existing project components be reused?
- Is a library necessary?
- Is it accessible?
- Will it work with real data, and stay responsive?

Keep the deliberation to yourself. When you review or present work, record only the concise decisions and their practical rationale (§9).

## 2. Composition

Never default to a familiar layout. Choose the composition from the content, the user's task, the hierarchy and the product context.

**The vocabulary to work with:** Swiss grid systems · editorial layouts · asymmetric compositions · modular grids · split layouts · dense data layouts · layered information architecture · spatial grouping · vertical and horizontal rhythm · controlled whitespace · progressive disclosure · responsive composition. More strategies are in `06-visual-direction.md` §6.6.

**Composition rules**
1. Establish the content hierarchy before choosing the layout.
2. Define the main content region and the supporting regions.
3. Determine how the elements relate to each other.
4. Use spacing to communicate grouping and separation.
5. Align related content intentionally.
6. Avoid unnecessary nested containers.
7. Don't make every section a card.
8. Avoid whitespace so generous that it reduces useful density.
9. Avoid density so high that it reduces readability.
10. Use asymmetry only when it improves the composition.
11. Give every layout a clear visual starting point.
12. Keep screens consistent without forcing them all into one structure.

**Layout patterns.** Choose the one that best supports the actual task. These are structural options, not templates.

| Pattern | Suits |
|---|---|
| Sidebar + workspace | Products with several areas people move between all day |
| Full-width data workspace | Large tables and grids, where width carries information |
| Split pane | Comparing, or editing one thing while seeing another |
| Contextual detail panel | Inspecting an item without losing your place in a list |
| Master–detail | Working through a list one item at a time, such as a queue or an inbox |
| Editorial content layout | Long-form reading and explanation |
| Dashboard with prioritised regions | Monitoring several measures when one or two matter most |
| Timeline-based interface | Events, history and schedules, where order in time is the point |
| Multi-step workflow | Long or high-stakes input that benefits from being broken up |
| Full-screen focused task | One demanding task that needs no distractions, such as writing, checkout or review |
| Command-centre interface | Expert operators watching and acting on many live signals |

## 3. Hierarchy

Use visual hierarchy to control attention, in this order:
1. The primary task, or the screen's objective
2. The most important information
3. The primary action
4. Supporting information
5. Secondary actions
6. Metadata and utility information

Establish it with typography, position, spacing, contrast, scale, grouping and visual weight, not with font size alone. A smaller element can still take priority through its placement, contrast, colour or grouping. The order comes from the content ranking in Phase 04.

**Check:**
- Is the primary objective understandable at once?
- Can users tell important content from secondary content?
- Is the action hierarchy clear?
- Is supporting content competing for attention?
- Is anything emphasised that doesn't need to be?
- Does the page have a coherent visual rhythm?

## 4. Typography and colour

The type and colour systems are set in Phase 06 (`06-visual-direction.md` §6.4–6.5). When you design or change a screen, apply them with these checks.

**Typography is structural.** Check:
- typeface personality and how the families pair;
- weight, scale, line height and letter spacing;
- text width and paragraph density;
- how readable the numbers and labels are;
- responsive behaviour.

Don't add a font family without a clear reason.

Avoid:
- arbitrary font sizes;
- too much bold;
- oversized headings;
- very light text for important information;
- poorly aligned numbers;
- inconsistent line heights.

In data-heavy interfaces, optimise for scanning numbers: use tabular numerals and right-align amounts.

**Colour needs a defined purpose.** Keep the roles distinct: brand, action, surface, text, border, semantic and data-visualisation colours.
- Build the structure with neutrals, and use accent colour selectively.
- Don't add gradients, tinted surfaces or coloured containers just for visual interest.
- Verify contrast against WCAG with `scripts/contrast_check.py`.
- Never communicate important information through colour alone.

## 5. Component structure

Design each component for its role in the experience. Don't wrap everything in cards: choose the structure the role calls for.

| Structure | Use it for |
|---|---|
| Flat content region | Content that belongs to the page itself |
| Divided sections | Related groups in one flow, separated by space or a rule |
| Outlined container | A boundary that matters, such as a form group or a selectable option |
| Filled surface | A distinct object, or something that sits apart from the page |
| Floating panel | Transient UI above the page: menus, popovers, dialogs |
| Inline element | Status, metadata or small actions that belong to a line of content |
| Contextual control | Actions that appear where and when they apply |
| Expandable region | Secondary detail, on demand |

For every component, consider its purpose · content · hierarchy · dimensions · spacing · states · accessibility · interaction · responsive behaviour · reusability.

Don't accept a library's default appearance without checking it against the design system. A reusable component must be consistent in behaviour and appearance, but it shouldn't dictate the screen's layout.

## 6. Information density

Match density to how the product is actually used.
- **Consumer products** often benefit from progressive disclosure and focused interactions.
- **Enterprise products** often need more visible information, compact controls, dense tables and advanced filtering.

Don't apply consumer-app minimalism to enterprise workflows by default (see `07-ui-craft.md` §7.8).

Weigh these factors:
- the number of visible information units;
- scanning speed;
- task frequency;
- screen size;
- user expertise;
- data complexity;
- what decisions people have to make.

Aim for clarity without removing useful information.

## 7. Interaction

Design the complete interaction, not just its appearance. For every significant action, define:
1. trigger
2. initial state
3. user action
4. system response
5. visual feedback
6. resulting state
7. failure behaviour
8. recovery path

These are the columns of the spec table in `07-ui-craft.md` §7.6.

Apply where they serve the task: immediate feedback · predictable behaviour · error prevention · undo where appropriate · progressive disclosure · smart defaults · contextual actions · keyboard accessibility.

No decorative animation. Motion must support feedback, continuity, spatial understanding or completing the task.

## 8. Differentiation check

Before finalising a screen, check whether it's unnecessarily generic:
- Does it resemble a default AI dashboard?
- Is the composition predictable?
- Are components repeated without purpose?
- Is the visual identity distinctive?
- Does the screen reflect this product's specific requirements?
- Would a different information structure improve the experience?

When the first approach is conventional or weak, explore alternatives. Don't chase novelty for its own sake: distinctiveness must serve usability and the product's identity. The swap test in `08-anti-ai-design.md` is a quick way in.

## 9. Design decision record

For major design decisions, keep a concise record in the decision log (`decision-log.md` in a code project). It carries into the handoff, which adds who approved each decision and when (`10-handoff.md`).

| Decision | Selected approach | Reason | Traces to | Alternative rejected |
|---|---|---|---|---|
| Layout of the approvals queue | Master–detail with a contextual detail panel | Approvers work through claims one by one and need the list in view | Phase 04 key task; research finding R3 | Separate detail page (loses the place in the queue) |

Worth recording: why a split-pane layout was chosen, why a typeface, why the primary action sits where it does, why a table is compact, why a component uses a border instead of a card surface.

Skip trivial decisions. Every recorded decision should trace to research, an approved requirement, a usability principle or an implementation constraint.

## 10. Visual quality control: inspect the rendered result

Never evaluate a screen from its source code alone: the rendered interface is the source of truth for visual quality. Render it with the tools you have, at its target viewport and the other widths that matter, and in its key states. The step-by-step loop (render, analyse, list the defects, fix, re-render, complete) is in `implementation-workflow.md`. This is what to look at:

| Area | Check |
|---|---|
| Structure | Overall composition · content width · section proportions · grid alignment · content positioning · how sections relate · responsive composition |
| Visual quality | Typography · spacing · colour balance and relationships · contrast · whitespace · visual balance · component consistency |
| Content | Realistic text and data · visual hierarchy · appropriate density · overflow and truncation with long content |
| Interaction | Hover · focus · selected · disabled · loading · empty · error · success |
| Technical quality | Runtime errors (read the console) · broken interactions (click through them) · responsiveness · accessibility (a keyboard pass and an automated scan) · performance |

Never claim something works because the code was generated, and never claim an inspection happened when it didn't. If you can't render in this environment, say so, review the code carefully, and report what couldn't be validated (`implementation-workflow.md` step 9).

## 11. Self-critique and refinement

Act as an independent design director reviewing work submitted by another designer. Don't defend the first implementation.

1. **Identify the three most significant weaknesses** in the current design. Record only real ones: if fewer than three remain, say so. Never invent issues to justify another round.
2. **Prioritise them** by user impact, visual impact, severity, frequency and implementation cost. They go at the top of the defect list (`implementation-workflow.md` step 6).
3. **Fix the high-impact problems first.**
4. **Re-render and inspect again** (§10), and repeat until the major issues are resolved.

Don't keep redesigning sections that already work just to show activity. Preserve approved decisions unless new evidence justifies changing them. If it does, raise the change with the user rather than making it silently.

## 12. The final decision standard

A design decision is acceptable when:
- it supports the user task;
- it's consistent with the product strategy;
- it improves or preserves usability;
- it establishes clear hierarchy;
- it matches the approved visual direction;
- it can be implemented reliably;
- it handles the relevant interaction states;
- it adds no unnecessary complexity.

A screen isn't complete just because it renders without errors. It must also show visual quality, functional clarity, consistency and the right interaction behaviour, and meet the completion criteria in `implementation-workflow.md` step 9.

**Core principle: don't generate interfaces by assembling attractive components. Design them by making deliberate, connected and defensible decisions.**
