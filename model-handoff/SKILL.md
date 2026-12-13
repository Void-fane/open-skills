---
name: model-handoff
description: Lossless handover between AI models or conversations. Use when switching models (GPT/Claude/Gemini/local), starting a new conversation on a long project, or resuming work another model advanced unseen. Produces a handover pack that separates decided, done, claimed and unverified, so the next model does not sit crooked or redo settled work.
---

# Model Handoff — 无损交接

作者以及个人助手小光共同编写。

## Why

A new conversation does not recover the old one's feeling, even with a complete prompt. What it can recover is the frame: what was decided, what is verified, what is only claimed, and where the work actually stopped. Most handover failures are not missing information — they are mixing these four states together.

## The four states (never merge them)

1. **Decided** — user settled it. Do not reopen, do not re-ask, do not "suggest reconsidering".
2. **Done & verified** — evidence seen: file exists, test passed, quota page shows the number. Cite the evidence.
3. **Claimed, unverified** — someone said it is fixed/done, but nobody checked. Label it as claimed. Never upgrade it to done.
4. **Open / unknown** — not started, not decided, or status unknown because work advanced out of sight. Ask status before concluding it is undone.

## Handover pack structure

Write one file, in this order:

1. **Frame** — what this project is, in the user's own terms; what it is not. Core definitions that must not drift (names, boundaries, red lines).
2. **Order of work** — the agreed sequence and why; what must happen before what.
3. **Decided list** — each decision with date and who decided it.
4. **Verified state** — artifacts, versions, numbers, with evidence pointers (paths, links, screenshots described).
5. **Claimed-unverified list** — exactly what to check first, and how to check it.
6. **Breakpoint** — where work stopped, the very next action, and what "done" looks like for that step.
7. **Red lines** — what the next model must never do (accounts, money, irreversible actions, topics stopped).
8. **Paste-ready opening** — a short block the user can paste into the new model: read this pack, verify the claimed list against the newest artifact, report discrepancies before writing anything.

## Rules for the receiving model

- Read the whole pack before acting. Restate frame, order and scope briefly; confirm before large work.
- Verify claimed items against the newest real artifact, not against summaries.
- Numbers (prices, quotas, counts, dates) must be re-checked at the source before use.
- A correction from the user is permanent: update the pack, do not make them repeat it.
- Keep authorship and attribution as written; do not rename the project or its parts.

## Rules for the sending model

- Do not present plans as achievements, or distillation/design as implementation.
- Do not hide failures, stopped work, or tool boundaries; the next model needs them most.
- Prefer one complete file over scattered notes. Long is fine; vague is not.
