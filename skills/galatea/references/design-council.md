# Design council: independent review and multi-agent reasoning

**Use it at Full depth** for the Phase 06 directions, the Gate 3 benchmark, the final review and contested decisions; **at Focused depth** for the benchmark and the final review; **at any depth** to score Gate 2 samples (§4); and **whenever the user asks** for an independent review.

The thread that built a design is its weakest reviewer: it knows what it meant, so it sees the intent instead of the screen. A reviewer with fresh context sees what a user sees. Agents that reason independently and then confront each other's reasons find better solutions than one agent agreeing with itself.

## Contents
1. Roles
2. Independence rules
3. When to convene
4. The direction round
5. The review round
6. The challenge round
7. Synthesis and scoring
8. Running it: subagents or in-thread
9. Role cards

## 1. Roles

| Role | Job | Sees | Never sees |
|---|---|---|---|
| **Orchestrator** (the builder) | Prepares the packets, runs the rounds, synthesises, fixes, reports | Everything | Nothing withheld |
| **Direction generator** (2–3) | Proposes one direction from an assigned starting world | The brief packet and its starting world | The other generators' work |
| **Design director** | Judges the rendered result as a stranger would | Screenshots or the running page, the brief packet, the approved direction lines, the reference | The builder's rationale, the decision log, the defect list |
| **Gate 2 scorer** | Scores each Gate 2 sample against a pass mark | The screenshots and 2× crops; after its first impressions, the feeling lines, category clichés and reference names | The code and the builder's rationale |
| **Usability and access lens** | Walks the key tasks as specific people; checks access | Screenshots or the running page, the key tasks, the personas | The builder's rationale |
| **Evidence checker** | Runs the deterministic checks and reports facts | The code or page, the bundled scripts, a browser | Nothing withheld; it judges nothing |
| **Challenger** | Argues for the strongest alternative to one contested decision | The decision, its evidence, the alternative | Nothing withheld |

## 2. Independence rules

1. **Restricted inputs.** Reviewers get the design and the brief, never the builder's reasoning. They read the page, not the intent.
2. **Inventory first.** The director describes the design in its own words before it reads the direction lines it judges against.
3. **Generators work blind.** They don't see each other's output until synthesis.
4. **Judgement before measurement.** The evidence checker's results enter synthesis only after the director has given its verdict, so numbers don't anchor taste.
5. **Read-only.** No reviewer edits files. The orchestrator fixes.
6. **Findings are visible or measurable.** Each points at something on screen or in a measurement. "A direction I wouldn't have chosen" is not a finding.
7. **No invented weaknesses.** If the reviewer finds fewer problems than expected, it says so.

## 3. When to convene

| Depth | Direction round | Review round | Challenge round |
|---|---|---|---|
| Full | Phase 06: 2–3 generators | The Gate 3 benchmark, and the final review before Phase 08 | Whenever the director and the builder disagree on a significant point, or the user asks |
| Focused | None | The benchmark (director and evidence checker), and the final review | When needed |
| Quick | None | The evidence checker, plus one in-thread director pass for a visible change | None |
| Any, at Gate 2 | — | The Gate 2 scorer (§4, step 4), every time Gate 2 samples are shown | — |

Each subagent starts cold and costs tokens: prefer fewer, well-briefed agents. Give each a budget of one inspection, one report and no follow-up questions. If the user has said not to use subagents, run the roles in-thread (§8).

## 4. The direction round

Phase 06 §6.2 owns what a direction must contain. This round produces candidates for it.

1. **Write the brief packet** (template in §9): product, users, the approved problem, the IA and key screen, constraints, the surface mode, the concept line, the taste patterns, the category clichés, the rut and the calibration list.
2. **Assign starting worlds far apart:** the three kept from the eight sketches (`06-visual-direction.md`, "Going beyond average", step 4), each with its three references.
3. **Each generator returns** its direction lines, the one element it pushes to 100%, 2–3 token sets (VDI §13), a greyscale composition of the key screen, its riskiest assumption and, when it can write files, one sample screen built from its recommended set.
4. **The Gate 2 scorer** (card in §9) scores the samples every time Gate 2 samples are shown, at any depth, whether or not this round ran. It sees the screenshots and the 2× crops, never the code or the rationale, and scores each sample 1–5 on hierarchy, distinctiveness, craft and feeling. Any score under 4: fix, re-render and score again, for two fix rounds at most. A score still under 4 goes to Gate 2 with the reason. Never hide a score or round it up, and show the scores table at Gate 2. If the samples can't be rendered, they can't be scored: say so at Gate 2 and claim no pass (F10). Without subagents, run it in this thread, labelled single-context (§8).
5. **The orchestrator synthesises** the three Gate 2 directions. It may combine ideas only if the parts still work together, then builds the samples to the standard in Phase 06 §6.3 and has them scored (step 4).

## 5. The review round

**Design director.** Reports in the order of its role card (§9): the verdict as the first word (`ship`, `fix`, `rebuild`, or `recapture` when the build has drifted from the approved direction), an inventory, at most 8 findings with severities as in `implementation-workflow.md` step 6, strengths, and what the fixes must not dilute.

**Usability and access lens.** Walks the primary task as two or three of the stress personas in `09-validation.md` §1, checks the cognitive-load list in `design-decisions.md` §6, and checks access against `09-validation.md` §2. It reports findings in the director's format.

**Evidence checker.** Reports the commands it ran and their results: lint findings by tier, contrast failures, console errors, the widths rendered, overflow and clipping. No opinions.

## 6. The challenge round

