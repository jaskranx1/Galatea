# Phase 08 — Strict anti-AI-design guidelines

These patterns make an interface look generated, generic or careless. Avoid them unless the product's specific context gives a strong, defensible reason — and if you do use one, write the reason down. For every element, the question is the same: what job does it do for the user?

Reference article (supplied by the skill's author): "10 Signs of AI-Generated Design and How to Make Yours Not Look Like It", Towards AI — https://pub.towardsai.net/10-signs-of-ai-generated-design-and-how-to-make-yours-not-look-like-it-482ff7da81fc

## The anti-patterns

| # | Avoid | Why it hurts | Do instead |
|---|---|---|---|
| 1 | Default purple-to-blue gradients | The most recognisable "generated" signal; says nothing about the product | Colour derived from brand and research (Phase 06); gradients only with a reason, such as a data scale |
| 2 | Glassmorphism everywhere | Blur and translucency lower contrast, muddle hierarchy and cost rendering performance | Solid surfaces with clear elevation steps; translucency only for transient overlays where seeing the context helps |
| 3 | Generic 3D blobs, floating shapes, unrelated stock illustration | Decoration with no meaning; signals "template" | Product imagery, real content, domain-specific visuals — or nothing |
| 4 | Emoji as interface icons | Render differently across platforms, uneven size and tone, poor accessibility | One coherent, professionally designed icon family or purposeful custom SVGs, with accessible names |
| 5 | Automatic hero + three feature cards | Ignores what users need first; every generated landing page looks like this | Layout from the information architecture and the user's task — what must they see and do first? |
| 6 | Centring everything | Hard to scan; breaks the natural reading line; weakens hierarchy | Left-aligned text on a clear grid; centre only short, isolated content |
| 7 | Weak content hierarchy | Users can't tell what matters | One primary focus per view; size and position follow the Phase 04 content ranking |
| 8 | Inconsistent spacing and corner radii | Looks careless and erodes trust | Tokens: one spacing scale, two or three radii with defined uses |
| 9 | Filler microcopy ("Unlock the power of…", "Seamless", "Elevate your workflow") | Says nothing and wastes attention | Specific, useful text: what it is, what it does, what happens next |
| 10 | Fake dashboards — random numbers, charts, trends | Misleading, and hides that the real data question wasn't answered | Charts only for real questions, with real or clearly labelled illustrative data |
| 11 | Generic Claude Design / Claude UI-generation templates or default workflow as the methodology | Produces the same look as everyone else and skips the problem | This research-first process; design tools are the medium, not the method |
| 12 | Cards for every piece of content | Boxes everywhere flatten hierarchy and waste space | Group with spacing, alignment and type; cards only for distinct, actionable objects |
| 13 | Rounded corners on every surface | Soft sameness; large radii waste space in dense interfaces | Radii as tokens, matched to personality and density |
| 14 | Mixed icon styles | Visual noise; looks assembled from parts | One family, one stroke weight, consistent sizes |
| 15 | Decorative shadows | Fake depth confuses layering | Elevation only to show that something sits above something else |
| 16 | Excessive animations and transitions | Slows people down, distracts, can cause discomfort | Motion that explains change (where something came from or went); respect `prefers-reduced-motion` |
| 17 | Overly large headings | Push useful content off the screen | Heading size follows hierarchy and the screen's job |
| 18 | Every screen generated with an identical layout | Screens have different jobs | Each layout follows its screen's objective, inside one consistent system |
| 19 | Unnecessary floating buttons and floating navigation | Covers content; unclear priority | Fixed, predictable placement; floating only for one dominant, frequent action |
| 20 | Designing around placeholder content instead of user tasks | Breaks with real data (long names, empty values, many items) | Real or realistic content, including worst cases |
| 21 | Dribbble-style concepts with impractical interactions | Look good in a still, fail in use | Validate feasibility, interaction and states |
| 22 | Visual complexity that makes enterprise workflows harder | Experts pay that cost every day | Density, keyboard support, predictable layouts, bulk actions |
| 23 | Dark mode merely to look premium | Ignores context; often leads to poor contrast | Dark mode when usage or preference calls for it, designed properly |
| 24 | Trendy components that solve no user problem | Novelty over usability | Every component traces to a stated need |

Four confusions behind many of these: minimalism is not empty space · premium is not dark backgrounds and gradients · modern is not rounding everything · sophistication is not decoration.

Related tells to watch for: gradient-filled heading text, glowing borders, "New ✨" badges, pulsing dots, uppercase letter-spaced micro-labels everywhere, decorative icons in tinted circles, three pricing tiers by default, testimonial carousels with invented people.

## Self-check before presenting any screen — including the Phase 06 exploration samples

1. **Reason test** — for each prominent visual element, can you say in one sentence what job it does for the user? If not, change or remove it.
2. **Swap test** — replace the logo and the copy: could this be any other product? If yes, it's generic. Bring in the product's domain, content and principles.
3. **Squint test** — blur your eyes or view it small: is the most important thing still the most prominent?
4. **Content test** — any lorem ipsum, filler copy, invented metrics, or illustrative data that isn't labelled?
5. **Consistency test** — every spacing, radius, colour, type size and shadow comes from the tokens.
6. **States test** — loading, empty, error and focus states exist and are designed.
7. **Library test** — no default-avoided library (Lucide, Phosphor Icons, shadcn/ui, Radix UI, Base UI) without the user's approval, and one icon family.

In code, run `python3 scripts/design_lint.py <path>` and review every item it reports. It catches avoided libraries, emoji icons, purple-blue gradients, gradient text, heavy blur, value sprawl, oversized headings and filler phrases. It's a heuristic: fix the real problems and explain the ones you keep on purpose.

**Core principle: every visual and interaction decision must have a reason.**
