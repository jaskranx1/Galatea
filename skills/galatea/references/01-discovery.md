# Phase 01 — Brief understanding & product discovery

**Goal:** understand what is really being asked, what problem sits behind it, and what you still don't know — before any solution exists.
**Output:** a discovery brief, plus a short list of focused questions if something critical is missing.

Don't start visual design in this phase.

## 1. Read everything first

Go through the prompt, documents, screenshots, references, links, the existing product and codebase (if any) before asking anything. Note what each item tells you and what it doesn't.

Then answer these, labelling each answer with its evidence status (section 3):

- What product, feature or experience are we creating?
- What problem is it meant to solve?
- Who experiences the problem? (segments, roles, context, expertise, devices, abilities)
- Why does the problem exist? (root cause, not symptom)
- When and where does it occur? (moment, frequency, environment, device)
- How are people solving it today? (workarounds, competitors, spreadsheets, other people)
- What frustrates them, and what do they expect that they aren't getting?
- Which business objectives are connected? (revenue, retention, cost, risk, compliance)
- What does a successful solution look like, and how would we know? (measures of success)
- What technical, operational, legal and business constraints exist?

## 2. Separate the requested solution from the problem

People often describe problems as solutions: "I want a dashboard", "add a chatbot", "make it modern". Treat the request as a hypothesis. Work out what job the requested thing is supposed to do, then judge whether it's the best way to do that job. Sometimes it is — the point is to know why.

| They ask for | Investigate first |
|---|---|
| "A dashboard with charts and reports" | What decisions are users trying to make? What information do those decisions need? How often do they need it? What causes delays in their current workflow? What must be visible immediately? What should they be able to do from there? |
| "An AI chatbot for support" | Which questions go unanswered today, and why — missing answers, hard to find, or not trusted? Would better navigation, search or inline help solve more of it? |
| "Make it look more modern" | What is the real perception problem — trust, competence, price positioning, outdated workflows? Who said it, and compared to what? |
| "Add onboarding" | Where do new users get stuck or drop off? What do they need to succeed in their first session? |
| "Copy this screenshot / reference" | What exactly works for them in it — layout, density, tone, a specific interaction? Does that fit our users, content and constraints? |

## 3. Evidence labels

Use these in every deliverable, so nobody mistakes a guess for a fact:

| Label | Meaning | Example |
|---|---|---|
| Confirmed | Stated by the user or in their materials | "Reps work in HubSpot all day (user)." |
| Research finding | From a source you read in this session — cite it | "Source X reports Y (title, publisher, URL, date)." |
| Assumption | Your reasonable inference — name what it rests on | "Managers probably check progress weekly, based on the weekly pipeline meeting mentioned in the brief." |
| Hypothesis | A belief to test with users or data | "Reps will check progress daily if it's visible inside the tool they already use." |
| Needs confirmation | Only the user or their team can answer | "Is closed-won data available in real time, or synced nightly?" |

Never present an assumption as a research finding.

## 4. Incomplete or ambiguous briefs

1. **Research first.** Do preliminary research on the problem space (industry, typical users, common workflows, existing products) so your questions are informed and you don't ask anything research could answer.
2. **Find what's critical.** Critical information would change the problem definition, the audience, the scope or a hard constraint — and research can't settle it.
3. **Ask only those questions** — usually 3–7. For each, say briefly why it matters and offer a default ("If you're not sure, I'll assume X"), so the user can answer quickly or accept your defaults. Use a structured question tool if your environment has one.
4. **Don't invent the missing pieces.** Leave them marked "Needs confirmation" in the brief.

If nothing critical is missing, don't stop to ask — list your assumptions in the brief and continue into Phase 02.

Good and weak questions:
- Good: "Who acts on this — reps checking their own progress, or managers coaching a team? It changes what goes first on the screen."
- Weak: "What features do you want?" — hands the design work back to the user.
- Weak: "Who is your target audience?" when the brief already implies it — shows you didn't read it.

## 5. Output: discovery brief

```markdown
# Discovery brief — [project]
Depth: Full | Focused | Quick — [one-line reason]

## Project overview
## Problem statement (draft — will be refined in Phase 03)
## Target audience (segments, context of use)
## Primary user needs
## Business objectives
## Current experience (how it's done today, and what goes wrong)
## Known constraints (technical, operational, legal, business, timeline)
## Research questions (what Phase 02 must answer)
## Areas requiring further investigation
## Evidence status
- Confirmed: …
- Assumptions: …
- Hypotheses: …
- Needs confirmation: …
## Questions for you (only if critical) — each with why it matters and a default
```
