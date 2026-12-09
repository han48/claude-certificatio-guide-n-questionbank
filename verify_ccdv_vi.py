import yaml, json, sys

domains = list(range(1, 9))
errors = []

for d in domains:
    src_path = rf'c:\Users\zZz4e\Downloads\claude-certification\ccdv-p\questions\generated\d{d}.yaml'
    out_path = rf'c:\Users\zZz4e\Downloads\claude-certification\ccdv-p\questions-vi\generated\d{d}.yaml'
    with open(src_path, encoding='utf-8') as f:
        src = yaml.safe_load(f)
    with open(out_path, encoding='utf-8') as f:
        out = yaml.safe_load(f)
    sq = src['questions']
    oq = out['questions']
    if len(sq) != len(oq):
        errors.append(f'd{d}: question count {len(sq)} vs {len(oq)}')
        continue
    for i, (s, o) in enumerate(zip(sq, oq)):
        if s['id'] != o['id']:
            errors.append(f'd{d}[{i}]: id mismatch {s["id"]} vs {o["id"]}')
        if s['correct'] != o['correct']:
            errors.append(f'd{d}[{i}]: correct mismatch {s["correct"]} vs {o["correct"]}')
        if len(s['options']) != len(o['options']):
            errors.append(f'd{d}[{i}]: option count {len(s["options"])} vs {len(o["options"])}')
        if set(s.get('why_not', {}).keys()) != set(o.get('why_not', {}).keys()):
            errors.append(f'd{d}[{i}]: why_not keys mismatch')
        # check at least one field differs (translation happened)
        if s['stem'] == o['stem']:
            errors.append(f'd{d}[{i}]: stem not translated')

if errors:
    print('ERRORS:')
    for e in errors:
        print(' ', e)
    sys.exit(1)
else:
    print('All checks passed.')
