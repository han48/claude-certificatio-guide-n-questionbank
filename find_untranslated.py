import yaml

src_path = 'ccao-f/questions/generated/d3.yaml'
vi_path  = 'ccao-f/questions-vi/generated/d3.yaml'

with open(src_path, encoding='utf-8') as f:
    src = yaml.safe_load(f)
with open(vi_path, encoding='utf-8') as f:
    vi = yaml.safe_load(f)

src_qs = src['questions']
vi_qs  = vi['questions']

for i in range(min(len(src_qs), len(vi_qs))):
    sq = src_qs[i]
    vq = vi_qs[i]
    qid = sq.get('id', '?')

    checks = [
        ('stem', str(sq.get('stem','')), str(vq.get('stem',''))),
        ('explanation', str(sq.get('explanation','')), str(vq.get('explanation',''))),
    ]
    for j, (s_opt, v_opt) in enumerate(zip(sq.get('options',[]), vq.get('options',[]))):
        checks.append(('option[%d]' % j, str(s_opt), str(v_opt)))
    for key in sq.get('why_not',{}):
        sv = str(sq['why_not'][key])
        vv = str(vq.get('why_not',{}).get(key,''))
        checks.append(('why_not[%s]' % key, sv, vv))

    for label, s_text, v_text in checks:
        if len(s_text.strip()) < 5:
            continue
        if s_text.strip() == v_text.strip():
            print('[%s] %s = "%s"' % (qid, label, s_text[:80]))
