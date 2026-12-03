# Visual implementation & refinement workflow

**Use it whenever you build or change an interface:** the Phase 06 exploration samples, every Phase 07 screen, Quick-depth changes, and fixes after Phase 09 validation.

Don't treat successful code generation as successful design execution. **The final rendered interface is the source of truth for visual quality.** `design-decisions.md` covers what to decide and what to look for. This file is the order of work for building a screen and checking that it's right.

## Contents
- Scale it to the work
- Step 1 — Pre-implementation analysis
- Step 2 — Establish the implementation foundations
- Step 3 — Implement the screen
- Step 4 — Render and inspect
- Step 5 — Compare with a reference
- Step 6 — The defect list
- Step 7 — Corrections
- Step 8 — Re-render
- Step 9 — Completion criteria and reporting

## Scale it to the work

| Work | Steps |
|---|---|
| A Phase 07 screen | All nine, benchmark screen first (`07-ui-craft.md` §7.2), with at least two comparison rounds on it (step 5) |
| A Phase 06 exploration sample | Steps 1 and 3–9, at exploration quality: the target viewport plus one other width, with hover and focus states visible, and at least two comparison rounds. Step 2 covers only the existing brand and design assets, because samples are standalone files |
| A Quick-depth change | All nine, at the scale of the change: step 1 in a line, step 2 for the code around the change, and steps 4–8 for the changed area and what surrounds it |
| Fixes after Phase 09 | Steps 7–9 for each fix, with the Phase 09 issue log as the defect list |

## Step 1 — Pre-implementation analysis

Before coding, identify:
- **Target viewport:** the screen size most users will see this on, from the research. For example, 1440 × 900 for a desk-based tool or 390 × 844 for a phone-first app. Also list the other widths to check (`09-validation.md` §4).
- **Main content area:** the region that carries the screen's objective, and its width.
- **Navigation dimensions:** sidebar width, header height, any bottom bar, and how much space they leave for content.
- **Grid structure:** columns, gutters, margins and the maximum content width.
- **Content hierarchy:** from the Phase 04 content ranking.
- **Primary action:** one per view.
- **Component requirements:** the components, variants and states the screen needs, and which of them already exist.
- **Information density:** set by the users' tasks (`design-decisions.md` §6).
- **Responsive constraints:** what must stay visible on small screens, what moves behind disclosure, and how input changes on touch.

In Phase 07 these go into the screen brief (`07-ui-craft.md` §7.1).

## Step 2 — Establish the implementation foundations

Inspect the existing project before making changes. Identify:
- the framework and its version, and the build setup;
- existing dependencies, and any library whose default look is shipping (`07-resource-discovery.md` §7);
- the current design system, its colour tokens and its typography;
- existing components you can reuse or extend;
- layout conventions: grid, spacing, breakpoints and container patterns;
- the routing and interaction structure: how screens connect, how state and data are handled, and how loading and errors work today.

Preserve the working project architecture. Build in its stack and conventions, reuse what exists, and avoid unnecessary rewrites and dependencies. If the architecture gets in the way of the approved design, explain the conflict and the options instead of rewriting around it.

With no project, build a standalone HTML/CSS/JS prototype (`07-ui-craft.md`, "Output by environment").

## Step 3 — Implement the screen

Build the actual interface from the approved design decisions: the visual direction, the tokens, the decision record and the screen brief.
- **Content:** use realistic content, including worst cases, and label illustrative data (`07-ui-craft.md` §7.3).
- **States:** build the meaningful component and screen states, not just the default (`07-ui-craft.md` §7.7). Make them reachable so they can be inspected, through real conditions, simulated data or a state switcher.
- **No placeholder-only compositions:** a layout that only works with lorem ipsum and grey boxes hasn't been designed yet.

## Step 4 — Render and inspect

Use whatever rendering capability you have: a browser tool or browser automation such as Playwright that can take screenshots; computer use, in a real browser; the canvas or artifact preview in claude.ai and Claude Design; screenshots of Figma frames.

Inspect the rendered interface at its target viewport first, then at the other widths from step 1. Look at the key states and interactions too: hover and focus, loading, empty and error. Read the console for runtime errors.

Don't rely on the source code alone: what the code says and what the browser shows often differ. Fonts fail to load, content overflows, layers stack in the wrong order, and a sticky header covers the focus outline.

If you can't render in this environment, say so now. Review the code as carefully as you can, and carry the gap into the report in step 9.

