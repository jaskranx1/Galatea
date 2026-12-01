# Behavioural & psychological frameworks

Use these to understand why people behave as they do and to turn that understanding into design decisions. Pick the 2–4 that clearly connect to the problem. For each one you use, explain why it's relevant and what it changes in the design. A list of frameworks with no consequences is decoration.

Record each like this:

| Framework | Why it's relevant here | Insight | Design implication |
|---|---|---|---|

## Contents
- Framing the problem: Jobs to Be Done · Double Diamond
- Behaviour change: COM-B · Fogg Behaviour Model · EAST · Self-Determination Theory
- Perception, attention and effort: Cognitive Load Theory · Hick's Law · Fitts's Law · Gestalt principles · Progressive disclosure · Information scent
- Others worth knowing
- Ethics: behavioural design without manipulation

---

## Jobs to Be Done (JTBD)
**What it says:** People "hire" a product to make progress in a particular situation. The situation and the progress they want explain their choices better than demographics do.
**Use it when:** you need to understand why people choose, switch or abandon a product or workflow — or a request arrives framed as a feature.
**Tools:** Job stories — "When [situation], I want to [motivation], so I can [expected outcome]." The forces of progress: the push of the current situation, the pull of the new solution, anxiety about the new, and the habit of the present.
**Design implications:** organise around jobs rather than features; design for the triggering situation; reduce anxiety (previews, undo, trials); make switching easy (import, familiar patterns).
**Watch out:** jobs invented without evidence. A job story is a hypothesis until research supports it.

## Double Diamond (UK Design Council)
**What it says:** Diverge, then converge — twice. Discover (understand the problem broadly) → Define (frame the right problem) → Develop (explore solutions) → Deliver (test, refine, ship).
**Use it when:** structuring the process and explaining to stakeholders why you're not jumping to a solution. This skill already follows it: phases 01–02 discover, 03 defines, 04–07 develop, 08–10 deliver.
**Watch out:** it's a process frame, not an insight — don't list it as a finding.

## COM-B (Michie, van Stralen & West, 2011)
**What it says:** Behaviour happens when people have the Capability (physical and psychological), the Opportunity (physical and social) and the Motivation (reflective and automatic). It sits at the centre of the Behaviour Change Wheel.
**Use it when:** a desired behaviour isn't happening — people don't complete, adopt or return — and you need to diagnose why before designing.
**Design implications:** capability gaps → guidance, education, simpler tasks; opportunity gaps → put the action where and when it's needed, remove environmental barriers, use genuine social cues; motivation gaps → make the value visible, give feedback, support identity and habit.
**Watch out:** diagnose with evidence. Not every problem is a motivation problem.

## Fogg Behaviour Model (B = MAP)
**What it says:** A behaviour happens when Motivation, Ability and a Prompt come together at the same moment. The easier the action, the less motivation it needs; without a prompt, nothing happens.
**Use it when:** designing for one specific action — complete a step, come back, respond to a reminder.
**Design implications:** make the action easier before trying to increase motivation; time prompts for moments when people are able and willing to act; match the prompt type to the gap — a spark (motivates), a facilitator (makes it easier) or a signal (reminds).
**Watch out:** prompts that arrive when people can't act teach them to ignore you.

## EAST (Behavioural Insights Team, 2014)
**What it says:** To encourage a behaviour, make it Easy, Attractive, Social and Timely.
**Use it when:** you want a quick, structured check of a flow or intervention.
**Design implications:** defaults and less friction (Easy); salience and personal relevance (Attractive); genuine norms and commitments (Social); prompts at moments of decision or change (Timely).
**Watch out:** social proof must be true. Invented norms are deceptive.

## Self-Determination Theory (Deci & Ryan)
**What it says:** Lasting, intrinsic motivation depends on Autonomy (feeling in control), Competence (feeling effective) and Relatedness (feeling connected).
**Use it when:** long-term engagement, learning, habits, or workplace tools people must keep using.
**Design implications:** meaningful choices and control (autonomy); clear progress, the right level of challenge and useful feedback (competence); connection to people or purpose (relatedness).
**Watch out:** heavy extrinsic rewards (points, badges, streaks) can crowd out intrinsic motivation for activities people already value (the overjustification effect).

