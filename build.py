"""Rebuild questions.json from data/*.json."""
import json
ORDER = ['kotlin','coroutines','flow','android-core','ui-views','jetpack','compose','perf-internals',
         'libraries','architecture','system-design','testing-tools','java','scenarios']
rows = []
for t in ORDER:
    d = json.load(open(f'data/{t}.json', encoding='utf-8'))
    for q in d['qs']:
        assert len(q) == 6, q[0]
        rows.append([t] + q)
with open('questions.json', 'w', encoding='utf-8') as f:
    f.write('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False) for r in rows) + '\n]\n')
print(len(rows), 'questions')
