---
name: aesthetic-gate
description: A strict aesthetic gate for AI-generated visuals. Use before generating or delivering any image, icon, interface, poster or video frame, and when a result feels stiff, monotonous, messy or lacking newness. Distill real references first, generate with measurable constraints, then judge with numbers and side-by-side comparison — never praise from the prompt alone.
---

# Aesthetic Gate — 审美验收门

作者以及个人助手小光共同编写。

## Core claim

AI visuals fail on taste, not technique. Models default to *more*: more
saturation, more decoration, more glow, more detail everywhere. Striking
work usually comes from the opposite move — one clear idea, one light logic,
and everything else deliberately left out.

The gate has three parts, in order:

1. **Distill** real references before generating.
2. **Constrain** with numbers, not adjectives.
3. **Judge** the actual pixels, with measurements and comparison.

Skipping part 1 produces generic work. Skipping part 3 produces self-praise.

## Step 0: State the one idea

Before anything, write one sentence: what should a viewer feel or notice in
the first two seconds, and what is the single focal element that carries it?
If you cannot name one focal element, the brief is not ready — generating
will fill the vacuum with decoration.

Also fix the non-negotiables up front: settled requirements from the owner
(subject, palette family, what must never appear). These are constraints,
not suggestions to renegotiate mid-generation.

## Step 1: Distill references first

When a design is rejected as stiff / monotonous / messy / no newness, do not
guess-iterate. Find 3–5 real, high-quality examples of the same kind
(illustration, icon, poster, interface, film frame) and fill in one row each:

| Reference | Focal element | Light source & direction | Palette (hue / lightness / saturation) | Empty-space share | Line & material | What is left out |
|---|---|---|---|---|---|---|

Then write the distillation in plain words: the 3–5 moves the references
share, and the 2–3 moves that make the best one better than the rest.
Rebuild from that distillation. References are evidence about what works;
they are not a style to copy pixel-for-pixel, and never reproduce a living
artist's signature work as your own.

## Step 2: Constraints as numbers

Adjectives have no scale. "Beautiful, stunning, masterpiece" tells a model
nothing it can obey. Convert taste into measurable bounds before generating.
Defaults below are starting points for quiet, pale work — replace them with
the numbers your own distillation produced:

- **Lightness**: main neutral field HSL lightness 75–92 for pale work;
  state the target mean lightness of the whole frame, not just "bright".
- **Saturation**: neutrals under 15 (HSL, 0–100). Saturated colour is a
  budget: spend it on the focal element only.
- **One warm accent** (or one accent of any kind) only; everything else
  neutral or in one cool family. No neon, no fluorescent, no strong bloom.
- **Empty space is composition**: subject occupies under 40% of frame area
  unless the brief says otherwise. State where the empty space sits.
- **Contrast hierarchy**: highest contrast (light/dark, warm/cool, sharp/
  soft) belongs to the focal element; every other element steps down.
- **No fake nature**: no perfect symmetry, no regular geometry standing in
  for organic things (discs for suns, triangles for mountains, concentric
  rings for ripples) unless the style is deliberately geometric.
- **Volume over flatness**: side view before top view; real curl, depth and
  occlusion where the subject has them.
- **Material honesty**: hand-made over clean vector when warmth matters —
  paper grain, ink bleed, irregular line. Clean vector when precision is
  the point. Pick one; do not average them.

