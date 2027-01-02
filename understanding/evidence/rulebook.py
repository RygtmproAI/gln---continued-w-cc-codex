"""Do the projects share one rulebook? And does Google's library ever use Perelman and Riemann together?

Reads text files in your own clones of the projects. Runs nothing from them.
Run:  python3 -I rulebook.py FOLDER_OF_CLONES        (a few seconds)
"""
import collections, json, os, re, sys

BASIC = {'propext', 'Classical.choice', 'Quot.sound'}
PERELMAN = ['PaperLib.Topology.Manifold.GeometrizationDecomposition']
RIEMANN = ['PaperLib.NumberTheory.LSeries.RiemannHypothesis', 'PaperLib.NumberTheory.LSeries.GeneralizedRiemannHypothesis']
IMPORT = re.compile(r'\s*(?:public\s+|private\s+)?(?:meta\s+)?import\s+(?:all\s+)?([\w.«»\-]+)')
CODE = re.compile(r'\s*(/-!|namespace|theorem|def|lemma|open|section|noncomputable|variable|universe|set_option)')
imports, rests, settings = {}, {}, {}


def lean_name(path, root):
    """Turn a file path into the name other files import it by."""
    name = os.path.relpath(path, root)
    return name[max(name.find('Papers/'), 0):-5].replace('/', '.')


def read_imports(path):
    found = []
    with open(path, encoding='utf-8', errors='replace') as lines:
        for line in lines:
            hit = IMPORT.match(line)
            if hit: found.append(hit.group(1))
            elif CODE.match(line): break
    return found


def read_axioms(path):
    """The names listed under `axioms:` in one of Google's formalization.yaml files."""
    names, inside = [], False
    with open(path, encoding='utf-8', errors='replace') as lines:
        for line in lines:
            if re.match(r'\s*axioms:\s*$', line): inside = True; continue
            hit = re.match(r'\s*-\s*"?([^"]+?)"?\s*$', line) if inside else None
            if hit: names.append(hit.group(1))
            elif line.strip() and not line.strip().startswith('#'): inside = False
    return set(names) - BASIC


def find(value, key):
    """Every list stored under `key`, however deep it sits."""
    if isinstance(value, dict):
        for k, v in value.items():
            if k == key: yield v
            else: yield from find(v, key)
    elif isinstance(value, list):
        for v in value: yield from find(v, key)


def users_of(targets):
    """Every file that loads one of these, directly or through other files."""
    used_by = collections.defaultdict(list)
    for name, loads in imports.items():
        for other in loads: used_by[other].append(name)
    seen, todo = set(targets), list(targets)
    while todo:
        for name in used_by[todo.pop()]:
            if name not in seen: seen.add(name); todo.append(name)
    return seen


clones = sys.argv[1]
for project in sorted(os.listdir(clones)):
    root = os.path.join(clones, project)
    if not os.path.isdir(root): continue
    google, rules = 'formal-papers' in project, collections.Counter()
    for folder, subfolders, files in os.walk(root):
        subfolders[:] = [s for s in subfolders if s not in ('.git', '.lake')]
        for file in files:
            path = os.path.join(folder, file)
            if file.endswith('.json') and os.path.getsize(path) < 2_000_000:
                text = open(path, encoding='utf-8', errors='replace').read()
                if 'permitted_axioms' in text:
                    for names in find(json.loads(text), 'permitted_axioms'): rules[tuple(sorted(names))] += 1
            elif google and file.endswith('.lean'): imports[lean_name(path, root)] = read_imports(path)
            elif google and file == 'formalization.yaml': rests[path] = read_axioms(path)
    if rules: settings[project] = rules

print('Checker settings, by project:', {p: sum(c.values()) for p, c in settings.items()})
print('All of them together:', sum(sum(c.values()) for c in settings.values()))
print('Different sets of allowed axioms:', {names for c in settings.values() for names in c})
if rests:
    print('\nGoogle papers:', len(rests), ' resting on a borrowed theorem:', sum(map(bool, rests.values())),
          ' on Riemann:', sum(any('eq_half' in n for n in r) for r in rests.values()),
          ' on Perelman:', sum(any(re.search('perelman|geometriz|elliptiz', n, re.I) for n in r) for r in rests.values()))
    a, b = users_of(PERELMAN), users_of(RIEMANN)
    print('Google files that load Perelman:', len(a), ' Riemann:', len(b), ' both:', len(a & b))
