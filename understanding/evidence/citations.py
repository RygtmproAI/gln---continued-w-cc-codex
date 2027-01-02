"""How OpenAI's 386 result families join up, from openai-citations.json. Run:  python3 citations.py"""
import collections, json, os
d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'openai-citations.json'))); near = collections.defaultdict(set)
for a, bs in d['cites'].items():
    for b in bs: near[a].add(b); near[b].add(a)
seen, groups = set(), []
for f in d['families']:
    if f in seen: continue
    todo, group = [f], set()
    while todo:
        x = todo.pop()
        if x not in group: group.add(x); todo += near[x] - group
    seen |= group; groups.append(group)
groups.sort(key=len, reverse=True); alone = sum(len(g) == 1 for g in groups)
print(len(d['families']), 'families,', sum(map(len, d['cites'].values())), 'links')
print('joined to another:', len(d['families']) - alone, '  joined to none:', alone)
print('group sizes:', [len(g) for g in groups if len(g) > 1])
print('the biggest group:', dict(collections.Counter(d['families'][f]['subject'] for f in groups[0]).most_common()))
def rests_on(target):
    back = collections.defaultdict(set); out, todo = set(), [target]
    for a, bs in d['cites'].items():
        for b in bs: back[b].add(a)
    while todo:
        for y in back[todo.pop()] - out: out.add(y); todo.append(y)
    return sorted(out)
print('families that rest on 379, the tensor price:', rests_on('379'))
