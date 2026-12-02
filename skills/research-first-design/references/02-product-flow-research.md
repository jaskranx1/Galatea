# Phase 02 — Real product interface & user flow research

**Goal:** before designing any screen, find out how excellent shipped products handle the same user task. Look at the whole journey, every state and the reasoning behind each decision, then turn what you learn into an original solution.
**Output:** an analysis of each reference, a comparison across products, a decision on which patterns fit our product, and our own approach for the task. These feed Phase 03 synthesis and the Phase 04 blueprint.

The competitive benchmark (`02-research.md` §3) compares whole products. This protocol goes one level down, to the specific tasks the key screens will support. The same product can appear in both.

The point is to understand how good products solve a problem, not to reproduce their screens.

## Contents
1. When to run it
2. Define the exact task
3. Choose the references
4. Where to look
5. Investigate the whole journey
6. Understand the decision
7. Compare the products
8. Decide what fits our product
9. Translate it into an original solution
10. Output
11. Check before moving on

## 1. When to run it

| Depth | What to do |
|---|---|
| Full | One round for each key task in the discovery brief: usually the 2–4 tasks the most important screens serve |
| Focused | One round for the task being added or changed. This is the depth's targeted research |
| Quick | Don't run it: no external research at this depth. If a "quick" change turns out to redesign a flow, it isn't quick (see `SKILL.md`) |

Run it **before designing any screen**. If a screen appears later, in Phase 04 or Phase 07, whose task the research didn't cover, run a short round for that task before you design it. The Phase 07 screen brief records which references informed each screen.

## 2. Define the exact task

Write the task the way users would describe it, not as a screen name. "Pause my subscription for a few weeks without losing my preferences" is a task. "Subscription settings page" is a screen.

Record:
- **Who** does it, in what context and on which device.
- **Entry point:** where they start (a link in an email, the settings screen, a notification).
- **Success:** what "done" means to them.
- **Stakes:** what goes wrong if they get it wrong (money, data, time, embarrassment).

This definition is how you judge whether a reference is relevant. A product whose screen looks similar but serves a different task is not a relevant reference.

## 3. Choose the references

Find **at least 3–5 real products that solve a similar problem**, when enough examples exist.

- **Use real, shipped products.** Not concept shots, Dribbble or Behance explorations, UI kits or template marketplaces. A concept hasn't met real users, real data or real constraints.
- **Check relevance** against the task definition: same job, and similar users, stakes, frequency and platform. Note any difference that limits what the reference can tell you.
- **Include an analogous product** from another industry when it handles the same behavioural problem well. Cancelling a gym membership and cancelling a streaming service share a problem.
- **Check the date.** Libraries capture products at a point in time, and the live product may have changed since. Note the capture date when the library shows one, and prefer recent captures or the live product.
- **If fewer than three good examples exist,** say so. Don't pad the set with weak or irrelevant products.

## 4. Where to look

Starting points, checked on 2 December 2026. Access terms and contents change, so check them again when you use them.

