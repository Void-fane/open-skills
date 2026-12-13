import datetime
import pathlib
import re
import sys

base = pathlib.Path(__file__).resolve().parents[1]
ok = True


def check(label, condition):
    global ok
    print(label, "PASS" if condition else "FAIL")
    ok = ok and condition


required = {
    "model-handoff": ["Decided", "Done & verified", "Claimed, unverified", "Open / unknown"],
    "free-compute-hunter": ["Verify before claiming", "Claim, don't burn", "Account safety", "Red lines"],
    "aesthetic-gate": ["Distill", "Constraints as numbers", "Judge the pixels", "Hand taste back"],
    "identifier-gate": [
        "identifier ledger",
        "Copy, never regenerate",
        "Resolve conflicts",
        "Missing means missing",
        "Check the destination",
        "Report without leaking",
        "Failure taxonomy",
        "Honest limits",
    ],
}

for name, needles in required.items():
    p = base / name / "SKILL.md"
    t = p.read_text(encoding="utf-8")
    frontmatter = re.match(r"---\n(.*?)\n---", t, re.S)
    check(f"{name}: frontmatter", bool(frontmatter))
    check(f"{name}: name matches folder", f"name: {name}" in t)
    check(f"{name}: description present", "description:" in t)
    check(f"{name}: authorship", "作者以及个人助手小光共同编写" in t)
    for needle in needles:
        check(f"{name}: contains {needle!r}", needle in t)

# Scenario checks for identifier-gate. These encode the expected gate
# decisions for synthetic cases; the prose trial is recorded in
# TEST-REPORT.md.
skill = (base / "identifier-gate" / "SKILL.md").read_text(encoding="utf-8")

# 1. Look-alike order number: O must not be regenerated as 0.
check("scenario order-number exact source present", "ORD-2026-0O17" in skill)
check("scenario order-number wrong draft named", "ORD-2026-0017" in skill)

# 2. Similar institution names stay separate until proven same.
check(
    "scenario similar names kept separate",
    "Riverside Technical" in skill and "Riverside Technology College" in skill,
)

# 3. Missing booking code: named gap, never invented.
check("scenario missing identifier named gap", "not in the material provided" in skill)

# 4. Date/weekday: 2026-12-13 is a Sunday, so a draft saying Friday fails.
check(
    "scenario weekday computed not trusted",
    datetime.date(2026, 12, 13).strftime("%A") == "Sunday"
    and "Friday 2026-12-13" in skill,
)

# 5. Conflicting addresses: newest primary source wins, conflict noted.
check("scenario conflict surfaced with dates", "2024" in skill and "2026" in skill)

print("ALL PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
