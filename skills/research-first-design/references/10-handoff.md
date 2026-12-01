# Phase 10 — Final design handoff

**Goal:** make the design understandable and buildable — not only for designers, but for developers, product managers, business stakeholders and future team members. Every major design decision should be explainable.
**Output:** a handoff document, with tokens, component specs and a decision log.

## Handoff document template

```markdown
# [Project] — design handoff
Version · Date · Status (approved by whom, when)

## Summary for stakeholders (half a page)
The problem, the users, what we designed, why, and what's next.

## 1. Final approved problem statement
## 2. Research summary — key findings with sources; link the full report
## 3. Competitive analysis — benchmark table and takeaways
## 4. User flows (Mermaid)
## 5. Information architecture
## 6. Screen inventory
## 7. Final UI screens — paths or links, each with its purpose and states
## 8. Design system — tokens for colour roles, spacing, type scale, radii, borders, elevation, motion, breakpoints
## 9. Colour and typography specifications — values, usage rules, measured contrast
## 10. Component library and sources — each library with version, licence (link) and why it was chosen
## 11. Interaction specifications — trigger → behaviour → feedback → timing → edge cases
## 12. Responsive behaviour — per breakpoint: layout, navigation, priority changes
## 13. Accessibility considerations — per component: role, name, keyboard behaviour, focus order, announcements; plus test results
## 14. Empty, loading, error and success states — per screen
## 15. Outstanding assumptions, open questions and technical dependencies
## Decision log
```

## Decision log

| Decision | Rationale | Evidence | Alternatives considered | Approved by / date |
|---|---|---|---|---|

Include rejected recommendations and the reasons. It saves the next person from proposing them again.

## Component spec format

For each component: purpose · anatomy (its parts) · variants · states (with visuals) · behaviour · content rules (lengths, truncation, wrapping) · accessibility (role, name, keyboard, focus, announcements) · tokens used · do and don't.

## Writing for mixed audiences

- **Stakeholders:** the summary and the decision log.
- **Product managers:** problem, research, flows, trade-offs and open questions.
- **Developers:** tokens, component specs, interaction specs, states, responsive rules, accessibility notes, and libraries with versions and licences.

Use plain language throughout, and put the "why" (one or two sentences) next to each major decision.
