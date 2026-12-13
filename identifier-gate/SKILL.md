---
name: identifier-gate
description: Identifier grounding gate for AI agents. Use before writing, sending, filing, booking, paying, or reporting anything that contains a name, address, email, phone number, account/order/booking/case number, URL, version, date, or other exact identifier. Copy identifiers character-for-character from a named source, detect look-alike substitutions and source conflicts, omit or flag identifiers that cannot be grounded, and never invent a plausible-looking replacement.
---

# Identifier Gate — 标识门

作者以及个人助手小光共同编写。

## Why

The most dangerous identifier error is not an obvious blank. It is a
plausible-looking replacement: one digit changed in an order number, a
similar institution name, `0` read as `O`, a hyphen turned into an
underscore, last year's version copied into this year's form. The sentence
still reads smoothly, so nobody notices — until money, mail, a booking, or
a record goes to the wrong place.

This gate treats every identifier as quoted material, not as prose the
model may regenerate from memory.

## What counts as an identifier

- Person, organisation, product, model, place, and file names
- Postal addresses, email addresses, phone numbers, URLs and handles
- Account, order, booking, case, ticket, invoice, and reference numbers
- Dates, times, time zones, version numbers, amounts tied to a record
- Any string whose exact characters decide where something goes or which
  record it matches

If changing one character could change the destination, the record, or the
meaning, it goes through the gate.

## The gate (run before the identifier leaves your draft)

### 1. Build an identifier ledger

List every identifier the output will contain, one row each:

| Identifier (exact) | Type | Source | Source date | Destination / use |
|---|---|---|---|---|

A source means a specific place you can point to: the user's message, a
file you read, a tool result, an official page, a receipt. "I remember it"
and "it is usually written this way" are not sources.

### 2. Copy, never regenerate

- Copy each identifier character-for-character from its source. Do not
  retype it from memory, autocomplete it, translate it, or "tidy" it.
- Preserve case, hyphens, underscores, dots, spaces, leading zeros, and
  country/area codes exactly as sourced.
- Normalise only when the destination format explicitly requires it
  (for example, removing spaces from a phone field). Record the
  normalisation in the ledger; if normalisation could merge two different
  identifiers, stop and ask.
- Check confusables one by one before sending: `0/O`, `1/l/I`, `5/S`,
  `8/B`, `rn/m`, full-width vs half-width characters, and similar names
  that differ by one word.
- Identifiers read from a screenshot, photo, OCR, or voice transcription
  are weaker sources: zoom in or re-read the original, check every
  confusable character, and prefer a text source (receipt, confirmation
  email, account page) before sending anything irreversible.

### 3. Resolve conflicts, do not average them

- If two sources disagree (old address vs new address, two spellings of a
  name, a summary vs the original record), the newer primary source wins
  only when its date and authority are clear. Otherwise surface both,
  with dates, and ask — or omit the identifier and say what is missing.
- A summary, screenshot caption, search snippet, or another model's
  report is weaker than the original record. Re-read the original before
  using its identifiers.
- Similar is not same. Two organisations, products, or people with
  near-identical names are different identifiers until a source proves
  they are one.

### 4. Missing means missing

- If an identifier cannot be grounded in a source in front of you, leave
  it out and name the gap: "order number not in the receipt provided".
  Never fill the gap with a plausible value, a placeholder that looks
  real, or a value from a different record.
- A clearly marked placeholder (`<ORDER_NUMBER>`) is allowed in a draft
  template. It must never survive into a sent message, form, or payment.

### 5. Check the destination before sending

- Confirm the destination belongs to the intended recipient or record
  before any identifier is sent to it. A familiar-looking name, logo, or
  domain is not proof.
- An identifier embedded in a URL, query string, or file path is sent the
  moment the link is fetched or shared. Treat constructing such a URL as
  sending, and gate it the same way.
- Send only the identifiers the task needs. Do not attach account
  numbers, addresses, or IDs "for context" to parties who do not need
  them.

### 6. Report without leaking

- In reports and logs, mask sensitive identifiers (show at most the last
  few characters) unless the owner explicitly needs the full value in
  that place.
- State the grounding result plainly: which identifiers were copied from
  which source, which conflicted, and which were omitted as ungrounded.
- If you discover an identifier was sent wrong, say so immediately, name
  where it went, and help recall or correct it. Do not quietly fix the
  local copy and move on.

## Worked examples (synthetic)

**Look-alike order number.** Source receipt: `ORD-2026-0O17`. Draft says
`ORD-2026-0017`. The gate catches `O` regenerated as `0`; the sent value
must be the receipt's exact string, or the message must omit it.

**Similar institution names.** Sources mention both "Riverside Technical
College" and "Riverside Technology College". They are treated as two
different organisations until a primary source shows a rename; the draft
must not merge them or pick the more familiar one.

**Conflicting addresses.** A profile page shows an old address dated
2024; a signed form dated 2026 shows a new one. Use the 2026 form for
sending, note the conflict, and do not keep mailing the old address
because it appears in more places.

**Missing booking code.** The user asks to "quote my booking code" but no
source in the conversation contains one. Correct output: say the code is
not in the material provided and ask for the confirmation email. Wrong
output: inventing a six-character code that looks right.

**Date and weekday.** A draft says "Friday 2026-12-13". The gate checks
the weekday against a calendar instead of trusting the draft; if they
disagree, fix the weekday or drop it — never ship both unchecked.

## Failure taxonomy (name it, then fix the named thing)

- **Regenerated from memory** — identifier retyped instead of copied.
  Fix: return to the source and copy; add the row to the ledger.
- **Plausible substitution** — similar name/number silently swapped in.
  Fix: treat similar as different until proven same.
- **Stale source** — old address, price, version, or handle reused.
  Fix: check source date; prefer the newest primary source; flag age.
- **Conflict averaged away** — two sources disagree and the draft picks
  one quietly. Fix: surface both with dates, ask or omit.
- **Placeholder shipped** — template value reached a real recipient.
  Fix: search the final output for placeholder patterns before sending.
- **Over-sharing** — identifiers sent to parties who did not need them.
  Fix: minimise per destination; mask in reports and logs.
- **URL as leak** — identifier placed in a link that gets fetched/shared.
  Fix: gate URL construction as sending; remove unneeded parameters.

## Honest limits

- The gate cannot ground an identifier whose only source is wrong; it can
  only make the source, date, and conflict visible so a human can judge.
- Copying exactly does not prove the identifier belongs to the right
  person or record. Destination checking (step 5) is a separate duty.
- When sources are unavailable, the correct result is a named gap, not a
  best guess. A delayed message beats a confidently wrong one.
