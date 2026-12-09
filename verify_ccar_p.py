#!/usr/bin/env python3
"""
Verification script for ccar-p translated YAML files (questions-vi) against English originals.
Checks:
1. PyYAML parses without error
2. Question count matches expected
3. Same id sequence
4. Same key sets on each question
5. Same correct letters
6. Same option count
7. Same why_not keys
8. >=95% of non-code strings differ (translated vs English)
"""

import sys
import yaml
from pathlib import Path

EN_DIR = Path(r"c:\Users\zZz4e\Downloads\claude-certification\ccar-p\questions\generated")
VI_DIR = Path(r"c:\Users\zZz4e\Downloads\claude-certification\ccar-p\questions-vi\generated")

EXPECTED_COUNTS = {
    "d1": 27, "d2": 20, "d3": 31,
    "d4": 26, "d5": 24, "d6": 10, "d7": 12,
}

def is_code_string(s):
    """Return True if the string is a code/path literal (backtick-enclosed or no prose words)."""
    s = s.strip()
    # Entirely wrapped in backticks, e.g. "`/etc/claude/CLAUDE.md`"
    if s.startswith("`") and s.endswith("`"):
        return True
    return False

def collect_strings(q):
    """Collect all non-code, non-id translatable strings from a question.
    Excludes:
    - source field (section reference identifiers, not prose)
    - option/explanation/why_not strings that are pure code (backtick-enclosed)
    """
    strings = []
    if isinstance(q.get("stem"), str):
        strings.append(("stem", q["stem"]))
    for i, opt in enumerate(q.get("options", [])):
        if isinstance(opt, str) and not is_code_string(opt):
            strings.append((f"option_{i}", opt))
    if isinstance(q.get("explanation"), str):
        strings.append(("explanation", q["explanation"]))
    for k, v in (q.get("why_not") or {}).items():
        if isinstance(v, str) and not is_code_string(v):
            strings.append((f"why_not_{k}", v))
    # source is a section reference identifier (e.g. "1.1 Delegating between Claude and people")
    # and is intentionally kept in English in both files — excluded from translation check
    return strings

all_pass = True
failures = []

for fname, expected_count in EXPECTED_COUNTS.items():
    en_path = EN_DIR / f"{fname}.yaml"
    vi_path = VI_DIR / f"{fname}.yaml"

    print(f"\n{'='*60}")
    print(f"File: {fname}.yaml")
    print(f"{'='*60}")

    # Check 1: Parse
    try:
        en_data = yaml.safe_load(en_path.read_text(encoding="utf-8"))
        print(f"  [PASS] English parses OK")
    except Exception as e:
        print(f"  [FAIL] English parse error: {e}")
        all_pass = False
        failures.append(f"{fname}: English parse error: {e}")
        continue

    try:
        vi_data = yaml.safe_load(vi_path.read_text(encoding="utf-8"))
        print(f"  [PASS] Vietnamese parses OK")
    except Exception as e:
        print(f"  [FAIL] Vietnamese parse error: {e}")
        all_pass = False
        failures.append(f"{fname}: Vietnamese parse error: {e}")
        continue

    en_qs = en_data.get("questions", [])
    vi_qs = vi_data.get("questions", [])

    # Check 2: Question count
    if len(vi_qs) == expected_count:
        print(f"  [PASS] Question count = {len(vi_qs)}")
    else:
        msg = f"  [FAIL] Question count: expected {expected_count}, got {len(vi_qs)}"
        print(msg)
        all_pass = False
        failures.append(f"{fname}: {msg.strip()}")

    # Check 3: Same id sequence
    en_ids = [q.get("id") for q in en_qs]
    vi_ids = [q.get("id") for q in vi_qs]
    if en_ids == vi_ids:
        print(f"  [PASS] ID sequence matches")
    else:
        missing = set(en_ids) - set(vi_ids)
        extra   = set(vi_ids) - set(en_ids)
        order_ok = sorted(en_ids) == sorted(vi_ids)
        msg = f"ID mismatch: missing={missing}, extra={extra}, order_ok={order_ok}"
        print(f"  [FAIL] {msg}")
        all_pass = False
        failures.append(f"{fname}: {msg}")

    # Build lookup maps
    en_map = {q.get("id"): q for q in en_qs}
    vi_map = {q.get("id"): q for q in vi_qs}
    common_ids = [i for i in en_ids if i in vi_map]

    key_fails = []
    correct_fails = []
    optcount_fails = []
    whynot_fails = []
    total_strings = 0
    differing_strings = 0

    for qid in common_ids:
        eq = en_map[qid]
        vq = vi_map[qid]

        # Check 4: Same key sets
        ek = set(eq.keys())
        vk = set(vq.keys())
        if ek != vk:
            key_fails.append(f"{qid}: EN keys={ek}, VI keys={vk}")

        # Check 5: Same correct letters
        ec = eq.get("correct")
        vc = vq.get("correct")
        if ec != vc:
            correct_fails.append(f"{qid}: EN={ec}, VI={vc}")

        # Check 6: Same option count
        eo = len(eq.get("options", []))
        vo = len(vq.get("options", []))
        if eo != vo:
            optcount_fails.append(f"{qid}: EN={eo}, VI={vo}")

        # Check 7: Same why_not keys
        ewk = set((eq.get("why_not") or {}).keys())
        vwk = set((vq.get("why_not") or {}).keys())
        if ewk != vwk:
            whynot_fails.append(f"{qid}: EN={ewk}, VI={vwk}")

        # Check 8: Translation difference
        en_strings = collect_strings(eq)
        vi_strings = collect_strings(vq)
        for (k, es), (_, vs) in zip(en_strings, vi_strings):
            total_strings += 1
            if es.strip() != vs.strip():
                differing_strings += 1

    if key_fails:
        for f in key_fails:
            print(f"  [FAIL] Key mismatch: {f}")
            failures.append(f"{fname}: Key mismatch: {f}")
        all_pass = False
    else:
        print(f"  [PASS] Key sets match on all questions")

    if correct_fails:
        for f in correct_fails:
            print(f"  [FAIL] Correct mismatch: {f}")
            failures.append(f"{fname}: Correct mismatch: {f}")
        all_pass = False
    else:
        print(f"  [PASS] Correct letters match")

    if optcount_fails:
        for f in optcount_fails:
            print(f"  [FAIL] Option count mismatch: {f}")
            failures.append(f"{fname}: Option count mismatch: {f}")
        all_pass = False
    else:
        print(f"  [PASS] Option counts match")

    if whynot_fails:
        for f in whynot_fails:
            print(f"  [FAIL] why_not key mismatch: {f}")
            failures.append(f"{fname}: why_not key mismatch: {f}")
        all_pass = False
    else:
        print(f"  [PASS] why_not keys match")

    if total_strings > 0:
        pct = differing_strings / total_strings * 100
        threshold = 95.0
        if pct >= threshold:
            print(f"  [PASS] Translation coverage: {differing_strings}/{total_strings} = {pct:.1f}% differ")
        else:
            msg = f"Translation coverage too low: {differing_strings}/{total_strings} = {pct:.1f}% differ (need >= {threshold}%)"
            print(f"  [FAIL] {msg}")
            all_pass = False
            failures.append(f"{fname}: {msg}")
    else:
        print(f"  [WARN] No strings to compare")

print(f"\n{'='*60}")
if all_pass:
    print("ALL CHECKS PASSED")
else:
    print("FAILURES:")
    for f in failures:
        print(f"  - {f}")
    sys.exit(1)
