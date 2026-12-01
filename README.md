# Research-First Design

A Claude skill that makes Claude work like a senior product designer, UX researcher and design strategist — not a screen generator.

> **Research first. Think second. Design third.**

Ask Claude for "a dashboard with charts" and it will normally draw one. With this skill, it first finds out which decisions people are trying to make, researches how others solve the problem (with cited sources), maps flows and information architecture, and asks for your approval. Only then does it design a distinctive, accessible interface that doesn't look AI-generated, check it, and write a developer handoff.

It works in **Claude Code**, **claude.ai** and **Claude Design**.

## What it does

The skill runs a 10-phase process with two approval gates:

| # | Phase | You get |
|---|---|---|
| 01 | Brief understanding & discovery | A discovery brief. If something critical is missing, a few focused questions with suggested defaults |
| 02 | Deep UX research & competitive analysis | Research log with sources, competitor benchmark, user-review themes, behavioural insights |
| 03 | Synthesis & problem definition | Research report, problem statement, How Might We questions, prioritised opportunities |
| 04 | User flow & information architecture | Flows (Mermaid), IA, screen inventory, states for every key element |
| 05 | **Gate 1: your approval** | The research and experience plan, presented for review. No visual design before you approve |
| 06 | Visual direction | Personality, colour system with measured contrast, typography, principles, tokens |
| 07 | UI design & library selection | Library shortlist with verified licences (**Gate 2**), then the real screens |
| 08 | Anti-AI-design review | A check against 24 "generated-looking" patterns |
| 09 | Usability & accessibility validation | Heuristic review, cognitive walkthrough, WCAG 2.2 AA checks, prioritised issue log |
| 10 | Handoff | A document that developers, PMs and stakeholders can all use |

**It scales to the request.** New products, features and redesigns get the full process. Additions to an existing product get a focused version. Small fixes ("the spacing on this card feels off") get a quick path: no research and no gates, but the same quality and accessibility rules. Claude tells you which depth it chose, and you can override it.

**It's honest about evidence.** Every claim is labelled: confirmed, research finding (with URL and date), assumption, hypothesis, or needs confirmation. It never invents statistics, quotes or competitor features, and it says when it couldn't access a source (many pattern libraries need a login).

**It avoids the AI look.** No default purple-blue gradients, glassmorphism everywhere, emoji icons, hero-plus-three-cards layouts, filler copy or fake dashboards. Lucide, Phosphor Icons, shadcn/ui, Radix UI and Base UI are avoided by default unless you approve an exception, and every library it proposes has its licence checked against official sources.

## Install

### Claude Code

Copy the skill folder into your personal skills folder:

```bash
git clone https://github.com/jaskranx1/research-first-design.git
mkdir -p ~/.claude/skills
cp -r research-first-design/skills/research-first-design ~/.claude/skills/
```

Or install it as a plugin from this repository:

```
/plugin marketplace add jaskranx1/research-first-design
/plugin install research-first-design@research-first-design
```

### claude.ai and Claude Design

1. Download `research-first-design.zip` from the [latest release](https://github.com/jaskranx1/research-first-design/releases), or zip the `skills/research-first-design` folder yourself (the folder must be at the root of the zip).
2. In Claude, open **Customize → Skills**, choose **+ → Create skill → Upload a skill**, and upload the zip.
3. Make sure the skill is switched on. Code execution must be enabled for skills to work, and it also lets the bundled scripts run.

### Claude API

Upload the skill folder through the Skills API. See [Anthropic's Agent Skills documentation](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).

## Use

Just ask for design work as you normally would:

- "Design an onboarding flow for our habit app."
- "Our sales team needs a dashboard — can you design it?"
- "Redesign the checkout page; conversion dropped after the last release."
- "The spacing on this card feels off, can you fix it?"

Claude picks the depth, does the research, and stops for your approval before visual design. To skip a gate, say so ("skip the research, just design it"). Claude will tell you what risk that adds and then do it.

In a code project, deliverables are saved as Markdown in a `design/` folder (discovery brief, research, experience blueprint, visual direction, validation, handoff, decision log). In claude.ai and Claude Design, they appear as documents or artifacts.

## Bundled scripts

Both use only the Python 3 standard library.

- `scripts/contrast_check.py`: WCAG 2.x contrast ratios for colour pairs or a whole palette (`--matrix`), with pass/fail per use and the nearest passing colour when a pair fails. Supports hex, `rgb()`, `hsl()`, `oklch()`, `oklab()` and named colours, including transparency.
- `scripts/design_lint.py`: scans a codebase or prototype for "AI-generated" tells: default-avoided libraries, emoji icons, purple-blue gradients, gradient text, heavy blur, spacing/radius/shadow/colour sprawl, oversized headings and filler copy.

```bash
python3 scripts/contrast_check.py "#59616B" "#F7F6F3"
python3 scripts/design_lint.py path/to/project
```

## Repository layout

```
skills/research-first-design/
├── SKILL.md                     # the workflow, gates, rules
├── references/                  # one file per phase, loaded only when needed
│   ├── 01-discovery.md … 10-handoff.md
│   └── behavioural-frameworks.md
├── scripts/                     # contrast checker, design linter
└── evals/                       # test cases (not included in the uploaded skill)
```

## Tests

`skills/research-first-design/evals/` contains test cases in the format used by `claude plugin eval`. From the skill folder:

```bash
claude plugin eval . --allow-tools Write,Edit,Bash,WebSearch,WebFetch --scaffold
```

These are real, billed model runs.

## Licence

TBD
