# Galatea

**Crafted until it comes alive.**

A design skill for AI agents that gives research and visual craft equal weight. It finds the real problem, studies how real products solve it and gets your approval on the flows. Then it explores distinct art directions from your taste and real references, and builds current, accessible interfaces, checked against references in the rendered result rather than the code.

It works in any agent that supports [Agent Skills](https://agentskills.io/home), the open `SKILL.md` standard: Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI, OpenCode, Windsurf and many more, as well as Claude Design and claude.ai.

> **Research first. Think second. Design third. Prove it in the render.**

Named after Galatea, the statue in the Pygmalion myth that was carved so beautifully it came to life. The skill crafts designs until they feel alive, but avoids the sculptor's mistake of falling for his own work: every design is judged in the render, and by a reviewer who didn't make it. Say it *gal-ah-TAY-ah*.

*Formerly **Research-First Design**. Upgrading? See [Upgrading from 1.x](#upgrading-from-research-first-design-1x).*

- [Install](#install)
- [Use it](#use-it)
- [What to expect](#what-to-expect)
- [Your taste](#your-taste)
- [Use it in Claude Design and claude.ai](#use-it-in-claude-design-and-claudeai)
- [What makes it different](#what-makes-it-different)
- [Credits](#credits)

---

## Install

### Any agent, in one command

```bash
npx skills add jaskranx1/research-first-design --skill galatea
```

The [skills CLI](https://github.com/vercel-labs/skills) finds the agents on your machine and asks which ones to install into. Add `-g` to install for all your projects instead of just this one, or `-a` to pick agents, for example `-a codex -a cursor`. It needs a recent Node.js.

### Claude Code, as a plugin

Run these inside Claude Code:

```
/plugin marketplace add jaskranx1/research-first-design
/plugin install galatea@galatea
```

### Any agent, by hand

Copy the `skills/galatea` folder into the folder your agent reads skills from:

```bash
git clone https://github.com/jaskranx1/research-first-design.git

# Codex, GitHub Copilot, Gemini CLI and OpenCode all read ~/.agents/skills
mkdir -p ~/.agents/skills && cp -r research-first-design/skills/galatea ~/.agents/skills/

# Claude Code (Cursor reads this folder too)
mkdir -p ~/.claude/skills && cp -r research-first-design/skills/galatea ~/.claude/skills/
```

Where each agent looks:

| Agent | One project | All your projects |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Cursor | `.agents/skills/`, `.cursor/skills/` or `.claude/skills/` | `~/.cursor/skills/` or `~/.claude/skills/` |
| GitHub Copilot | `.agents/skills/`, `.github/skills/` or `.claude/skills/` | `~/.agents/skills/` or `~/.copilot/skills/` |
| Gemini CLI | `.agents/skills/` or `.gemini/skills/` | `~/.agents/skills/` or `~/.gemini/skills/` |
| OpenCode | `.agents/skills/`, `.opencode/skills/` or `.claude/skills/` | `~/.agents/skills/`, `~/.claude/skills/` or `~/.config/opencode/skills/` |
| Windsurf | `.windsurf/skills/` | `~/.codeium/windsurf/skills/` |

For Goose, Kiro, Roo Code, Cline, Amp, Antigravity and others, see the skills CLI's [list of agents and folders](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). If your agent doesn't see the skill, restart it.

## Use it

Open your project in your agent and ask for design work in plain language. The skill starts on its own when your request matches:

```
Design an onboarding flow for our habit app.
```

```
Redesign the checkout page; conversion dropped after the last release.
```

```
The spacing on this pricing card feels off, can you fix it?
```

To call it by name, type `/galatea` in Claude Code or `$galatea` in Codex. In any agent you can also say *"use the galatea skill"*.

## What to expect

- The agent tells you how deep it will go: the full process for new products and redesigns, a short one for small fixes.
- Before planning any screen, it studies how 3–5 real products handle the same task, as complete flows rather than single screenshots, and then designs its own solution. It uses sources it can actually see, and tells you about any it couldn't open.
- It stops and asks for your approval before starting visual design. Reply **"approved"** to continue, or tell it what to change.
- Visual design starts from your taste profile and a reference board, at least half from outside software. It sketches eight directions, drops the three most predictable, and shows you **three different visual directions**, each with one pushed signature element and a locked set of tokens, as a real sample screen you can open in your browser (in `design/explorations/`). Pick one, ask for changes, or mix parts of them. It never picks for you, and it records your choice and your reasons.
- Alongside them it suggests at least three places where a less conventional technique could make the product better. Each comes with its costs, and you decide which to pursue.
- It builds the most important screen first and checks it with you before designing the rest.
- It judges the rendered screens, not just the code: it puts each one beside a reference, fixes the five biggest differences and compares again, then runs its checks. Where it can, a separate reviewer agent that didn't build the screen critiques it. It tells you what it couldn't check.
- It writes the design system as a `DESIGN.md` in your project, including rules it learns from your corrections, so future sessions and other design tools follow them.
- Everything else it writes is saved in a `design/` folder in your project.

### Your taste

`skills/galatea/references/taste.md` is your taste profile: your likes, dislikes and the products you look up to, and every direction you picked or rejected, in your own words. The agent adds to it after each choice and writes a pattern only when the same reason comes up twice. Add 15–30 reference images to `references/benchmarks/`, with a note for each (`benchmarks/notes.md` explains how).

The skill now stops for taste input before any visual direction. If your profile, your benchmark notes and the project hold none, it asks you five quick questions or shows you nine references to pick from. Only *"skip it, just design"* lets it go on without them.

**Back both up before updating or reinstalling the skill:** a reinstall replaces the folder. Where the folder can't be written (claude.ai, read-only installs), the agent keeps the profile in your project as `design/taste.md`.

To keep your taste out of git in a clone of this repo, put your `taste.md` and a `benchmarks/` folder in `personal/` (git-ignored) and run `scripts/build-personal-skill.sh`: it writes `dist/galatea.skill`, the public skill with your files in place, ready to install.

### Tips

- Turn on web search so the agent can research with real sources.
- If your agent has a connector (an MCP server) for a pattern library such as Mobbin, it uses it to look at real product flows.
- Give the agent a way to see what it builds, such as Playwright or a browser extension like Claude in Chrome. Without one, it reviews the code and tells you what it couldn't check.
- Independent reviews use subagents when your agent can start them. Say *"no subagents"* to keep everything in one thread: cheaper, but the review is marked as single-context.
- The bundled scripts need Python 3. Without it the skill still works, and it tells you what it couldn't measure.
- To skip the research, say so: *"skip the research, just design it."* The agent will tell you the risk and then go ahead.
- To pick up where you stopped, open the same project and say *"continue the design work."* The agent reads the `design/` folder and `DESIGN.md` and carries on from your last approval.
- Want fewer stops? Say *"once I pick a direction, build all the screens."*

---

## Use it in Claude Design and claude.ai

### 1. Install

1. Download **`galatea.zip`** from the [latest release](https://github.com/jaskranx1/research-first-design/releases/latest), or build it from a clone with `cd skills && zip -r ../galatea.zip galatea`.
2. In Claude, go to **Customize → Skills**.
3. Click **+ → Create skill → Upload a skill** and choose the zip file.
4. Make sure the skill is **switched on**.
5. In **Settings → Capabilities**, turn on **Code execution** (skills need it) and **Web search** (for the research).

### 2. Use it

Start a new design and describe what you need, not what it should look like:

```
Our sales team needs a dashboard. Can you design it?
```

```
Design a mobile app that helps people with ADHD build habits.
```

You can attach screenshots, briefs or links. Claude uses them as context.

### 3. What to expect

- Claude researches and plans first, including how real products handle the same task, and shares the research, user flows and screen list for you to review.
- When you reply **"approved"**, it shows **three visual directions** on the canvas: the same screen in three genuinely different styles, built from your taste and real references. Pick one, ask for changes, or mix parts of them.
- It suggests at least three places where a less conventional technique could make the product better, with the costs, and you choose which to pursue.
- Before adding UI libraries or icon sets, it shows you the options and their licences so you can approve them.
- It designs the most important screen first, checks it with you, then designs the rest.
- It reviews the rendered design as a strict design director would, fixes the biggest weaknesses first, tells you what it couldn't check, and records the major design decisions and why they were made.
- At the end you get a handoff document for developers.

### Tips

- Say *"keep it short"* or *"quick version"* for small changes, and Claude will skip the heavy research.
- To change direction at any point, just say so. Claude updates the plan before redesigning.

---

## What makes it different

- **Two equal priorities.** Every decision traces to evidence, and the visual design gets the same rigour, because people judge a product by what they see.
- **Works in any agent.** Galatea follows the open Agent Skills standard: one `SKILL.md`, plain Markdown references and standard-library Python scripts. Nothing in the method depends on one vendor, and when an agent lacks a tool (subagents, a browser, code execution), the skill adapts and says what it couldn't check.
- **Current by default, distinctive in one place.** About 90% of the interface follows current conventions, executed precisely; one signature element is pushed hard. `current-craft.md` holds benchmark products (checked December 2026) and the AI-generated and crafted versions of 14 common idioms.
- **Reference-led and taste-led.** Your taste profile and a reference board, at least half from outside software, replace the model's average. Every render is compared with a reference before any rule check runs.
- **Visual design intelligence.** One reference owns the exact values: an ambition level per surface, the "rut" to avoid, art directions written as direction lines, colour built in OKLCH, type, spacing, surfaces, icons, imagery, motion decided by how often people see it, the browser details generators skip, twelve visual QA lenses and the token lock.
- **A design council.** The agent that built a screen is its weakest reviewer. Independent agents generate competing directions, a design director who didn't build the screen reviews it with restricted inputs, and two agents argue any contested decision before it's settled. Without subagents, the roles run in one thread and the review says so.
- **Tiered anti-AI rules.** A Floor of access and honesty rules that are never waived; 12 hard tells, waivable only with a reason specific to the screen; idioms that are allowed when executed well; a Polish checklist; and a dated calibration list of the looks generators fall into.
- **Research sources an agent can actually see.** Free, openly viewable sources come first. Mostly paid libraries are used only through your own connector or account.
- **Scripts** (Python 3, standard library only):
  - `palette.py` builds a contrast-checked colour system from one brand colour.
  - `contrast_check.py` measures WCAG contrast and suggests the nearest passing colours.
  - `design_lint.py` scans code for the Floor, the hard tells, idioms to compare with the execution table, and Polish details, tagged by tier. Three checks guard the Gate 2 samples: `type-size-budget`, `shared-exploration-base` and `image-as-icon`.

### What changed in 3.1

- **Taste comes first.** Without a taste profile, benchmark notes or references, Phase 06 stops before any direction and asks five questions or runs a pick round. Only an explicit "skip it" waives it.
- **Composition before style.** Three greyscale wireframes, each with a different lead element, structure and density, come before any colour. Same IA no longer means same layout.
- **A category cliché list** comes before references and sketches. Each direction may use one cliché, on purpose.
- **The literal test.** A screen that draws its reference object fails; only the quality carries over.
- **A Feeling line** joins the direction lines: what the user feels in the first 3 seconds, different in each direction.
- **A hierarchy budget:** one display-size element and two type sizes above 24 px per view.
- **An image policy** for samples and prototypes: no AI-generated photos, no photos as icons, and illustrative labels outside the design.
- **Smaller, deeper Gate 2 samples:** one finished key-moment screen per direction at the primary viewport, plus a 2× crop, each from its own empty file.
- **A scored review:** a reviewer that sees only the screenshots scores each sample on hierarchy, distinctiveness, craft and feeling. Anything under 4 is fixed or reported with its reason.
- **Example leaks removed.** The examples that turned into designs in 3.0 are gone; what remains shows a format only.
- **Lint and evals:** three new review checks in `design_lint.py`, eight new graders for visual directions, and a `taste-required` eval.

### What changed in 3.0

- **References over bans.** The 43 Reflex tells became 12 hard tells, renumbered R1–R12. Other idioms are allowed when built the crafted way, shown in the new `current-craft.md`.
- **Your taste leads.** New `reference-taste.md`, `taste.md` and `benchmarks/`. Picks and rejects are recorded in your words.
- **Phase 06** gained "Going beyond average" (eight sketches, the three most predictable dropped, one pushed signature per direction) and a token lock. The user always chooses.
- **Every render is compared with a reference**, at least twice for samples. The Date, Average and Taste lenses replace Swap and Calibration.
- **Libraries:** headless primitives are fine, default looks are restyled, and Lucide and Phosphor are allowed with a reason. `07-resource-discovery.md` is over a third shorter. `design_lint.py` gained a review tier.
- **Evals:** five new visual-direction graders and a `taste-learning` eval.

### What changed in 2.0

Renamed from Research-First Design to Galatea, and made to work in any agent that supports Agent Skills. Added visual design intelligence, the design council, Floor, Reflex and Polish tiers, `DESIGN.md` output, `palette.py`, and research sources an agent can actually see (Pixlpin; Mobbin and Refero through your connector).

## Upgrading from Research-First Design 1.x

The skill's name changed, so remove the old one first.

**Plugin:**

```
/plugin uninstall research-first-design@research-first-design
/plugin marketplace remove research-first-design
/plugin marketplace add jaskranx1/research-first-design
/plugin install galatea@galatea
```

**Copied folder:** delete the old `research-first-design` folder from your skills folder (for example `~/.claude/skills/research-first-design`), then install Galatea as described in [Install](#install).

**Claude Design:** switch off or delete the old skill, then upload `galatea.zip`.

Existing `design/` folders keep working: the phases and file names are unchanged.

---

## Credits

Galatea's methods were researched from these sources and rewritten for this skill. No code was copied; where wording or values were adapted, the licence is listed.

| Source | Licence | What informed Galatea |
|---|---|---|
| [anthropics/skills — frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Apache-2.0 | The current "tasteful AI" looks (calibration list), planning then reviewing the plan, one orchestrated motion moment, interface writing |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | MIT | Floor, Reflex and Finish tiers with recorded waivers; the pre-build critique axes; fresh-context reviewers with restricted inputs; many of the tells and their thresholds |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache-2.0 | Surface modes; the rut and the standing exit; isolated reviewers and the single-context banner; personas; the cognitive-load checklist; browser surfaces; drift toward generator defaults |
| [heydamir/unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Direction in five lines, quiet chrome and rich moments, spacing, radius and hairline values. Adapted, with changes |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | MIT | Motion decided by frequency, easing curves and durations, learning rules from corrections |
| [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | MIT | OKLCH colour ramps and the brand fill step; one owner per rule; interface writing for labels, errors and empty states |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | MIT | Web interface details: robustness, browser surfaces, typographic details |
| [ibelick/ui-skills](https://github.com/ibelick/ui-skills) | MIT | Consensus craft details: concentric radii, press scale, borders for structure and shadows for depth |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | MIT | House-style rules, weighed in 2.0's "Contested rules" and now reflected in the allowed idioms (`08-anti-ai-design.md`) |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT | Reviewing rules by priority, critical and high first |
| [Ezra-Y/awesome-claude-ui-armory](https://github.com/Ezra-Y/awesome-claude-ui-armory) | MIT | A map of the design-skill landscape |
| [zhuyansen/awesome-claude-design-skills](https://github.com/zhuyansen/awesome-claude-design-skills) | CC0 | A map of the design-skill landscape |
| [gptnius/skills-library](https://github.com/gptnius/skills-library) | MIT | Reviewing third-party skills' scripts and hooks before installing them |
| [google-labs-code/design.md](https://github.com/google-labs-code/design.md) | Apache-2.0 | The DESIGN.md format |
| ["100 color combinations to influence your next design"](https://www.figma.com/resource-library/color-combinations/), Figma | Article | Colour properties and the six harmony types |
| ["10 Signs of AI-Generated Design and How to Make Yours Not Look Like It"](https://pub.towardsai.net/10-signs-of-ai-generated-design-and-how-to-make-yours-not-look-like-it-482ff7da81fc), Towards AI | Article | The original anti-AI-design list |
| [Tailwind CSS colours](https://tailwindcss.com/docs/colors) | MIT | Calibrating `palette.py`'s ramp shape |

## Licence

[MIT](LICENSE)
