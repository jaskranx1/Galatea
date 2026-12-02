# Research-First Design

A Claude skill that researches the problem, plans the flows and gets your approval before it designs any UI.

> **Research first. Think second. Design third.**

- [Use it in Claude Code](#use-it-in-claude-code)
- [Use it in Claude Design](#use-it-in-claude-design)

---

## Use it in Claude Code

### 1. Install

**Option A: as a plugin (recommended)**

Run these inside Claude Code:

```
/plugin marketplace add jaskranx1/research-first-design
/plugin install research-first-design@research-first-design
```

**Option B: copy the skill folder**

```bash
git clone https://github.com/jaskranx1/research-first-design.git
mkdir -p ~/.claude/skills
cp -r research-first-design/skills/research-first-design ~/.claude/skills/
```

Restart Claude Code after installing.

### 2. Use it

Open your project in Claude Code and ask for design work in plain language. The skill starts automatically:

```
Design an onboarding flow for our habit app.
```

```
Redesign the checkout page; conversion dropped after the last release.
```

```
The spacing on this pricing card feels off, can you fix it?
```

You can also start it directly by typing `/research-first-design` and then your request.

### 3. What to expect

- Claude tells you how deep it will go: the full process for new products and redesigns, a short one for small fixes.
- Before planning any screen, it studies how 3–5 real products handle the same task, as complete flows rather than single screenshots, and then designs its own solution. It tells you which sources it couldn't open: several pattern libraries need a paid account.
- It stops and asks for your approval before starting visual design. Reply **"approved"** to continue, or tell it what to change.
- Next it shows you **three different visual directions**, each as a real sample screen you can open in your browser (in `design/explorations/`). Pick one, ask for changes, or mix parts of them.
- Alongside them it suggests at least three places where a less conventional technique could make the product better, for example a custom chart or a meaningful transition. Each comes with its costs, and you decide which ones to pursue.
- It builds the most important screen first and checks it with you before designing the rest.
- It judges the rendered screens, not just the code. It lists the defects it sees, fixes the biggest first, checks again, and tells you what it couldn't check (for example, when no browser is available). It also keeps a short record of the major design decisions and why they were made.
- Everything it writes is saved in a `design/` folder in your project.

### Tips

- Turn on web search so Claude can do the research with real sources.
- If Claude has a connector for a pattern library such as Mobbin, it uses it to look at real product flows.
- Give Claude a way to see what it builds, such as Playwright or the Claude in Chrome extension. Without one, it reviews the code and tells you what it couldn't check.
- To skip the research, say so: *"skip the research, just design it."* Claude will tell you the risk and then go ahead.
- To pick up where you stopped, open the same project and say *"continue the design work."* Claude reads the `design/` folder and carries on from your last approval.
- Want fewer stops? Say *"once I pick a direction, build all the screens."*

---

## Use it in Claude Design

### 1. Install

1. Download **`research-first-design.zip`** from the [latest release](https://github.com/jaskranx1/research-first-design/releases/latest).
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
- When you reply **"approved"**, it shows **three visual directions** on the canvas: the same screen in three different styles. Pick one, ask for changes, or mix parts of them.
- It suggests at least three places where a less conventional technique could make the product better, with the costs, and you choose which to pursue.
- Before adding UI libraries or icon sets, it shows you the options and their licences so you can approve them.
- It designs the most important screen first, checks it with you, then designs the rest.
- It reviews the rendered design as a strict design director would, fixes the biggest weaknesses first, tells you what it couldn't check, and records the major design decisions and why they were made.
- At the end you get a handoff document for developers.

### Tips

- Say *"keep it short"* or *"quick version"* for small changes, and Claude will skip the heavy research.
- To change direction at any point, just say so. Claude updates the plan before redesigning.

---

## Licence

[MIT](LICENSE)