| Source | What it offers | Best for | Access |
|---|---|---|---|
| [Mobbin](https://mobbin.com/) | Screens, multi-step flows, UI elements and website sections from real mobile apps, web apps and websites | Breadth: seeing how many products handle the same task | A free account is limited; flows need a paid plan |
| [Page Flows](https://pageflows.com/) | Screen recordings of user flows with step annotations, plus screenshots, UI elements and emails (iOS, Android, web) | Actual interaction behaviour: transitions, timing, feedback | Paid, with a low-cost trial |
| [UX Archive](https://uxarchive.com/) | A long-running library of mobile (iOS) user flows broken into step-by-step screens | Older iOS flows, and how a flow changed over time | Refused automated access when checked, so its current state is unconfirmed. uxarchive.app is a different product |
| [UI Discovery](https://uidiscovery.com/) | Real websites, web apps, dashboards, iOS screens, page sections and multi-screen flow studies | Web and dashboard references | Previews are free; full-size views need a paid plan |
| [Refero](https://refero.design/) | Curated real web and iOS screens, user flows and UI patterns | Searching screens by pattern or element | Limited free access and paid plans. The site renders only in a full browser |
| [Nicelydone](https://nicelydone.club/) | Screens, user flows and UI components from real SaaS web apps | SaaS flows: onboarding, billing, settings, permissions | A free account with limited viewing; paid plans |
| [SaaSFrame](https://www.saasframe.io/) | SaaS websites, product screens, patterns, user flows and emails | SaaS product screens and flows | A free account sees part of each flow (the first three steps when checked); paid plans |
| [Good UX by Appcues](https://goodux.appcues.com/) (formerly Really Good UX) | Screenshot examples with short write-ups: onboarding, product tours, upsell prompts, surveys, feature releases | In-app guidance and onboarding | Free. Published by an in-app onboarding vendor, so expect a tilt toward tours, tooltips and modals |
| [Growth.Design case studies](https://growth.design/case-studies) | About 50 slide-story case studies of real products' flows, each naming the psychological principles at work and citing sources | The psychology behind a decision | Free |
| [UX Bites by Built for Mars](https://builtformars.com/archive/ux-bites) | Short breakdowns of single UX moments in real products | Small details, and why they work | Much of the archive needs a paid membership. The old uxbites.com domain no longer hosts it |
| [Spotted in Prod](https://spottedinprod.com/) | Community-submitted clips of standout details in iOS apps | iOS interaction and motion details | Free to browse |
| [Design Spells](https://www.designspells.com/) | Write-ups of small interaction details in real products ("design details that feel like magic") | Micro-interactions and motion, for polish rather than core flows | Free |

**Don't rely on one source.** Across the set, combine at least two kinds of evidence: a library capture plus the product's help centre, a walkthrough video, app-store screenshots, or a public demo. Every library has blind spots and a selection bias.

**Other accessible evidence** (see `02-research.md` §3, "Study the actual product"):
- Help-centre articles, which usually walk through a flow step by step and describe what happens when things go wrong.
- Public demos, sandboxes and interactive product tours.
- Walkthrough and review videos.
- App-store screenshots and release notes.
- Changelogs, and the product team's own design or engineering writing.

**Connectors.** If your environment has a connector for one of these libraries (for example a Mobbin connector), use it: it returns the actual screens of real flows. Look at the images and describe only what they show, and cite the library's link for each one. The user's plan limits still apply.

**Access honesty.** If a source needs a login or a subscription you don't have, don't describe its contents. Record it as "not accessed", use other accessible evidence instead, and tell the user what a logged-in review would add. Partial access is partial evidence: if you could see only the first three steps of a flow, you saw three steps, and the rest is unobserved. Don't create accounts with anyone's details, bypass paywalls, or scrape against a site's terms.

## 5. Investigate the whole journey

Study complete journeys, not isolated screenshots. For each reference, trace the task from its entry point to its outcome:

**Entry point → each step (what the screen shows · what the user does · how the system responds) → decision points and branches → success or exit.**

Also record:
- **Navigation:** how users get in, move between steps, go back, and leave part-way.
- **Interaction patterns:** inline editing, progressive disclosure, defaults, confirmations, undo, validation timing, feedback.
- **System responses:** what changes on screen, what is confirmed (and how), and what arrives later (an email, a notification).
- **States:** loading, empty, error, success, and alternative paths such as cancelling part-way, editing, permission denied, offline, partial data, and first-time versus returning users. Help-centre articles often document the states a library doesn't show.
- **Platform:** where the evidence came from. Behaviour often differs between iOS, Android and web.

**Watch the interaction whenever you can.** Recordings (Page Flows, product videos, Spotted in Prod clips), public demos and live products show behaviour. A screenshot shows one moment. Don't infer transitions, timing, hover behaviour, validation or system responses from a still image.

**Don't invent missing flow steps.** If the evidence jumps from step 3 to step 5, write "step 4 not observed". For each claim, record whether it was **observed** (you saw it), **documented** (the product's own help or docs say so) or **inferred** (label it as an assumption).

## 6. Understand the decision

For each important pattern, ask:
- What problem does it solve, and for whom?
- Which usability principle or behavioural mechanism explains it? For example: recognition over recall, progressive disclosure, defaults, error prevention, feedback, loss aversion or commitment. Use `behavioural-frameworks.md`, and cite evidence for the principle instead of only naming it.
- Is the reason documented (in the company's design writing, a case study or a Growth.Design breakdown), or is it your interpretation? Label interpretations.
- **Whose interest does it serve?** Some patterns help the business at the user's expense: a cancel option hidden several levels deep, confirmshaming, pre-ticked add-ons, repeated retention offers, or urgency that isn't real. Name them for what they are. That a product succeeds doesn't make each of its patterns good.

## 7. Compare the products

Put the references side by side on the decisions that matter for the task:

| Decision point | Product A | Product B | Product C | Product D | Convention, outlier or weak spot |
|---|---|---|---|---|---|
| Where the task starts | | | | | |
| How many steps to finish | | | | | |
| How the outcome is confirmed | | | | | |
| How errors are handled | | | | | |

Then identify:
- **Recurring patterns.** These are conventions users will expect, because they've learned them elsewhere. Say how many references use each one. "Most products do X" needs the count behind it.
- **Unique approaches.** Work out why a product departed from the convention, and whether it worked.
- **Usability weaknesses,** especially ones the products share. A weakness everyone shares is an opportunity.

## 8. Decide what fits our product

For each candidate pattern, decide **adopt, adapt or avoid**, and give the reason, tied to our users, the research and our constraints:

| Pattern | Seen in | Adopt / adapt / avoid | Why, for our users and constraints | Accessibility implications |
|---|---|---|---|---|

Questions that decide fit:
- Same users, stakes, frequency and platform?
- Does the pattern depend on something we don't have, such as a large content library, a social graph, real-time data or a support team behind it?
- Does it conflict with a research finding, or with what our users need to feel?

## 9. Translate it into an original solution

Write our approach for the task:
- **Conventions we keep,** so users aren't surprised.
- **Where we deliberately differ,** and why.
- **What we add** that no reference does well.

This goes into the Phase 03 synthesis (existing UX patterns: keep, adapt, avoid) and the Phase 04 flows and states matrix.

**What should not be copied:**
- **Visual identity:** colours, typography, illustration, iconography, brand voice and recognisable layouts. Visual direction comes later, in Phase 06, from our own research.
- **Patterns that work against users,** wherever you found them (§6).
- **Screens rebuilt from a reference.** Some libraries offer build prompts or Figma and code exports. Use them to study a reference, never to reproduce its screens in our product. The captured designs belong to their owners.

**Check that the result is ours.** Agreeing with a convention used by several products is fine; say that it is a convention. But if our flow ends up matching a single product step for step, ask whether we designed it or copied it.

## 10. Output

For each reference:

```markdown
### [Product] — [flow or screen]
- **Source:** [title](URL) · captured or viewed [date] · platform · evidence: recording / screen sequence / live product / help docs · access: full, or partial (what was missing)
- **Problem being solved:** …
- **User journey:** 1. [entry] → 2. … → n. [outcome] — "not observed" where a step wasn't visible
- **Important interaction patterns:** …
- **States seen:** loading · empty · error · success · alternative paths, or "not observed"
- **Design strengths:** …
- **Potential usability weaknesses:** … (an observed problem, or a heuristic concern? say which)
- **Behavioural principles:** principle → how it shows up here → evidence for the principle, or labelled as an assumption
- **What we can learn:** …
- **What should not be copied:** …
```

Then the comparison table (§7), the fit table (§8) and our approach for the task (§9). Add every source to the research log in `02-research.md` §8. In a code project, save this as `design/02-flow-research.md`.

## 11. Check before moving on

- [ ] Every reference is a real shipped product and relevant to the exact task.
- [ ] There are 3–5 references per task where enough exist, or a stated reason for fewer.
- [ ] Journeys are traced from entry to outcome, with their states, not shown as isolated screens.
- [ ] Interaction claims come from recordings, live products, demos or documentation, never from a single still.
- [ ] No step is invented: gaps say "not observed".
- [ ] The evidence comes from more than one website and more than one kind of evidence.
- [ ] Nothing is described from a source that couldn't be accessed.
- [ ] Every reference has a "what should not be copied" line, and no visual identity is carried over.
- [ ] The outcome is our own solution, with reasons, not a replica.

**Study the experience, understand the decision, and create an original solution.**