## Step 5 — Compare with a reference

Check the render against reference quality, not only against rules:
1. **Pick the reference:** a sample's structure reference (`reference-taste.md` §6), the approved sample for a Phase 07 screen, or the closest benchmark product (`current-craft.md` §2).
2. **Place them side by side.** Screenshot the render at the reference's width and view both images together.
3. **List the 5 biggest craft differences,** most important first: spacing, type, contrast, alignment, detail, states. Name each with values: "their rows are 36 px with 13 px text; ours are 52 px with 16 px", not "theirs feels tighter".
4. **Fix them and re-render** (steps 6–8), then compare again. Run at least two rounds for each sample and for the benchmark screen.
5. **Record each round** in the design review notes: the reference, the differences and the fixes.

Then, not instead: walk the checklist in `design-decisions.md` §10, run `scripts/design_lint.py` and `scripts/contrast_check.py`, and run the visual QA lenses in `visual-design-intelligence.md` §12. Look the way the design director in `design-decisions.md` §11 would: assume there are problems, and look hard for them.

## Step 6 — The defect list

Record what you found:

| Issue | Where | Severity | Expected correction | Status |
|---|---|---|---|---|
| Weak content hierarchy | Page header | High | Rebalance typography and visual emphasis | |
| Excessive card containers | Detail panel | Medium | Use flatter content grouping | |
| Inconsistent radii | Buttons and inputs | Medium | Apply the radius tokens | |

| Severity | Meaning |
|---|---|
| Blocking | Breaks the Floor (SKILL.md F1–F10) or stops the task |
| High | Hurts the task or the hierarchy, breaks an interaction, fails accessibility, or is obvious at first glance |
| Medium | A noticeable inconsistency or friction that doesn't block the task |
| Low | Polish |

The design council uses the same scale (`design-council.md`). Phase 09's heuristic evaluation uses Nielsen's 0–4 scale: 4 maps to Blocking, 3 to High, 2 to Medium and 1 to Low.

The three most significant weaknesses (`design-decisions.md` §11) go at the top.

Record only real problems. **Don't create artificial issues to justify another iteration.** If the screen has fewer real defects than you expected, say so.

In a code project, keep each round's comparison and list in `design/07-design-review.md`.

## Step 7 — Corrections

Fix the defects directly in the project (or the canvas or artifact), highest severity first.
- **Preserve approved functionality and design decisions.** If a defect can only be fixed by changing an approved decision, raise it with the user rather than changing it silently.
- **Don't make unrelated changes.** If you notice something outside the screen or the defect list, note it and offer it, rather than fixing it on the way.

## Step 8 — Re-render

Inspect the updated interface the same way as in step 4, and confirm:
- the intended improvement is visible;
- no layout regressions occurred: check the other widths and states, not only the one you fixed;
- existing interactions still work: click through them again;
- responsive behaviour is still correct.

Update the status column of the defect list, and add any regression to it. Repeat steps 5–8 until the completion criteria are met.

Then stop. List the remaining low-severity items rather than chasing them, and don't keep reworking sections that already work (`design-decisions.md` §11).

## Step 9 — Completion criteria and reporting

A screen is complete only when the Floor holds (SKILL.md F1–F10), no Blocking or High defect is open, the comparison rounds are done (step 5), the content is realistic, the interactions behave correctly, the responsive layouts have been checked, accessibility issues are addressed or documented, and it meets the final decision standard (`design-decisions.md` §12). The complete design then goes through the final quality gate (`07-ui-craft.md` §7.11), the Phase 08 check and Phase 09 validation.

When you present the screen, say what was checked and what wasn't:

```markdown
## Checked
- Rendered at: [target viewport] and [other widths], with [tool]
- States inspected: …
- Interactions clicked through: …
- Console: no errors / [errors found, and how they were fixed]
- Accessibility: [keyboard pass; automated scan with which tool] — [result]
- Compared with: [reference] — [rounds; the differences fixed]
- Lenses run: [VDI §12 lenses] — [failures and fixes]
- Independent review: [design council roles, via subagents / in-thread (degraded) / not run, and why]

## Not validated
- [What] — [why: no browser in this environment / no screen reader / no real device / no users] — [how the user can check it]
```

If browser inspection or actual user testing is unavailable, say explicitly what couldn't be validated. **Never claim an inspection or test happened when it didn't.**