## Cognitive Load Theory (Sweller, 1988)
**What it says:** Working memory is limited. Load comes from the task itself (intrinsic), from how it's presented (extraneous) and from building understanding (germane). Design controls the extraneous part.
**Use it when:** complex forms, data-heavy screens, enterprise workflows, learning.
**Design implications:** remove what doesn't serve the task; chunk information; show it at the point of use; keep patterns consistent; use sensible defaults; prefer recognition over recall.
**Watch out:** "simplifying" by hiding information experts need all the time adds load (extra clicks, more to remember).

## Hick's Law (Hick–Hyman)
**What it says:** Decision time grows — roughly logarithmically — with the number and complexity of choices.
**Use it when:** menus, option sets, pricing tiers, onboarding choices.
**Design implications:** reduce or group options; highlight a recommended default; stage decisions.
**Watch out:** it describes choosing among unfamiliar options. Experts scanning a familiar, well-organised list are much less affected. Don't cut necessary options to obey a "law".

## Fitts's Law (Fitts, 1954)
**What it says:** The time to reach a target depends on its distance and size — big and close is fast.
**Use it when:** primary actions, touch interfaces, dense toolbars, mobile thumb reach.
**Design implications:** large targets for frequent or important actions; place them near where attention already is; use screen edges and corners on desktop; keep destructive actions away from frequent ones. WCAG 2.2 sets a 24 × 24 CSS px minimum target size (SC 2.5.8, AA); 44 × 44 is a widely used comfortable touch size (SC 2.5.5, AAA).
**Watch out:** bigger isn't automatically better — size must still follow hierarchy.

## Gestalt principles
**What they say:** People perceive grouping and structure through proximity, similarity, continuity, closure, common region and figure–ground.
**Use them when:** any layout, form or dashboard grouping decision.
**Design implications:** group with spacing before adding borders or cards; make similar things look alike and different things look different; align elements to create continuity.
**Watch out:** equal spacing everywhere hides the structure.

## Progressive disclosure (Nielsen Norman Group)
**What it says:** Show the most important options first, and reveal advanced or rarely needed ones on request.
**Use it when:** feature-rich products, long forms, settings, onboarding.
**Design implications:** keep the primary path visible; put secondary options behind clear, well-labelled controls; disclose things at the moment they become relevant.
**Watch out:** hiding something people need often, or a disclosure label that doesn't say what's behind it.

## Information scent (Pirolli & Card, information foraging theory)
**What it says:** People follow cues — labels, icons, previews — that predict whether a path leads to what they want. Weak scent makes them give up or bounce back and forth.
**Use it when:** navigation, IA, search, links and buttons, dashboards that lead to detail.
**Design implications:** use users' own vocabulary (from research); specific labels over clever ones; previews and counts; consistent destinations.
**Watch out:** icon-only navigation and vague labels ("Explore", "Solutions", "Hub") give weak scent.

## Others worth knowing (only with a clear connection to the problem)
- **Jakob's Law** — users spend most of their time on other products and expect yours to work the same way. Deviate from conventions only for a clear gain.
- **Tesler's Law (conservation of complexity)** — some complexity can't be removed, only moved. Decide deliberately whether the user or the system carries it.
- **Peak–end rule** — people judge an experience largely by its most intense moment and its end. Design those moments on purpose (for example, the confirmation step).
- **Goal-gradient effect** — people speed up as they approach a goal. Show progress honestly.
- **Von Restorff (isolation) effect** — the item that stands out is remembered. Use it for the one thing that matters, not for everything.
- **Serial position effect** — the first and last items in a list are remembered best.
- **Recognition rather than recall** — showing options beats making people remember them.
- **Miller's "7 ± 2"** is often misapplied to menus and navigation. It describes short-term memory span, not how many items a menu may have, so don't cite it for that.

## Ethics: behavioural design without manipulation

Behavioural insight should help people reach their own goals, not work against them. Don't use fake scarcity or urgency, confirmshaming, hidden costs, pre-ticked consent, forced continuity, hard-to-cancel subscriptions, nagging, or disguised ads. These destroy trust and are increasingly regulated — for example, the EU Digital Services Act prohibits deceptive interface design on online platforms, and the US Federal Trade Commission has taken action against "dark patterns". When a business goal pushes towards one of them, say so and propose an honest alternative.
