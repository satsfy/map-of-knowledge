"""Editorial cleanup of catalogue-imported fields (the ones with urls{} entries).
Rules: drop philosopher-colon families (Plato: Apology x34...), drop bare-name
parents where an 'X studies' field exists, fix LaTeX escapes, strip parentheticals
and etc., split semicolon names, strip suffixes that repeat the group context, cap
length, drop near-duplicates of existing fields (normalized substring containment)."""
import json, re, os

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(f'{APP}/frontend/data/knowledge.json'))
urls = d.get('urls', {})
imported = set(urls)

norm = lambda s: re.sub(r'[^a-z0-9]', '', re.sub(r'\s*\([^)]*\)', '', s).lower())

stats = {'colon_family': 0, 'bare_parent': 0, 'renamed': 0, 'dropped_len': 0,
         'dropped_dup': 0, 'dropped_neardup': 0, 'kept': 0}

def clean_name(s, context):
    s = re.sub(r'\\\\?\((.+?)\\\\?\)', r'\1', s)            # \(K\) -> K
    s = s.replace('(co)homology', 'cohomology').replace('(Co)homology', 'Cohomology')
    s = s.split(';')[0]
    s = re.sub(r'\s*\([^)]*\)', '', s)                      # parentheticals
    s = re.sub(r',?\s*etc\.?\s*$', '', s, flags=re.I)
    s = re.sub(r',?\s*etc\.?\s+', ' ', s, flags=re.I)
    for ctx in context:                                     # strip redundant tails
        s = re.sub(r'\s+(in|of|for)\s+' + re.escape(ctx) + r'\s*$', '', s, flags=re.I)
    s = re.sub(r'\s{2,}', ' ', s).strip(' ,.-')
    return s

def context_terms(gname, dname):
    out = []
    for t in (gname, dname or ''):
        t = re.sub(r'\s*(topics|research topics|studies)\s*$', '', t, flags=re.I)
        t = re.sub(r'^(further|foundations of)\s+', '', t, flags=re.I)
        if len(t) > 6: out.append(t)
    return out

# ---- collect all names for near-dup checks (originals only as anchors) ----
def all_entries():
    for b in d['branches']:
        for dv in b['divisions']:
            for g in dv['groups']:
                yield b, dv, g

anchor = set()
for b, dv, g in all_entries():
    for e in g['fields']:
        n = e if isinstance(e, str) else e['n']
        if n not in imported: anchor.add(norm(n))
        if isinstance(e, dict):
            for s2 in e['sub']:
                if s2 not in imported: anchor.add(norm(s2))

COLON = re.compile(r"^[A-Z][\w.\-' ]{1,28}:\s")
seen = set(anchor)

def neardup(n):
    if len(n) < 12: return False
    for a in anchor:
        if len(a) >= 12 and (a in n or n in a): return True
    return False

def process_name(name, ctx):
    """Return cleaned name or None to drop. Only for imported names."""
    if COLON.match(name):
        stats['colon_family'] += 1; return None
    if norm(name + 'studies') in anchor:
        stats['bare_parent'] += 1; return None
    new = clean_name(name, ctx)
    if len(new) < 5:
        stats['dropped_len'] += 1; return None
    if len(new) > 62:
        clipped = new.split(',')[0].strip()
        if 5 <= len(clipped) <= 62: new = clipped
        else: stats['dropped_len'] += 1; return None
    nn = norm(new)
    if not nn or nn in seen:
        stats['dropped_dup'] += 1; return None
    if neardup(nn):
        stats['dropped_neardup'] += 1; return None
    seen.add(nn)
    if new != name:
        stats['renamed'] += 1
        if name in urls: urls[new] = urls.pop(name)
    stats['kept'] += 1
    return new

for b, dv, g in all_entries():
    ctx = context_terms(g['name'], dv['name'])
    out = []
    for e in g['fields']:
        if isinstance(e, str):
            if e not in imported: out.append(e); continue
            new = process_name(e, ctx)
            if new: out.append(new)
            else: urls.pop(e, None)
        else:
            subs = []
            for s2 in e['sub']:
                if s2 not in imported: subs.append(s2); continue
                new = process_name(s2, ctx)
                if new: subs.append(new)
                else: urls.pop(s2, None)
            if e['n'] in imported:
                new = process_name(e['n'], ctx)
                if new is None:
                    urls.pop(e['n'], None)
                    out.extend(subs)      # keep surviving children as plain fields
                    continue
                e['n'] = new
            e['sub'] = subs
            out.append(e if subs else e['n'])
    g['fields'] = out

for b in d['branches']:
    for dv in b['divisions']:
        dv['groups'] = [g for g in dv['groups'] if g['fields']]

d['urls'] = urls
json.dump(d, open(f'{APP}/frontend/data/knowledge.json', 'w'), ensure_ascii=False, indent=1)
def cnt(e): return 1 + (len(e['sub']) if isinstance(e, dict) else 0)
n = sum(cnt(f) for b in d['branches'] for dv in b['divisions'] for g in dv['groups'] for f in g['fields'])
allnames = json.dumps(d)
print(stats)
print('total:', n, '| Plato mentions:', allnames.count('Plato'), '| Husserl mentions:', allnames.count('Husserl'))