Use it when the director and the builder disagree, when two good options exist, or when the user asks "are you sure?".

1. State the decision, the current choice and the strongest alternative.
2. One agent argues for the current choice and one for the alternative. Each cites evidence (research, the approved direction, measurements) in at most 150 words.
3. Each gives one rebuttal of at most 80 words. No further rounds.
4. The orchestrator decides in this order of authority: the user's decisions and approved gates; research evidence; accessibility and usability; the approved direction; craft. Taste breaks ties last.
5. Record the decision in the decision log, including the losing argument.

If the decision would change something the user approved, take it to the user instead.

## 7. Synthesis and scoring

- Merge duplicate findings, keeping the reviewer's wording of the problem.
- Fix Blocking findings first, then the rest by cost to the user.
- After fixing, re-render, then mark each finding **resolved**, **partial** or **unresolved**, with a reason for the last two.
- Never mark a finding resolved without re-rendering.
- Run the director again only if a Blocking or High finding existed, and only once.
- Report the council in the design review notes: the roles that ran, how (subagents or in-thread), the verdicts, the findings and their status.

## 8. Running it: subagents or in-thread

**With subagents** (such as Claude Code's Agent tool): spawn each role with its role card and only the inputs it may see. Run generators in parallel. Share the evidence checker's results only after the director has reported.

**Without subagents** (claude.ai, Claude Design, or the user declined): run the roles in sequence in this thread. Before each role, restate its card and restrict yourself to its inputs: look at the screenshot before you reread your own notes. The review report's first line is:

```
⚠️ DEGRADED: single-context (<reason, e.g. no subagent tool in this environment>)
```

A single-context review is still worth doing, but never call it independent.

## 9. Role cards

Fill the brackets and pass only what each card lists.

**Brief packet** (shared by generators and reviewers):
```
Product and users: [one paragraph from the approved problem statement]
Key tasks: [2–4, from Phase 04]
Screen: [name, purpose, primary action, the content it shows]
Surface mode: [Operate / Read / Persuade / Experience]
Constraints: [brand, existing system, platform, accessibility, stack]
Concept line: [one sentence, from the product itself]
Taste: [the Patterns and Dislikes in taste.md]
Category clichés: [the 5–8 from 06-visual-direction.md, "Going beyond average", step 2]
The rut: [the three predictable sketches that were dropped]
Calibration list: [copy from 08-anti-ai-design.md]
```

**Direction generator:**
```
You are proposing one visual direction for the product below. Other designers are proposing
directions from different starting points; you will not see theirs.
Your starting world: [assigned world]. Your references: [structure, voice, material].
Read the brief packet. Avoid the rut; use one category cliché at most and land on the calibration
list only on purpose, and say so.
Apply the taste patterns. Return: the direction lines [the table in visual-design-intelligence.md
§3], never using the words clean, modern, sleek, minimal or premium; the one element you push
to 100%; 2–3 token sets (font pair, type scale, radius set, shadow, palette seed, spacing base);
a greyscale wireframe of the key screen (its lead element, structure and density); your
riskiest assumption; and, if you can write files, one standalone HTML sample of the key screen
at [path], built only from your recommended set.
```

**Design director:**
```
You did not build this and will not be told why. Read the page, not the intent.
First write a 3–5 line inventory of what you see. Then read the direction lines below and judge
the screen against them and the brief. Put it beside the reference image and count the biggest
craft differences among your findings.
Start your report with one word: ship, fix, rebuild or recapture.
Then at most 8 findings ranked by cost to the user, each with severity (Blocking, High,
Medium, Low), location, problem, why it matters and the smallest fix. A direction you would not
have chosen is not a finding. Never invent a weakness.
End with 2–3 specific strengths and what the fixes must not dilute.
Inputs: [screenshots at widths, or URL], [brief packet], [direction lines], [reference image].
```

**Gate 2 scorer:**
```
You did not build these samples and will not see their code or rationale. Look at each
screenshot and write, in one line, the feeling it gives you. Only then read the feeling lines.
Score each sample 1–5, with one line of evidence that points at the screen:
Hierarchy: one thing wins at a glance, within [the budget in visual-design-intelligence.md §6.2].
Distinctiveness: with the palettes swapped and the logo hidden, it still differs from the other
samples and from the category clichés, and nothing depicts a reference object.
Craft: alignment, spacing rhythm, type and states, judged in the 2× crop.
Feeling: the screenshot delivers its feeling line within 3 seconds.
Never round a score up. End with the scores as a table: sample, the four scores, your feeling.
Inputs: [screenshots], [2× crops]; after your first impressions, [feeling lines],
[category clichés], [each direction's references, by name].
```

**Usability and access lens:**
```
Walk the primary task as [2–3 personas from 09-validation.md §1, or the project's personas].
For each, list exactly what slows or stops them, naming elements. Check the cognitive-load
list and the WCAG 2.2 AA table you are given. Report findings in the format: severity,
location, problem, who it affects, smallest fix.
Inputs: [screenshots or URL], [key tasks], [personas], [checklists].
```

**Evidence checker:**
```
Run and report, without opinions: scripts/design_lint.py on [path]; scripts/contrast_check.py
on [palette or pairs]; render [URL or file] at [widths] and list overflow, clipping and console
errors; a keyboard pass through [screen] noting focus visibility and order.
Report each command and its result.
```

**Challenger:**
```
The current decision is [decision], chosen because [evidence]. Argue for [alternative] in at
most 150 words, citing evidence: research, the approved direction or measurements. Then read
the defence and rebut it in at most 80 words.
```

Sources for this file are credited in the README.
