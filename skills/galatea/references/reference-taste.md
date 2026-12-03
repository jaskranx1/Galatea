# Reference and taste

**Use it when** you build the reference board in Phase 06 (`06-visual-direction.md` §6.1, "Visual references"), whenever the user shares images or names products they like, and after every Gate 2, to update `taste.md`.

Without references, a model designs the average of everything it has seen. This file turns the user's taste and a few chosen references into rules and tokens. It owns the reference board and the taste profile's rules; `current-craft.md` owns the benchmark products.

## Contents
1. Start from the user's taste
2. Where to look
3. The taste filter
4. Extract one quality per reference
5. Translate each quality into a rule or token
6. Three references per direction
7. Learn from the user's picks
8. Mistakes to avoid
9. Output: the reference board

## 1. Start from the user's taste

Read these first:
1. `taste.md` in this folder, and `design/taste.md` if the project keeps one. Its Patterns are constraints: apply each one unless the research gives a reason not to, and say which patterns shaped each direction.
2. `benchmarks/notes.md` and the images it names.
3. Anything the user has shared: screenshots, links, products they named, comments at Gate 1.

If all of these are empty, ask once, in one message, before searching: "Name two or three products, objects or places whose look you like, and one you don't, and say why. If you'd rather skip this, I'll start from the benchmark products." Record the answer in `taste.md` (Likes, Dislikes).

The user's taste outranks yours. Research outranks both on usability and access: where a look they like would hurt their users, show the conflict (`06-visual-direction.md` §6.4) and let them decide.

## 2. Where to look

| Share of the board | Source | Examples |
|---|---|---|
| At least half | Outside UI: current objects, packaging, architecture and interiors, signage and wayfinding, print, broadcast and sports graphics, fashion, tools and hardware | A station sign's line colours; a skincare bottle's single small type size; a camera's control labels; a stadium scoreboard |
| At most a quarter | The product's own category | The competitors from Phase 02 |
| The rest | Other software | The benchmark products (`current-craft.md` §2); a music app's long lists for a CRM table |

**Strong sources:** shipped products you can open, or their screens at real density in Pixlpin, or Mobbin or Refero through the user's connector (`02-product-flow-research.md` §4); the user's images (`benchmarks/`); photographs of real objects and places; [Fonts In Use](https://fontsinuse.com/) for type in real work; boards curated by people, such as [Are.na](https://www.are.na/) and [Cosmos](https://www.cosmos.so/); public design systems, for behaviour.

**Weak sources:** Dribbble, Behance, [Awwwards](https://www.awwwards.com/), [Godly](https://godly.website/) and other galleries ranked by popularity. They reward the still image and converge on the same few looks: the average you're trying to leave. Take one craft detail from them at most, never a direction's main reference, and never a concept with no real use behind it.

The evidence rules apply: analyse only what you saw (a page you rendered, an image you viewed, a design system's documentation), and record the source and the date you saw it. If you could only read text about a product, use only what the text documents; never describe a look from memory. Note anything behind a login.

## 3. The taste filter

Keep a reference only if it passes all seven:

| # | Test | Passes when |
|---|---|---|
| T1 | Intent | You can name the reason for the element you'd take from it |
| T2 | Restraint | One or two things compete for attention; the rest is quiet |
| T3 | Craft | At full size, edges align, spacing has a visible rhythm, type has a clear scale, and nothing looks accidental |
| T4 | Distinctiveness | With the logo covered, you can still tell it from its competitors |
| T5 | Fit | The quality you'd take suits this product's surface mode, users and density |
| T6 | Age | Made or redesigned in the last three years, or timeless for a reason you can state; it passes the date lens (VDI §12) |
| T7 | Usability | It works in use, not only in a still: text readable, controls findable, states visible |

## 4. Extract one quality per reference

A reference supplies one quality, not a look. Name it with a property, specifically enough to measure:

| Property | A quality, stated well |
|---|---|
| Type | "Display set tight, about −0.02em, with a big jump down to small body text" |
| Space | "Groups separated by twice the space inside them; no rules" |
| Colour | "Neutrals carry everything; one signal colour appears only for live state" |
| Surface | "Panels separated by one lightness step, no borders" |
| Shape | "Corners grow with the object; small controls almost square" |
| Composition | "One huge number top left; everything else small, on its baseline" |
| Motion | "Panels arrive fast and settle without bounce" |
| Detail | "Every label sits on the baseline of its value" |
| Voice | "Labels are nouns; buttons say the outcome; no adjectives" |

"Clean", "premium", "modern" and "bold" are not qualities: they describe everything.

## 5. Translate each quality into a rule or token

Every quality becomes something you can build and check: a value, a rule or a test. If it can't, it's a mood: drop it.

| Reference | Quality | Rule or token |
|---|---|---|
| A stadium scoreboard | One number that matters per line, set huge | The key figure 40 px with tabular figures, its label 12 px; nothing else above 16 px |
| A pharmacy label | One small size; hierarchy by weight alone | Body and labels 13 px; hierarchy only by weight (400, 600) and position |
| A transit map | Colour only codes lines | Accent at most 5% of the view; one hue per status; no decorative colour |

The rules and tokens feed the direction's token sets (VDI §13) and principles (`06-visual-direction.md` §6.2 F).

## 6. Three references per direction

Each direction gets exactly three, one per role:
- **Structure:** composition, layout and density.
- **Voice:** type and the tone of the words.
- **Material:** colour, surface, light and texture.

Never share a reference between directions: shared references pull them together. In the comparison loop (`implementation-workflow.md` step 5), compare each sample with its structure reference.

## 7. Learn from the user's picks

After every Gate 2 (`06-visual-direction.md` §6.8), update the profile you read before moving on: the project's `design/taste.md` when it keeps one, otherwise `taste.md` in this folder.
- **Picks:** the direction they chose and their words for why, quoted and dated.
- **Rejects:** each direction they turned down, with their words.
- **No reason given:** record it as "no reason given". Never write a reason for them.
- **Patterns:** only when the same reason appears a second time, in Picks, Rejects, Likes or Dislikes, in this project or another. Cite both entries. One comment is a preference, not a pattern.
- **Taste corrections** that aren't about this product (DDI §9), such as "too much padding, always", go into Dislikes in their words.

Tell the user in one line what you recorded, so they can correct it.

## 8. Mistakes to avoid

| Mistake | Instead |
|---|---|
| A mood board of screenshots with no named qualities | One quality per reference, translated into a rule (§4–5) |
| Copying a reference's identity: its colour, type and layout together | One quality from each |
| Every reference from the category or from popularity-ranked galleries | Half from outside UI, a quarter at most from the category (§2) |
| One comment turned into a pattern | The same reason twice, in their words, or no pattern (§7) |
| A taste pattern overridden silently | Apply it, or say why the research outranks it |

## 9. Output: the reference board

In the visual direction document (`design/06-visual-direction.md` in a code project):

| Direction | Role | Reference: what, source, date seen | Kind: outside UI, other software or category | T1–T7 | The one quality | Rule or token | What not to take |
|---|---|---|---|---|---|---|---|

Under it, the share check (outside UI at least half; category at most a quarter) and the taste patterns each direction applies.
