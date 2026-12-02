# Phase 04 — User flow & information architecture

**Goal:** design the experience before any screen exists.
**Output:** an experience blueprint — user flows, information architecture, navigation hierarchy, screen inventory, screen-by-screen structure, interaction and state specifications, and edge-case requirements.

## 1. User journeys and flows

For each key task, map:
- **Entry points** — where users come from (notification, search, link, another screen, first launch)
- **Decisions** users make, **actions** they take, and **system responses**
- **Navigation transitions**
- **Success conditions** — what "done" means from the user's point of view
- **Error conditions** and how users recover
- **Alternative paths, edge cases and failure scenarios** — no data, partial data, permissions, connectivity, timeouts, conflicting edits, very large or very small amounts of content
- **Exit points** — intended and unintended

Base the flows on how people actually behave (from research), not on an idealised path. Cover the happy path, the common alternatives and the failure paths.

Start from the flow research (`02-product-flow-research.md`): keep the conventions users will expect, and where our flow deliberately departs from them, note why. If a flow needs a task the research didn't cover, research it before designing the flow.

Use Mermaid, which renders in GitHub, most docs tools and many editors:

```mermaid
flowchart TD
    A([Entry: weekly reminder email]) --> B[Progress summary]
    B --> C{Anything off track?}
    C -- No --> D([Exit: done in under a minute])
    C -- Yes --> E[Open the off-track item]
    E --> F[See the cause and a suggested next step]
    F --> G{Act now?}
    G -- Yes --> H[Take action] --> I{Succeeded?}
    I -- Yes --> J[Confirmation, back to summary]
    I -- No --> K[Error with reason and retry] --> H
    G -- Later --> L[Set a reminder] --> D
```

## 2. Information architecture

- **Content inventory** — what information and actions exist.
- **Grouping** — by user task and mental model (from research), not by internal org chart or database tables.
- **Labels** — the users' own vocabulary; specific rather than clever (information scent).
- **Navigation hierarchy** — primary, secondary, utility and contextual navigation, shown as a nested list or a Mermaid diagram.
- Note where card sorting or tree testing would be worth doing if the grouping is uncertain.

## 3. Screen inventory

| Screen | Purpose | Important information | Main action | Secondary actions |
|---|---|---|---|---|

Don't create unnecessary screens. Before adding one, ask whether the task could happen inline, inside an existing screen, or not at all. If multiple tasks can be completed naturally on one screen, explore that before adding steps — unless splitting genuinely reduces cognitive load (for example, a long, high-stakes form).

## 4. Screen-by-screen structure

For every screen, define:
- **Primary objective** — one sentence
- **Content hierarchy** — rank what the user must see first, second, third
- **Important information and data requirements** — source, freshness, volume, worst-case lengths and values
- **Primary and secondary actions**
- **Navigation** — how users arrive and how they leave
- **Interaction behaviour**
- **Responsive behaviour** — what changes on small screens: priority, layout, navigation, input method. "Stack the columns" is not a responsive strategy.
- **Relevant system states** (section 5)

Low-fidelity structure — boxes and labels, ASCII sketches or plain grey wireframes — is fine here to show layout and priority. Colour, typography and styling wait until Gate 1 is approved.

## 5. Interactions and states

A screen is not complete just because its default state looks good. For each important component or screen, define what the user sees and what happens when they interact:

| Element | Default | Hover | Focus | Active | Selected | Disabled | Loading | Empty | Error | Success | Warning | Permission denied | Offline |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

Write "n/a" for states that don't apply instead of leaving them blank. Use the states the flow research observed in real products as a checklist of what can happen, and note the ones no product handled well. Guidance:
- **Empty:** explain why it's empty and what to do next. Distinguish "nothing here yet", "no results for this filter" and "all done".
- **Loading:** skeletons for known layouts, progress for long tasks, and what happens if it takes too long.
- **Error:** what happened, why (if known) and how to recover. Keep the user's input.
- **Disabled:** explain why when it isn't obvious — or replace the control with guidance.
- **Permission denied and offline:** what still works, and how to get access or retry.

For anything non-trivial, write an interaction spec: **Trigger → Initial state → User action → System response → Visual feedback and timing → Resulting state → Failure behaviour → Recovery path**, plus edge cases.

## 6. Output: experience blueprint

```markdown
# Experience blueprint — [project]
## Key tasks and success criteria
## User flows (Mermaid) — happy, alternative and failure paths
## Information architecture and navigation hierarchy
## Screen inventory
## Screen-by-screen structure
## Interaction specifications
## States matrix
## Edge cases and requirements
## Open questions and assumptions
```
