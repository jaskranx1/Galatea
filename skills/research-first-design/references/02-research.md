# Phase 02 — Deep UX research & competitive analysis

**Goal:** learn how this problem is experienced and solved — in this industry and in others — before proposing anything. This is one of the most important phases.
**Output:** a research log, a competitive benchmark, real product flow research for the key tasks, user-voice themes, behavioural insights, and notes ready for synthesis.

## Contents
1. Plan the research
2. Industry and product ecosystem
3. Competitive product research (set, method, benchmark table) — and real product flows for each key task (`02-product-flow-research.md`)
4. Sources and how to judge them
5. User voice: reviews, forums, support threads
6. Behaviour
7. Learn from successful products — mechanics, not visuals
8. Research log and citations
9. When to stop

## 1. Plan the research

Turn the discovery brief's research questions into a plan: for each question, where the answer is likely to be and what would change in the design depending on the answer. Research you can't connect to a decision is padding.

Scale it to the depth. For Full depth, a typical benchmark covers 5–8 products, including at least one analogous product from a different industry. For Focused depth, 3–5 strong references for the specific task, fewer only when good examples don't exist.

In both, add a round of real product flow research for each key task (`02-product-flow-research.md`): how 3–5 shipped products handle that task from entry to outcome, including their states.

Do genuine research with real search and browsing tools when you have them. Don't rely on memory for anything that can be checked: products change, studies get revised, and remembered details are often wrong. If you can't browse in this environment, say so at the start and label knowledge-based statements accordingly.

## 2. Industry and product ecosystem

Investigate:
- Industry-specific workflows and vocabulary — what users call things feeds your labels and navigation later.
- Common user expectations and conventions — what users will assume works a certain way because other products do.
- Existing solutions and emerging product experiences.
- Common usability problems in the category.
- Market gaps and opportunities to improve existing experiences.
- Regulations or standards that shape the experience (financial disclosures, health data, consent, accessibility law).

## 3. Competitive product research

### Choose the set
- **Direct competitors** — same problem, same users.
- **Indirect competitors** — same job, different approach (including spreadsheets, email, or a person who does it by hand).
- **Analogous products** — a different industry solving a similar behavioural problem. For "help a team see whether they're on track", look at fitness apps' progress feedback or delivery tracking's reassurance at each step. The best inspiration often comes from here.

### Study the actual product, not the marketing site
Marketing pages show the best screenshot, not the workflow. Look for:
- Help-centre and documentation articles (they usually show real screens and step-by-step flows)
- Public demos, sandboxes, free tiers, interactive product tours
- App-store screenshots and release notes
- Walkthrough and review videos
- Public design systems and their usage guidelines
- Changelogs (what a team keeps fixing reveals pain points)
- Case studies and talks by their designers

Don't create accounts with anyone's details, bypass paywalls, or scrape against a site's terms. If something is behind a login you can't use, record what you couldn't see.

### Go one level down: the key tasks
The benchmark compares products as a whole. For the specific tasks the key screens will support, follow the real product interface and user flow research protocol in `02-product-flow-research.md`. It covers complete journeys, their states, the reasoning behind each pattern, a comparison across products, and an original solution for ours.

### What to analyse
Onboarding · navigation structure · user journeys · screen layouts · information architecture · interaction patterns · feedback mechanisms · how information is presented · empty states · error prevention · decision-making support · accessibility · mobile and responsive behaviour · strengths and weaknesses.

### Benchmark table

| Product | Type | Problem solved | UX approach | Interesting patterns | Weaknesses | Opportunities for us | Evidence |
|---|---|---|---|---|---|---|---|
| … | direct / indirect / analogous | … | … | … | … | … | links + dates; note anything you couldn't access |

After the table, write 3–5 takeaways: what the category converges on (conventions users will expect), where everyone is weak (opportunity), and which patterns are worth adapting — and why they do or don't suit our users.

Don't copy competitor interfaces. Understand the reasoning behind their decisions and decide whether that reasoning applies to our users.

## 4. Sources and how to judge them

Starting points — explore beyond them:

**UX research & usability**
- Nielsen Norman Group — https://www.nngroup.com/ (articles free; full reports paid)
- Baymard Institute — https://baymard.com/ (e-commerce and form UX; many articles free, full research paid)
- UX Library — https://www.uxlibrary.org/
- UX Collective — https://uxdesign.cc/ (practitioner essays; treat as opinion unless they cite evidence)

