# Phase 03 — Research synthesis & problem definition

**Goal:** turn research into a product strategy — not a pile of links, but a small number of well-supported insights, a sharp problem definition and prioritised opportunities.
**Output:** a research report, a problem statement, How Might We questions and a prioritised list of opportunities.

## 1. From evidence to insight

Cluster your notes (affinity mapping): group related observations, name each cluster with a statement rather than a topic word ("Reps only discover they're behind in the last week of the month", not "Visibility"), and look for tensions and surprises.

For each important finding, keep the whole chain visible:

| Finding | Evidence (source, date) | Interpretation | Why it matters | Design implication | Confidence |
|---|---|---|---|---|---|
| … | what the source actually shows | what you conclude from it | effect on users or the business | what we'll do differently | High / Medium / Low, and why |

- **Evidence** is what the source shows. **Interpretation** is what you conclude. Keep them in separate columns.
- **Confidence** reflects source quality and agreement: one blog post is low; consistent findings across studies, products and user reviews are high.
- A finding with no evidence is an assumption or a hypothesis — move it to that list.
- Don't invent research, statistics, company practices or usability findings to fill a gap. An honest gap is more useful.

## 2. Research report structure

Lead with a 5–10 line summary — most readers stop there. Then:

1. Project understanding
2. Problem definition
3. Target audience and user segments
4. User goals and expectations
5. User frustrations and pain points
6. Industry and market findings
7. Competitive analysis (benchmark table and takeaways)
8. Existing UX patterns — conventions to keep, patterns to adapt, patterns to avoid (from the flow research's comparison and fit decisions, `02-product-flow-research.md` §7–9)
9. Behavioural and psychological insights
10. Opportunities for improvement
11. Relevant UX frameworks — which, why, and what they change
12. Research-backed recommendations

Appendices: sources (the research log), assumptions and hypotheses, open questions.

For every important finding, give its source and explain why it matters. Cite URLs, publication dates and relevant sections where possible.

## 3. Problem statement

- **User:** who is experiencing the problem (a specific segment in a specific context)
- **Need:** what they need to accomplish
- **Problem:** what prevents them (the root cause, with evidence)
- **Impact:** how it affects their experience or the business outcome
- **Opportunity:** what we can improve

Then condense it into one sentence: "[User] needs a way to [need] because [problem], which currently [impact]. We can [opportunity]."

A good problem statement is specific enough to rule some solutions out, and it doesn't contain a solution. "Reps need a dashboard" is a solution; "reps can't tell mid-month whether they'll hit quota, so they find out when it's too late to act" is a problem.

## 4. How Might We questions

Write 5–10 HMW questions that open up the solution space without prescribing a solution:

- Too broad: "How might we improve sales?"
- Too narrow — the solution is already inside: "How might we add a progress chart to the dashboard?"
- Useful: "How might we let reps know within seconds whether they're on track this month, without opening a report?"

## 5. Prioritise the opportunities

Weigh user impact, business impact, how often the problem occurs, how severe the friction is, implementation complexity, technical feasibility, and accessibility implications. Use one framework when it helps, show its inputs, and explain your reasoning — scores are estimates, not facts.

- **RICE** — (Reach × Impact × Confidence) ÷ Effort. Useful when you have rough numbers. Typical scales: Impact 3 = massive, 2 = high, 1 = medium, 0.5 = low, 0.25 = minimal; Confidence 100% / 80% / 50%.
- **MoSCoW** — Must have, Should have, Could have, Won't have (this time). Useful for scoping a release with stakeholders.
- **Impact vs effort** — a 2 × 2 of quick wins, big bets, fill-ins and money pits. Useful for early, qualitative prioritisation.

| Opportunity | User impact | Business impact | Frequency | Severity | Effort | Feasibility | Accessibility notes | Priority and reason |
|---|---|---|---|---|---|---|---|---|

Don't prioritise a feature because it's interesting or looks impressive. Prioritise what most reduces real friction for the people who matter most.