Write the constraints into the prompt as bounds ("subject under 40% of
frame, background plain white, single warm light source, no other saturated
colour"), not as praise words.

### Prompt scaffold

```
[Subject, one focal element] + [pose/action, silhouette readable]
+ [light: one source, direction, warm/cool]
+ [palette bounds: neutrals, lightness range, the one accent]
+ [composition: subject share, empty space placement, viewpoint]
+ [material/line: cel, ink, grain, flat vector…]
+ [exclusions: no neon, no bloom, no extra characters/props/text]
```

## Step 3: Generate once, completely

State every settled requirement in one pass from the original reference.
Never chain-edit a drifted result — each edit compounds the drift. Rebuild
from the base with all requirements at once. When the owner names one
attribute to change, change only that attribute and say explicitly what
stayed unchanged.

Generate a small set (2–4) against the *same* constraints, not one image
against shifting prompts; otherwise you cannot tell whether the constraint
or the luck did the work.

## Step 4: Judge the pixels, with numbers

1. **Look at the actual image.** Never praise from the prompt. If you cannot
   view it, say so and do not grade it.
2. **Measure.** Use `measure.py` in this folder (Pillow, no other deps):

   ```
   python3 measure.py image1.png image2.png
   ```

   It reports, on a 400px longest-side sample: mean HSL lightness (0–100),
   mean saturation, white share (pixels with R,G,B all > 240), near-black
   share (all < 15), and warm-accent share (saturated warm-hue pixels).
   Compare against the bounds you set in Step 2 — a number outside its
   bound is a fail with a name, not a matter of opinion.
3. **Thumbnail test.** Shrink to ~64px. The focal element must still read,
   and the eye must land on it first. If everything reads equally, there is
   no hierarchy.
4. **Squint / greyscale test.** Remove colour. Light logic and value
   hierarchy must still hold; if the image collapses, colour was hiding
   weak structure.
5. **Side-by-side** against the distilled references. Name each gap plainly
   with its concrete fix ("accent appears in three places, brief allows
   one — remove two"), not "could be better".
6. **Motion test** (video/animation): recognisable when still, alive when
   moving. Check first, middle and last frames, and verify the delivered
   file actually moves before calling it done. Life comes from motion,
   atmosphere and light, not exact geometry.

### Scoring rubric

Score each 0–2 (0 = fails, 1 = partial, 2 = holds). Deliver only at 9+/12
with no zero on rows 1–3; otherwise name the failing rows and rebuild.

| # | Criterion | What 2 looks like |
|---|---|---|
| 1 | One idea | Focal element named in Step 0 is unmistakably first |
| 2 | Light logic | One source, consistent direction, shadows agree |
| 3 | Constraint compliance | Measured numbers inside Step 2 bounds |
| 4 | Empty space | Deliberate, placed, not leftover |
| 5 | Hierarchy | Contrast steps down away from the focal element |
| 6 | Material & line | One coherent hand; no mixed rendering styles |

A draft is never called final, and a failing image is never delivered as
good with adjectives. Say what failed, in numbers where possible.

## Step 5: Hand taste back

A gate is a scaffold, not a preset. The owner's eye is the final judge.
Record their corrections as permanent rules for this project, and never
preset their aesthetic for them: the gate enforces *their* stated bounds
and catches measurable drift; it does not decide what they should like.
When the owner rejects work the gate passed, the gate's bounds were wrong —
update the bounds, do not argue with the eye.

## Failure taxonomy (name it, then fix the named thing)

- **Decoration pile-up** — glow, particles, wings, mushrooms everywhere.
  Fix: cut to one accent, raise empty-space share, re-measure saturation.
- **Default palette** — purple-blue gradient, teal-and-orange. Fix: palette
  bounds from distillation, neutrals first.
- **Everything sharp** — detail at full strength across the frame. Fix:
  contrast/detail hierarchy, soften or empty the periphery.
- **Symmetry stand-in** — mirrored, centred, geometric nature. Fix: offset
  composition, irregular silhouette, side viewpoint.
- **Light without source** — highlights and bloom from nowhere. Fix: name
  the one source in the prompt; delete secondary glows.
- **Drift by editing** — each fix breaks a settled requirement. Fix:
  rebuild from base, all requirements in one pass (Step 3).
- **Text as ornament** — fake lettering as decoration. Fix: no text, or
  real text set deliberately.

## Anti-slop list

Neon gradients, purple-blue default palettes, perfect symmetry, floating
3D blobs, over-sharpened detail everywhere, decoration without a light
source, text as ornament, "beautiful, stunning, masterpiece" in prompts
instead of constraints.