**Real product interfaces, user flows and interaction details**
Mobbin · Page Flows · UX Archive · UI Discovery · Refero · Nicelydone · SaaSFrame · Good UX by Appcues (formerly Really Good UX) · Growth.Design case studies · UX Bites by Built for Mars · Spotted in Prod · Design Spells. Links, what each one offers, and access notes are in `02-product-flow-research.md` §4.

**Product design & interface inspiration**
- Godly — https://godly.website/
- Awwwards — https://www.awwwards.com/
- SiteInspire — https://www.siteinspire.com/

**Also valuable**
- Public design systems with researched guidance: GOV.UK Design System, U.S. Web Design System, IBM Carbon, Shopify Polaris, Atlassian Design System, GitHub Primer, Material Design, Apple Human Interface Guidelines.
- W3C WAI — WCAG and the ARIA Authoring Practices Guide — for accessible patterns.
- Laws of UX (lawsofux.com) as an index; follow its links back to the original research.
- Academic work via Google Scholar or the ACM Digital Library (CHI, CSCW) for behaviour and interaction questions.
- Official product documentation, real user reviews (app stores, G2, Capterra, Trustpilot), community forums and Reddit, product walkthroughs.

Several interface libraries (Mobbin, Page Flows, Refero and others) keep most content behind an account or paid plan. If you couldn't access it, don't describe it — note the gap and suggest the user review it if they have access.

Use these sources to understand patterns, flows, interaction decisions and conventions — not to copy UI. Inspiration galleries (Godly, Awwwards, SiteInspire) show craft and visual ideas, mostly for marketing sites; they are weak evidence for product usability.

Judge every source: Who wrote it, and what is their evidence? When was it published (UX advice ages)? Is it a study, expert opinion, a vendor selling something, or one person's experience? Prefer primary sources; when an article cites a study, find the study.

## 5. User voice: reviews, forums, support threads

Reviews and community posts reveal real pain points in users' own words. They're also skewed — the angry and the delighted post most — so:
- Gather a sample and note its size, where it came from and when.
- Group comments into themes; count how many independent people mention each one.
- Call something a recurring problem only when it shows up across several independent people or sources; otherwise label it an individual opinion.
- Quote sparingly, with links. Never invent, merge or "tidy up" a quote.

| Theme | Mentions (of N sampled) | Sources | Recurring or individual? | Design implication |
|---|---|---|---|---|

## 6. Behaviour

Choose the 2–4 behavioural or psychological frameworks that clearly connect to the problem, and use them to explain behaviour and generate design implications. `behavioural-frameworks.md` has the menu, when each applies, and how each gets misused. For each framework you use, record: why it's relevant here → what it reveals → which design decision it drives.

## 7. Learn from successful products — mechanics, not visuals

Study products that solve complicated problems in remarkably simple ways, extract the mechanism, and leave the branding behind.

Example — Duolingo makes language learning engaging. Don't copy its green, its characters, its badges or its streak flame. Investigate which mechanisms actually drive the experience, for example:
- breaking complicated learning tasks into small activities
- immediate feedback
- progressive difficulty
- repetition and practice
- clear progress indicators
- rewards and motivation
- short sessions
- low friction between lessons
- personalised learning

Find evidence for each (the company's own research and engineering writing, independent studies, credible analyses — including criticism), then ask whether the same behavioural principle addresses *our* users' actual barrier. A mechanism that helps one audience can hurt another — streaks motivate some people and create guilt or anxiety in others — so check the fit against your users. Apply the same approach to any product you learn from.

| Product | Mechanism | Evidence it works (source) | Underlying principle | Fits our users / problem? | How we'd adapt it (not copy it) |
|---|---|---|---|---|---|

## 8. Research log and citations

Keep a running log while you research, so synthesis is traceable:

| # | Title | Publisher / author | Published | Accessed | Type | URL | Supports which finding |
|---|---|---|---|---|---|---|---|

Type = study / expert article / product evidence / user reviews / documentation / opinion.

Cite in deliverables as: finding — [Title, Publisher, date](URL), with the section if useful. If no publication date is available, write "n.d." rather than guessing one.

## 9. When to stop

Stop when the research questions are answered well enough to make design decisions and new sources keep repeating what you already know. List the questions you couldn't answer and how they could be answered later (analytics, interviews, a usability test, a stakeholder).
