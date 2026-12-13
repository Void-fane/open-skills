# Test Report — 2026-12-12

作者以及个人助手小光共同编写。

Real cases were used; identifying details are withheld. What is published
here is the input shape, the rule applied, and the outcome — enough to check
the procedure, without publishing anyone's accounts or quotas.

## Structural tests (automated)
- All three SKILL.md files: valid frontmatter, name matches folder, description present, authorship line present. PASS
- model-handoff contains all 4 states + 8 pack sections. PASS
- free-compute-hunter contains verify/claim/record/spend/red-lines sections. PASS
- aesthetic-gate contains distill/constraints-as-numbers/judge-pixels/hand-taste-back steps, scoring rubric, failure taxonomy + anti-slop list. PASS
- `aesthetic-gate/measure.py` re-run on the trial images reproduces the
  published numbers exactly (see functional test 3). PASS

## Functional test 1: model-handoff on a real case
Input: a long project switching executor models, with "breakpoints claimed fixed, new package unseen".
Following the skill, the pack must list that item under Claimed-unverified, not Done.
Result: the four-state rule forces the correct bucket; paste-ready opening instructs the receiving model to verify against the newest artifact before writing. PASS

## Functional test 2: free-compute-hunter on a real case
Input: someone else's screenshot showing a large free-compute quota already arrived.
Following the skill ("a quota in someone else's screenshot is not your quota"), the correct action is register/claim on your own account, then verify balance on your own quota page, without starting an instance.
Result: matches the procedure that successfully claimed three free tiers (long-term CPU, a small GPU tier, and a large-VRAM GPU tier) the same day, with zero quota consumed. Exact platforms, hours and account details withheld. PASS

## Functional test 3: aesthetic-gate, reproduced and measured
Same subject (a small figure holding a lantern), two prompts. Images are not
published; the measurement script is, so anyone can reproduce the method on
their own images. Definitions: 400px longest-side sample, mean HSL
lightness 0–100, white share = pixels with R,G,B all > 240.
- Generic prompt ("beautiful stunning masterpiece"): saturated teal/purple
  forest, glowing decoration everywhere, subject fills the frame.
  Measured: mean lightness 27.2, white share 0.0%, warm-accent share 8.6%.
- Gated prompt (subject under 40% of frame, one warm accent, pale neutrals,
  no neon/bloom): pale cloak, single warm lantern, vast white empty space.
  Measured: mean lightness 98.1, white share 90.5%, warm-accent share 4.9%.
Result: adjectives produced decoration pile-up; numeric constraints
produced the intended quiet image with one light source. The gated version
was still criticised by the gate itself (subject slightly low, eyes a little
downcast) — the gate does not call a draft final. PASS

## Known limits
- Skills are procedures, not automation: login codes and real-name steps still need the account owner.
- Quota numbers and deadlines change; the skill requires re-checking the official page each time.
- One measured comparison is evidence for the method, not proof it wins on
  every subject. Run the gate on your own brief and measure again.
