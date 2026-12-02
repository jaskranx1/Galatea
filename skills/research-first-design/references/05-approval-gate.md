# Phase 05 — User review & approval gate (Gate 1)

**Stop here.** Before starting visual design, present the complete research and experience plan to the user and get explicit approval.

Why: this is the cheapest moment to change direction. Once visuals exist, people react to colours and layout instead of the problem and the flow, and every structural change becomes more expensive.

## What to present

Lead with a summary the user can read in a minute, then the detail. If the documents are long, link or attach them rather than pasting everything into the chat.

```markdown
# [Project] — research and experience plan for your review

## In one minute
- The problem: …
- For whom: …
- What I recommend: …
- What I need from you: decisions 1–N below

## 1. Problem understanding
## 2. Research findings — the top findings, each with its evidence and why it matters
## 3. Competitor benchmarking and real product flows — benchmark table, the flows compared, and what we adopt, adapt and avoid
## 4. Behavioural insights — framework → insight → design implication
## 5. Recommended UX approach — and the alternatives considered, and why not
## 6. Proposed user flow — diagram
## 7. Screen structure — inventory and outline of the key screens
## 8. Interaction specifications — key interactions and states
## 9. Important assumptions (labelled) and open questions
## 10. Potential trade-offs and risks

## Decisions I need from you
1. [Decision] — options A / B. I recommend A because …
2. …

## After you approve
I'll explore three visual directions — each shown as a real sample of a key screen — for you to choose from (Gate 2). Then I'll build the most important screen first for your review (Gate 3) before designing the rest.
```

Ask the user to review the findings and approve the proposed direction. They may approve it, request changes, reject some recommendations, add information, or suggest another direction.

## Handling the response

- **Approved:** record it in the decision log (what was approved, when) and move to Phase 06.
- **Approved with changes:** apply the changes and note what changed. Re-present only the parts that changed significantly.
- **Changes requested or a recommendation rejected:** understand why, revise, and re-present the affected parts. Record rejected recommendations and the reason, so you don't argue them again later.
- **New information:** update the relevant phase. It may change the problem definition — that's fine.
- **Another direction:** explore it honestly, including its trade-offs.
- **No clear answer:** don't treat it as approval. Ask directly.

Research and analysis are authorised activities. Creating or modifying the actual design, applying recommendations, or moving into the next major stage requires the user's approval. Never make decisions on the user's behalf when meaningful uncertainty remains.

## Gates 2 and 3

Same pattern, shorter.

- **Gate 2 — visual direction (end of Phase 06).** Present the visual design audit and references, the three art directions with their real sample screens, the colour architecture, typography, layout and component styling, the creative opportunities (at least three, with their costs), the proposed tokens, any conflict between the user's requested style and the research-supported alternative, and your recommendation (see `06-visual-direction.md` §6.8). The user chooses, changes or combines. Wait for approval before producing the screens.
- **Gate 3 — benchmark screen (Phase 07).** Show the first fully crafted screen and the decisions it sets, and get the go-ahead before extending the design to the rest (see `07-ui-craft.md` §7.2).

List the decisions, give your recommendation for each, and handle the response as above.
