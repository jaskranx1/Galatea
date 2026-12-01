# Visual direction — Expense approvals

Status: **Approved at Gate 2** — 28 Nov 2026, by the Head of Finance Operations. The icon set is delegated to the designer (see Icons).

## Personality
Calm, precise, trustworthy — not playful, not flashy. Managers should feel they can decide quickly and safely.

## Colour tokens (light mode only for v1)
| Token | Value | Use |
|---|---|---|
| --color-bg | #F7F6F3 | Page background |
| --color-surface | #FFFFFF | Tables, panels |
| --color-surface-sunken | #EFEDE8 | Table header, receipt backdrop |
| --color-text | #1D232B | Primary text |
| --color-text-muted | #59616B | Secondary text, metadata |
| --color-border | #D9D6CF | Dividers, panel edges, text input outlines |
| --color-primary | #1E5B4F | Primary buttons, links, selected states |
| --color-primary-hover | #174A40 | Hover and pressed |
| --color-on-primary | #FFFFFF | Text on primary |
| --color-warning-text | #7A4B00 | Policy flag text |
| --color-warning-bg | #FFF3DC | Policy flag background |
| --color-danger-text | #A3271F | Reject, errors |
| --color-danger-bg | #FDECEA | Error backgrounds |
| --color-success-text | #1E5B4F | Approved status |
| --color-success-bg | #E6F2EE | Approved background |
| --color-focus | #1E5B4F | 2px focus outline with 2px offset |

## Typography
- IBM Plex Sans (SIL Open Font License) for all UI text; IBM Plex Mono for claim IDs.
- Amounts use tabular figures (`font-variant-numeric: tabular-nums`).
- Scale (px): 12 / 14 / 16 / 20 / 24 / 32. Body 16, table cells 14, page title 24.
- Line height 1.5 for body, 1.25 for headings. Weights 400, 500, 600.

## Spacing, radius, elevation, motion
- Spacing scale: 4, 8, 12, 16, 24, 32, 48.
- Radius: 4px for controls and badges; 8px for panels. No pill buttons.
- Elevation: none on panels (use borders); one shadow for menus, dialogs and toasts: `0 8px 24px rgba(29, 35, 43, 0.12)`.
- Motion: 150ms ease-out for state changes; no motion when `prefers-reduced-motion: reduce`.

## Icons
Not chosen yet — the team is happy for the designer to choose. Constraints: outline style, about 1.5px stroke, 20px default size, one family only, not Lucide or Phosphor, and the licence must allow commercial use.

## Components
No component library: native HTML and CSS. Tables use real `<table>` markup. Status is shown with an icon and text, never colour alone.

## Principles
1. **Decisions first** — the claim's status and what needs attention lead every view.
2. **Quiet until it matters** — neutral interface; colour reserved for status and the primary action.
3. **Numbers you can trust** — tabular, right-aligned amounts with currency.
