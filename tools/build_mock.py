# -*- coding: utf-8 -*-
"""Build mock-papers.js from the paper data. Options written correct-first are shuffled with a fixed seed."""
import json, random, sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mock_data_a import PAPER_A
from mock_data_b import PAPER_B
from mock_data_c import PAPER_C

L = 'ABCD'

def shuf(q, rng):
    if 'a' in q:
        return q['o'], q['a']
    opts = list(q['o'])
    right, rest = opts[0], opts[1:]
    rng.shuffle(rest)
    t = rng.targets.pop()
    rest.insert(t, right)
    return rest, L[t]

def build(p, seed):
    rng = random.Random(seed)
    t = [0, 1, 2, 3] * 9
    rng.shuffle(t)
    rng.targets = t
    out = {k: p[k] for k in ('id', 'title', 'theme', 'fill', 'struct', 'trans', 'essay')}
    n = 1
    out['vocab'] = []
    for q in p['vocab']:
        o, a = shuf(q, rng); out['vocab'].append({'n': n, 'q': q['q'], 'o': o, 'a': a, 'ex': q['ex']}); n += 1
    out['cloze'] = []
    for c in p['cloze']:
        qs = []
        for q in c['qs']:
            o, a = shuf(q, rng); qs.append({'n': n, 'o': o, 'a': a, 'ex': q['ex']}); n += 1
        out['cloze'].append({'text': c['text'], 'qs': qs})
    assert n == 21
    n = 35
    out['reading'] = []
    for r in p['reading']:
        qs = []
        for q in r['qs']:
            o, a = shuf(q, rng); qs.append({'n': n, 'q': q['q'], 'o': o, 'a': a, 'ex': q['ex']}); n += 1
        item = {'qs': qs}
        if 'html' in r: item['html'] = r['html']
        else: item['text'] = r['text']
        out['reading'].append(item)
    assert n == 47
    out['mixed'] = p['mixed']
    assert len(p['fill']['words']) == 10 and len(p['fill']['key']) == 10 and len(set(p['fill']['key'])) == 10
    assert len(p['struct']['opts']) == 5 and len(set(p['struct']['key'])) == 4
    for i in range(21, 31): assert '{{%d}}' % i in p['fill']['text'], i
    for i in range(31, 35): assert '{{%d}}' % i in p['struct']['text'], i
    return out

papers = [build(PAPER_A, 116001), build(PAPER_B, 116002), build(PAPER_C, 116003)]
for p in papers:
    keys = [q['a'] for q in p['vocab']] + [q['a'] for c in p['cloze'] for q in c['qs']] + [q['a'] for r in p['reading'] for q in r['qs']]
    print(p['id'], ''.join(keys), {k: keys.count(k) for k in L})
js = '/* 原創學測英文模擬試卷資料（由 tools/build_mock.py 產生）*/\nwindow.MOCK_PAPERS = ' + json.dumps(papers, ensure_ascii=False, indent=1) + ';\n'
open(sys.argv[1], 'w', encoding='utf-8').write(js)
