import yaml
import sys

pairs = [
    ('ccao-f/questions/generated/d1.yaml', 'ccao-f/questions-vi/generated/d1.yaml', 23),
    ('ccao-f/questions/generated/d2.yaml', 'ccao-f/questions-vi/generated/d2.yaml', 29),
    ('ccao-f/questions/generated/d3.yaml', 'ccao-f/questions-vi/generated/d3.yaml', 22),
    ('ccao-f/questions/generated/d4.yaml', 'ccao-f/questions-vi/generated/d4.yaml', 26),
    ('ccao-f/questions/generated/d5.yaml', 'ccao-f/questions-vi/generated/d5.yaml', 22),
    ('ccao-f/questions/generated/d6.yaml', 'ccao-f/questions-vi/generated/d6.yaml', 23),
]

all_pass = True

for src_path, vi_path, expected_count in pairs:
    errors = []
    fname = vi_path.split('/')[-1]

    # Parse YAML
    try:
        with open(src_path, encoding='utf-8') as f:
            src = yaml.safe_load(f)
    except Exception as e:
        print('PARSE ERROR %s: %s' % (src_path, e))
        all_pass = False
        continue

    try:
        with open(vi_path, encoding='utf-8') as f:
            vi = yaml.safe_load(f)
    except Exception as e:
        print('PARSE ERROR %s: %s' % (vi_path, e))
        all_pass = False
        continue

    src_qs = src.get('questions', [])
    vi_qs  = vi.get('questions', [])

    # (a) Same count
    if len(src_qs) != len(vi_qs):
        errors.append('  COUNT mismatch: src=%d vi=%d (expected %d)' % (len(src_qs), len(vi_qs), expected_count))
    elif len(src_qs) != expected_count:
        errors.append('  COUNT wrong: got=%d expected=%d' % (len(src_qs), expected_count))

    min_len = min(len(src_qs), len(vi_qs))

    for i in range(min_len):
        sq = src_qs[i]
        vq = vi_qs[i]
        qid = sq.get('id', '?')

        # (b) Same id
        if sq.get('id') != vq.get('id'):
            errors.append('  [%d] ID mismatch: src=%s vi=%s' % (i, sq.get('id'), vq.get('id')))

        # (c) Same keys
        sk = set(sq.keys())
        vk = set(vq.keys())
        if sk != vk:
            errors.append('  [%s] KEY mismatch: src_extra=%s vi_extra=%s' % (qid, sk - vk, vk - sk))

        # (d) Same correct
        if sq.get('correct') != vq.get('correct'):
            errors.append('  [%s] CORRECT mismatch: src=%s vi=%s' % (qid, sq.get('correct'), vq.get('correct')))

        # (e) Same option count
        so = sq.get('options', [])
        vo = vq.get('options', [])
        if len(so) != len(vo):
            errors.append('  [%s] OPTION COUNT mismatch: src=%d vi=%d' % (qid, len(so), len(vo)))

        # (f) Same why_not keys
        swn = set(sq.get('why_not', {}).keys())
        vwn = set(vq.get('why_not', {}).keys())
        if swn != vwn:
            errors.append('  [%s] WHY_NOT KEYS mismatch: src=%s vi=%s' % (qid, swn, vwn))

    # (g) Translation check: >= 95% of non-code text strings differ
    total_strings = 0
    translated = 0
    for i in range(min_len):
        sq = src_qs[i]
        vq = vi_qs[i]
        pairs_to_check = [
            (str(sq.get('stem', '')), str(vq.get('stem', ''))),
            (str(sq.get('explanation', '')), str(vq.get('explanation', ''))),
        ]
        for s_opt, v_opt in zip(sq.get('options', []), vq.get('options', [])):
            pairs_to_check.append((str(s_opt), str(v_opt)))
        for key in sq.get('why_not', {}):
            sv = str(sq['why_not'][key])
            vv = str(vq.get('why_not', {}).get(key, ''))
            pairs_to_check.append((sv, vv))

        for s_text, v_text in pairs_to_check:
            if len(s_text.strip()) < 5:
                continue
            total_strings += 1
            if s_text.strip() != v_text.strip():
                translated += 1

    pct = 0.0
    if total_strings > 0:
        pct = 100.0 * translated / total_strings
        if pct < 95:
            errors.append('  TRANSLATION <95%%: %.1f%% of %d strings differ' % (pct, total_strings))

    if errors:
        all_pass = False
        print('FAIL %s:' % fname)
        for e in errors:
            print(e)
    else:
        print('PASS %s  (questions=%d, translation=%.1f%%)' % (fname, len(vi_qs), pct))

print()
if all_pass:
    print('All checks passed!')
else:
    print('Some checks FAILED.')
