#!/usr/bin/env python3
"""Find untranslated strings in ccar-p Vietnamese YAML files."""

import yaml
from pathlib import Path

EN_DIR = Path(r"c:\Users\zZz4e\Downloads\claude-certification\ccar-p\questions\generated")
VI_DIR = Path(r"c:\Users\zZz4e\Downloads\claude-certification\ccar-p\questions-vi\generated")

EXPECTED_COUNTS = {
    "d1": 27, "d2": 20, "d3": 31,
    "d4": 26, "d5": 24, "d6": 10, "d7": 12,
}

def is_code_string(s):
    s = s.strip()
    if s.startswith("`") and s.endswith("`"):
        return True
    return False

def collect_strings(q):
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
    return strings

for fname in EXPECTED_COUNTS:
    en_data = yaml.safe_load((EN_DIR / f"{fname}.yaml").read_text(encoding="utf-8"))
    vi_data = yaml.safe_load((VI_DIR / f"{fname}.yaml").read_text(encoding="utf-8"))

    en_map = {q.get("id"): q for q in en_data.get("questions", [])}
    vi_map = {q.get("id"): q for q in vi_data.get("questions", [])}

    same_strings = []
    for qid in en_map:
        if qid not in vi_map:
            continue
        eq = en_map[qid]
        vq = vi_map[qid]
        en_strs = collect_strings(eq)
        vi_strs = collect_strings(vq)
        for (k, es), (_, vs) in zip(en_strs, vi_strs):
            if es.strip() == vs.strip():
                same_strings.append((qid, k, es[:80]))

    if same_strings:
        print(f"\n{fname}.yaml - {len(same_strings)} untranslated strings:")
        for qid, k, text in same_strings:
            print(f"  {qid} [{k}]: {text!r}")
    else:
        print(f"\n{fname}.yaml - all strings translated")
