# Experience blueprint — Expense approvals (Kestrel Freight finance tool)

Status: **Approved at Gate 1** — 24 Nov 2026, by the Head of Finance Operations and the Engineering Lead.
Depth: Full. The research report and competitor benchmark were reviewed at Gate 1 (not attached here).

## Problem statement (approved)
- **User:** Team managers at Kestrel Freight (about 25 people) who approve their team's expense claims.
- **Need:** Approve compliant claims quickly and catch the claims that break policy.
- **Problem:** The current tool shows a flat list of claims with no policy context. Checking a claim means opening the receipt PDF and the policy wiki side by side, so managers either approve everything in one go or let claims pile up.
- **Impact:** Q3 audit (client data): 6% of approved claims broke policy; the median time from submission to approval was 6 days; late reimbursement is the second most common complaint in the staff survey.
- **Opportunity:** Put the policy check next to each claim, let managers bulk-approve what's clean, and focus their attention on the few claims that need a decision.

## Users and context (confirmed with the client)
- **Approving managers (primary):** 5–40 claims a week each; mostly on a 1440px laptop during a weekly review slot; sometimes on a phone between site visits. Not finance experts.
- **Finance operations (secondary, out of scope for these screens):** audit and reimbursement.

## Key tasks and success criteria
| Task | Success criteria |
|---|---|
| T1 Clear compliant claims | A manager can approve 20 claims with no policy flags in under 2 minutes |
| T2 Decide on flagged claims | The policy issue is understandable without opening the policy wiki; every rejection has a reason |
| T3 Find a specific claim | Find a claim by employee or merchant in under 15 seconds |

Rule: flagged claims can never be bulk-approved; they must be opened individually.

## User flow
```mermaid
flowchart TD
  A([Entry: weekly email or nav item 'Approvals']) --> B[Approvals queue]
  B --> C{Any claims in 'Needs attention'?}
  C -- Yes --> D[Open a flagged claim]
  D --> E[Expense detail: receipt and policy check]
  E --> F{Decision}
  F -- Approve --> G[Approved, move to the next claim]
  F -- Reject --> H[Choose a reason, optional note] --> I[Rejected, move to the next claim]
  F -- Ask a question --> J[Comment sent, claim stays pending] --> B
  C -- No --> K[Select claims in 'Ready to approve']
  K --> L[Approve selected]
  L --> M{All succeeded?}
  M -- Yes --> N([Queue empty: all caught up])
  M -- Some failed --> O[Show which failed, retry] --> L
  G --> B
  I --> B
```

## Information architecture
- Lives inside the existing finance tool. Left navigation item: **Approvals** with a count.
- Approvals queue → Expense detail (one URL per claim; Back returns to the queue with filters kept).

## Screen inventory
| Screen | Purpose | Important information | Main action | Secondary actions |
|---|---|---|---|---|
| Approvals queue | See what's waiting and clear it | How many need attention; claims grouped into "Needs attention" and "Ready to approve"; employee, merchant, category, date, amount, policy status | Open a claim; Approve selected (Ready group only) | Filter (All, Needs attention, Over $500), search by employee or merchant, sort by date or amount |
| Expense detail | Decide on one claim | Receipt; amount, merchant, date, category, employee, cost centre; policy check in plain language; employee's note; history | Approve | Reject (reason required), Ask a question, Previous/next claim, Back to queue |

## Screen structure

### Approvals queue
Content hierarchy: (1) "N need your attention" summary, (2) the Needs attention group, (3) the Ready to approve group with select-all and "Approve selected (N)", (4) filters and search.
Each row: employee name, merchant, category, date (e.g., 18 Nov), amount (right-aligned, tabular figures, USD) and policy status. Flagged rows state the reason in text (e.g., "Over meal limit by $18.40") with a warning icon.

### Expense detail
Desktop: two columns — receipt image on the left (click to zoom); facts, policy check panel, employee note, history and actions on the right.
Policy check examples: "Meals: $93.40 is $18.40 over the $75 per-person limit"; "No receipt attached — receipts are required above $25"; "Dated on a weekend — check this was business travel".
Keyboard shortcuts (desktop): A approve, R reject, J/K next/previous claim, Esc back to the queue.

## States
| Element | Loading | Empty | Error | Success | Other |
|---|---|---|---|---|---|
| Queue | 5 skeleton rows | "No claims waiting for you. Last cleared on [date]." | "Couldn't load claims." with Retry; filters kept | — | Filter with no results: "No claims match 'Over $500'." with Clear filter |
| Approve selected | Button shows "Approving 12…" | — | Partial failure: "10 approved, 2 failed", failed rows highlighted, Retry | "12 claims approved" toast with Undo for 10 seconds | Disabled when nothing is selected, with a hint |
| Expense detail | Skeleton | — | Action failed: message and Retry; the decision isn't lost | "Approved", then move to the next claim | Missing receipt; already decided by someone else (conflict message); can't approve your own claim |
| Receipt | Placeholder | "No receipt attached" | "Receipt couldn't be loaded" with a link to the original | — | — |

## Responsive behaviour
- Up to 640px: the queue becomes a list with employee, merchant, amount and flag; bulk approve through a "Select" mode; the detail screen is full-screen with a sticky bottom action bar (Approve / Reject / More); the receipt is collapsed behind "View receipt".
- 641–1024px: the queue drops the category column; the detail screen stacks the receipt above the facts.
- 1025px and up: as described above.

## Accessibility requirements
WCAG 2.2 AA. Every action is keyboard-accessible; status changes are announced; flags are never shown by colour alone.

## Data for the prototype
Use realistic, clearly labelled illustrative claims: 14 pending (4 flagged), USD, amounts from $6.50 to $4,812.00, some long merchant names (e.g., "Marriott Courtyard Chicago Downtown/Magnificent Mile"). Categories: Meals, Travel, Lodging, Fuel, Equipment, Software, Client entertainment.

## Open questions
- Undo window for approvals: 10 seconds assumed (to confirm with Finance Ops).
