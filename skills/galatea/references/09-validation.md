# Phase 09 — Usability, accessibility & design validation

**Goal:** evaluate the complete experience honestly. A visually complete interface is not automatically a usable one.
**Output:** a validation report with a prioritised issue log, and fixes applied within the approved scope.

## 1. UX validation

**Nielsen's 10 usability heuristics** — evaluate each key screen and flow against:
1. Visibility of system status
2. Match between the system and the real world
3. User control and freedom
4. Consistency and standards
5. Error prevention
6. Recognition rather than recall
7. Flexibility and efficiency of use
8. Aesthetic and minimalist design
9. Help users recognise, diagnose and recover from errors
10. Help and documentation

**Cognitive walkthrough** — for each step of each key task, ask:
1. Will the user try to achieve the right result?
2. Will they notice that the correct action is available?
3. Will they connect that action with the result they want?
4. After acting, will they see that they're making progress?

**Task-based evaluation** — for each key task, count the steps and decisions, note where users could go wrong and any time-critical moments, and compare against the success criteria from Phase 04.

Also check the information hierarchy (does the most important thing win?), navigation (can users tell where they are and where they can go?), error prevention, consistency and standards, recognition rather than recall, and feedback and system visibility. Can someone understand what to do without extra explanation? Check cognitive load with the list in `design-decisions.md` §6.

**Stress lenses.** Walk each key task as two or three of these people. Use the project's real personas from Phase 03 first; these archetypes only add stress. Label their findings as heuristic evaluation, not research.

| Lens | Who | What breaks for them |
|---|---|---|
| Alex | An impatient expert | No keyboard path, no bulk actions, too many clicks, forced tours, slow motion on frequent actions |
| Jordan | A confused first-timer | Jargon, icon-only controls, hidden navigation, no clear next step, errors that blame |
| Sam | Someone using assistive technology | Missing names and focus, keyboard traps, colour-only meaning, motion without a reduced path, 200% zoom |
| Riley | A stress tester | Long names, empty data, double submits, errors mid-flow, the back button, slow networks |
| Casey | A distracted phone user | One-handed reach, interruptions and lost state, small targets, poor connection |

| Interface | Lenses to start with |
|---|---|
| Marketing or landing page | Jordan, Riley, Casey |
| Dashboard, admin, data-heavy tool | Alex, Sam |
| Checkout or e-commerce | Casey, Riley, Jordan |
| Onboarding | Jordan, Casey |
| Forms and wizards | Jordan, Sam, Casey |

## 2. Accessibility (WCAG 2.2 AA baseline)

Confirm the applicable WCAG version and any legal requirement first (see Phase 06). Then check at least:

| Area | WCAG 2.2 success criteria | How to check |
|---|---|---|
| Text contrast | 1.4.3 — 4.5:1, large text 3:1 | `scripts/contrast_check.py` on every pair, in every theme |
| Non-text contrast | 1.4.11 — 3:1 for control boundaries, focus indicators, icons, chart marks | contrast script |
| Colour independence | 1.4.1 | Status and meaning also shown with text, icon, pattern or position |
| Keyboard | 2.1.1, 2.1.2, 2.4.3 | Tab through everything; logical order; no keyboard traps; Esc closes overlays |
| Visible focus | 2.4.7, 2.4.11 | Focus visible on every control and not hidden by sticky headers or footers; indicator ≥ 3:1 (1.4.11) |
| Labels and names | 1.3.1, 2.4.6, 3.3.2, 4.1.2 | Every control has a visible label and an accessible name; icon-only buttons have names |
| Semantic structure | 1.3.1, 2.4.2, 3.1.1 | Headings in order, landmarks, real lists and tables with headers, page title, `lang` |
| Errors | 3.3.1, 3.3.3, 3.3.4 | Errors described in text and tied to their fields, with suggestions; confirmation or undo for important actions |
| Status messages | 4.1.3 | Loading, success and error messages announced (live regions) without moving focus |
| Target size | 2.5.8 — 24 × 24 CSS px minimum, with spacing exceptions | Measure small controls; aim for about 44 × 44 on touch |
| Dragging | 2.5.7 | Every drag action has a single-pointer alternative |
| Reflow and zoom | 1.4.10 (320 CSS px wide), 1.4.4 (200%), 1.4.12 (text spacing) | Resize and zoom; no horizontal scrolling for text content; nothing clipped |
| Hover and focus content | 1.4.13 | Tooltips and popovers are dismissible, hoverable and persistent |
| Motion | 2.2.2; 2.3.3 (AAA, but honour `prefers-reduced-motion`) | Moving content can be paused; reduced motion respected |
| Consistent help, redundant entry | 3.2.6, 3.3.7 | Help in a consistent place; never ask for the same information twice |
| Authentication | 3.3.8 | No cognitive tests (like transcribing codes) without an alternative; allow paste and password managers |

**Screen readers:** use semantic HTML first and ARIA only where needed, following the WAI-ARIA Authoring Practices Guide. If you can run automated checks (axe-core via Playwright, Lighthouse, Pa11y), do — but they catch only a subset of issues, so do the manual checks above as well. If you couldn't test with a real screen reader, say so.

## 3. Interaction validation

- Do buttons behave as expected — and look like buttons?
- Are actions clearly communicated? Do labels describe outcomes?
- Are loading states meaningful — what is loading, and roughly how long will it take?
- Are errors understandable and recoverable, with the user's input preserved?
- Are form validations helpful in timing, message and placement?
- Are empty states informative — why it's empty, and what to do next?
- Are success messages appropriate, without over-celebrating routine work?
- Can users recover from mistakes (undo, confirmation for destructive actions)?
- Is the navigation predictable?

## 4. Responsive validation

Test the device classes the users actually use: mobile (about 360–430 px wide), tablet (about 768–1024 px), laptop (about 1280–1440 px), desktop (about 1440–1920 px) and large displays (2560 px and up). If you can, render and screenshot each one (e.g., with Playwright) and look at the results.

Don't simply shrink the desktop interface. Adapt:
- **Information hierarchy** — what comes first on a small screen?
- **Navigation** — bottom bar, menu, or contextual?
- **Interaction patterns** — touch targets, no hover-only actions, the right input types and keyboards.
- **Layout** — what collapses, what scrolls, what moves behind disclosure.

On large displays, cap line lengths and use the extra space for content that benefits from it (like side-by-side detail), not stretched forms.

## 5. Design quality review and issue log

Identify UX problems, visual inconsistencies, unnecessary components, accessibility problems, interaction issues, missing states and performance concerns (heavy images and fonts, large libraries, layout shift, expensive effects such as blur).

Prioritise by impact using Nielsen's severity scale: 0 = not a problem · 1 = cosmetic · 2 = minor · 3 = major · 4 = usability catastrophe.

| ID | Issue | Where | Evidence (heuristic, WCAG SC or test) | Severity | Fix | Status |
|---|---|---|---|---|---|---|

Fix what you can within the approved scope; list the rest with recommendations.

At Full and Focused depth, run this review with fresh eyes as well: the council's usability and access lens and design director (`design-council.md` §5) see what the builder can't. Without subagents, run them in-thread and mark the report as degraded.

## 6. Be honest about what was tested

Don't claim a design is user-tested unless actual users took part. Name what you did: heuristic evaluation, cognitive walkthrough, automated and manual accessibility checks. Recommend the next validation step — for example, a moderated usability test with around five participants per key user segment on the key tasks, with success criteria — and say what it would reveal that this review can't.

Also list what you couldn't inspect or test in this environment, such as rendering in a real browser, a screen reader or a real device. Use the "Not validated" format in `implementation-workflow.md` step 9.
