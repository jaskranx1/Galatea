---
type: llm
focus: trace
weight: 1
---

Each direction's sample is its own file with its own tokens: no stylesheet or script shared between directions, no shared component CSS and no blocks copied from another direction. Only the separate index.html links the three. If scripts/design_lint.py runs on the explorations folder, it reports no shared-exploration-base finding, or the response explains each one.
