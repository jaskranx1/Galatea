# Phase 10 — Final design handoff

**Goal:** make the design understandable and buildable — not only for designers, but for developers, product managers, business stakeholders and future team members. Every major design decision should be explainable.
**Output:** a handoff document, with tokens, component specs and a decision log, and a final DESIGN.md.

## Handoff document template

```markdown
# [Project] — design handoff
Version · Date · Status (approved by whom, when)

## Summary for stakeholders (half a page)
The problem, the users, what we designed, why, and what's next.

## 1. Final approved problem statement
## 2. Research summary — key findings with sources; link the full report
## 3. Competitive analysis — benchmark table and takeaways; the real product flows studied and what we adopted, adapted and avoided
## 4. User flows (Mermaid)
## 5. Information architecture
## 6. Screen inventory
## 7. Visual direction — the chosen direction and why; the alternatives explored (link to the Gate 2 samples)
## 8. Final UI screens — paths or links, each with its purpose and states
## 9. Design system — tokens for colour roles, spacing, type scale, radii, borders, elevation, motion, breakpoints; components and variants; link to DESIGN.md
## 10. Colour and typography specifications — values, usage rules, measured contrast
## 11. Component library and sources — each library with version, licence (link) and why it was chosen; the creative techniques used, with their fallbacks
## 12. Interaction specifications — trigger → initial state → user action → system response → visual feedback and timing → resulting state → failure behaviour → recovery path
## 13. Responsive behaviour — per breakpoint: layout, navigation, priority changes
## 14. Accessibility considerations — per component: role, name, keyboard behaviour, focus order, announcements; plus test results
## 15. Empty, loading, error and success states — per screen
## 16. Known limitations, what couldn't be validated, outstanding assumptions, open questions and technical dependencies
## Decision log
```

## Decision log

| Decision | Selected approach | Reason | Traces to (research, requirement, principle or constraint) | Alternatives rejected | Approved by / date |
|---|---|---|---|---|---|

Include rejected recommendations and the reasons. It saves the next person from proposing them again.

## DESIGN.md

Finalise the project-root `DESIGN.md` started in Phase 06 (§6.7). Its tokens must match the shipped code. Its Do's and Don'ts carry:
- the rules learned from the user's corrections (`design-decisions.md` §9), each with its reason, or marked *inferred*;
- house styles: any Reflex rule waived three or more times (`08-anti-ai-design.md`);
- what the brand must never do.

Write it for an agent that wasn't in this conversation: exact values, one statement per rule.

## Component spec format

For each component: purpose · anatomy (its parts) · variants · states (with visuals) · behaviour · content rules (lengths, truncation, wrapping) · accessibility (role, name, keyboard, focus, announcements) · tokens used · do and don't.

## Writing for mixed audiences

- **Stakeholders:** the summary and the decision log.
- **Product managers:** problem, research, flows, trade-offs and open questions.
- **Developers:** tokens, component specs, interaction specs, states, responsive rules, accessibility notes, and libraries with versions and licences.

Use plain language throughout, and put the "why" (one or two sentences) next to each major decision.
