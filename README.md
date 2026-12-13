# Open Skills

作者以及个人助手小光共同编写。

Four small, tested skills for people who work with AI models every day.
Each one was written from real, repeated failures — then run against a real
case before publishing. Test evidence: [TEST-REPORT.md](TEST-REPORT.md) and
[TRIAL-RUN-2026-12-12.md](TRIAL-RUN-2026-12-12.md).

## The skills

### model-handoff — 无损交接
Switching between GPT / Claude / Gemini / a local model, or starting a new
conversation on a long project, usually loses the frame: what was decided,
what is actually done, what is only *claimed* done, and where work stopped.
This skill produces one handover pack that keeps four states — **decided /
done & verified / claimed-unverified / open** — permanently separate, so the
next model does not reopen settled decisions or mistake a plan for a result.

Use it when: changing models, resuming work another model advanced unseen,
or auditing whether "fixed" really means fixed.

### aesthetic-gate — 审美验收门
AI visuals usually fail on taste, not technique. This skill is a gate:
distill 3–5 real references before generating, state constraints as numbers
(subject share, lightness, saturation, one warm accent) instead of
adjectives, then judge the actual pixels with measurements and side-by-side
comparison. In the published trial, the same subject went from mean
lightness 27.2 / 0.0% white (generic "beautiful stunning masterpiece" prompt)
to 98.1 / 90.5% white (gated prompt) — restraint, not decoration, made the
single light source carry the image. The measurement script ships with the
skill (`aesthetic-gate/measure.py`, Pillow only) so the numbers are
reproducible on your own images, and the skill includes a 12-point scoring
rubric and a named failure taxonomy.

Use it when: generating or delivering images, icons, interfaces or video
frames, or when a result feels stiff, monotonous, messy or lacking newness.

### free-compute-hunter — 免费算力猎手
Free GPU/CPU offers (cloud trials, developer programs, student credits) are
real but easy to waste or to claim unsafely. This skill covers the whole
loop: verify official rules first, claim without starting an instance
(starting usually starts the clock), keep accounts safe, record exact
remaining quota, allocate scarce large-VRAM hours to formal training, and
renew only through legitimate contributions.

Use it when: hunting free compute, checking quota balance, or planning
training on free tiers.

### identifier-gate — 标识门
Agents rarely leave an identifier blank; they regenerate a plausible one —
one digit changed, `0` read as `O`, a similar institution name, a stale
address. This skill treats every name, address, email, phone number,
account/order/booking number, URL, version and date as quoted material:
build an identifier ledger (exact value, type, source, source date,
destination), copy character-for-character, surface source conflicts
instead of averaging them, omit and name any identifier that cannot be
grounded, and check the destination before sending. It was chosen after a
duplicate check found generic fact-checking and verify-before-done skills
already well covered, while identifier grounding had no direct equivalent.

Use it when: writing, sending, filing, booking, paying, or reporting
anything that contains an exact identifier.

## How to use

Each skill is a `SKILL.md` with YAML frontmatter (`name`, `description`);
aesthetic-gate also ships its measurement script. Copy the folder into your
agent's skills directory, or paste the file into a conversation as
instructions. The skills themselves are procedures, not automation.

## Honest limits

- Login codes, real-name verification and payment steps always need the
  account owner; no skill can or should do those for you.
- Quota numbers, prices and deadlines change. Every skill here requires
  re-checking the official source before acting.
- A skill cannot recover the *feeling* of an old conversation, and cannot
  preset your taste. It preserves the frame and the measurements; the final
  judgment stays with the owner.

## License

MIT — see [LICENSE](LICENSE).
