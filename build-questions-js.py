"""Regenerate the question, guide, and keyword data bundles for index.html.

Run after editing any question YAML, guide*.md, or ai-it-claude-glossary.json:
    python build-questions-js.py
Requires: pip install pyyaml

Question layout (same for every certificate, e.g. cca-f, ccao-f, ccar-p, ccdv-f, ccdv-p):
    <cert>/questions/practical-*.yaml      -> "Practical" sets (one paper per file)
    <cert>/questions/all/*.yaml            -> "All" sets (one file per domain, e.g. d1.yaml ... dN.yaml)
    <cert>/questions/generated/*.yaml      -> "Guide-based" sets (written from the guide, one file per domain)
    <cert>/questions-vi/...                -> optional Vietnamese version, identical layout and ids
    <cert>/questions-ja/...                -> optional Japanese version, identical layout and ids
A certificate without question files shows "Coming soon" on the index page.
To add questions, just drop the YAML files in place and run this script.

Per-certificate exam config (domain weights, in domain order) lives in CERTS below.
index.html loads the generated .js files with <script> tags, so it works from file://.
"""
import json
import pathlib
import re
import yaml

root = pathlib.Path(__file__).parent

# Domain weights (%) in domain order 1..N, from each certificate's official exam guide.
CERTS = {
    'cca-f': {'weights': [27, 18, 20, 20, 15]},
    'ccao-f': {'weights': [15, 20, 15, 18, 15, 17]},
    'ccar-p': {'weights': [18, 13, 21, 17, 16, 7, 8]},
    'ccdv-f': {'weights': [17, 20, 8, 10, 12, 15, 8, 10]},
    'ccdv-p': {'weights': [17, 20, 12, 10, 12, 8, 11, 10]},
}


def natural(p):
    return [int(s) if s.isdigit() else s for s in re.split(r'(\d+)', p.name)]


def load(path):
    return yaml.safe_load(path.read_text(encoding='utf-8'))


def collect(cert, folder):
    base = root / cert / folder
    sets = {}
    practical = sorted(base.glob('practical*.yaml'), key=natural)
    domains = sorted((base / 'all').glob('*.yaml'), key=natural)
    generated = sorted((base / 'generated').glob('*.yaml'), key=natural)
    if practical:
        sets['practical'] = practical
    if domains:
        sets['all'] = domains
    if generated:  # questions written from the guide (kept apart from the external question banks)
        sets['generated'] = generated
    return sets


data, data_vi, data_ja = {}, {}, {}
for cert in CERTS:
    sets = collect(cert, 'questions')
    if not sets:
        continue
    data[cert] = {name: [load(p) for p in files] for name, files in sets.items()}
    data_vi[cert], data_ja[cert] = {}, {}
    for name, files in sets.items():
        docs, ja_docs = [], []
        for p in files:
            vp = root / cert / 'questions-vi' / p.relative_to(root / cert / 'questions')
            jp = root / cert / 'questions-ja' / p.relative_to(root / cert / 'questions')
            docs.append(load(vp) if vp.exists() else None)
            ja_docs.append(load(jp) if jp.exists() else None)
        data_vi[cert][name] = docs
        data_ja[cert][name] = ja_docs

out = root / 'questions-data.js'
out.write_text(
    'window.CERT_CONFIG = ' + json.dumps(CERTS) + ';\n'
    'window.QUESTION_DATA = ' + json.dumps(data, ensure_ascii=False) + ';\n'
    'window.QUESTION_DATA_VI = ' + json.dumps(data_vi, ensure_ascii=False) + ';\n',
    encoding='utf-8')
print('wrote', out, out.stat().st_size, 'bytes;', {c: {k: len(v) for k, v in s.items()} for c, s in data.items()})

ja_out = root / 'questions-ja-data.js'
ja_out.write_text(
    'window.QUESTION_DATA_JA = ' + json.dumps(data_ja, ensure_ascii=False) + ';\n',
    encoding='utf-8')
print('wrote', ja_out, ja_out.stat().st_size, 'bytes')

# Guides (Markdown), rendered in the browser by index.html
guides = {}
for cert in CERTS:
    guides[cert] = {}
    for lang, name in (('en', 'guide.md'), ('vi', 'guide-vi.md'), ('ja', 'guide-ja.md')):
        p = root / cert / name
        if p.exists():
            guides[cert][lang] = p.read_text(encoding='utf-8')
gout = root / 'guides-data.js'
gout.write_text('window.GUIDE_DATA = ' + json.dumps(guides, ensure_ascii=False) + ';\n', encoding='utf-8')
print('wrote', gout, gout.stat().st_size, 'bytes')

# Keyword glossary, rendered and searched in the browser by index.html
keywords = json.loads((root / 'ai-it-claude-glossary.json').read_text(encoding='utf-8'))
kout = root / 'keywords-data.js'
kout.write_text('window.KEYWORD_DATA = ' + json.dumps(keywords, ensure_ascii=False) + ';\n', encoding='utf-8')
print('wrote', kout, kout.stat().st_size, 'bytes')
