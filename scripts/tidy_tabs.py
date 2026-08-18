"""Ergonomics pass over the catalogue tab datasets (not the house map).
ssrn.json: drop archive/other/date cruft; strip repeated family prefixes within a
group ("Corporate Governance: Actors & Players" -> "Actors & Players") since the
division title already carries the context; qualify on collision.
philpapers.json: rebuilt from the real tree (pp_nested.json) with nesting, dropping
Misc/General Works and excluded genres.
msc.json: fix LaTeX escapes in labels."""
import json, re, collections, os

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXCLUDE = re.compile(r'feminis|gender|queer|decoloni|intersectional|critical race|whiteness|masculinit|lgbt|womanis|transgender', re.I)
MISC = re.compile(r'([:,]\s*(misc\w*|general works|general)$)|^(other|misc)\b', re.I)

# ---------------- ssrn ----------------
d = json.load(open(f'{APP}/frontend/data/ssrn.json'))
urls = d.get('urls', {})
DROP = re.compile(r'Archives?\b|Vols?\.|\d{4}-\d{4}|Negative Results|Educator:', re.I)
seen_global = set()
def theme_of(division):
    t = re.sub(r'\s*(Research)?\s*Network$', '', division).strip()
    return t
for b in d['branches']:
    for dv in b['divisions']:
        theme = theme_of(dv['name'] or '')
        for g in dv['groups']:
            fields = [f for f in g['fields'] if isinstance(f, str)]
            out = []
            # colon-prefix families within this group
            pref = collections.Counter(f.split(': ')[0] for f in fields if ': ' in f)
            for f in fields:
                if DROP.search(f) or MISC.search(f) or EXCLUDE.search(f):
                    urls.pop(f, None); continue
                new = f
                if ': ' in f and pref[f.split(': ')[0]] >= 3:
                    new = f.split(': ', 1)[1]
                elif theme and f.startswith(theme) and len(f) > len(theme) + 3:
                    new = f[len(theme):]
                new = re.sub(r'^[\s&:,\-]+', '', new).strip()
                if len(new) < 3: new = f
                if new and new[0].islower(): new = new[0].upper() + new[1:]
                if new in seen_global:
                    new = f'{new} ({theme})' if theme else f
                if new in seen_global:
                    urls.pop(f, None); continue
                seen_global.add(new)
                if f != new and f in urls: urls[new] = urls.pop(f)
                out.append(new)
            g['fields'] = out
        dv['groups'] = [g for g in dv['groups'] if g['fields']]
    b['divisions'] = [dv for dv in b['divisions'] if dv['groups']]
d['urls'] = urls
json.dump(d, open(f'{APP}/frontend/data/ssrn.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(g['fields']) for b in d['branches'] for dv in b['divisions'] for g in dv['groups'])
print('ssrn.json cleaned:', n, 'fields')

# ---------------- philpapers (nested rebuild) ----------------
ppn = json.load(open(f'{APP}/scripts/pp_nested.json'))
urls, seen = {}, set()
def okname(n):
    return 3 < len(n) <= 70 and not MISC.search(n) and not EXCLUDE.search(n)
def uniq(name, parent):
    if name not in seen: return name
    alt = f'{name} ({parent})'
    i = 2
    while alt in seen: alt = f'{name} ({parent} {i})'; i += 1
    return alt
branches = []
for ci, cluster in enumerate(c for c in ppn['c'] if c['n'] not in ('Philosophy, Misc',)):
    br = {'code': f'{ci+1:02d}', 'name': cluster['n'],
          'description': f'PhilPapers top-level area: {cluster["n"]}.',
          'mode': 'PhilPapers category tree.', 'divisions': []}
    for d1 in cluster['c']:
        dv = {'name': d1['n'], 'groups': []}
        for d2 in d1['c']:
            if not okname(d2['n']): continue
            g = {'name': d2['n'], 'fields': []}
            for d3 in d2['c']:
                if not okname(d3['n']): continue
                name = uniq(d3['n'], d2['n']); seen.add(name)
                urls[name] = f'https://philpapers.org/browse/{d3["slug"]}'
                subs = []
                def walk(nd):
                    for c in nd['c']:
                        if okname(c['n']):
                            sn = uniq(c['n'], d3['n']); seen.add(sn)
                            urls[sn] = f'https://philpapers.org/browse/{c["slug"]}'
                            subs.append(sn)
                        walk(c)
                walk(d3)
                g['fields'].append({'n': name, 'sub': subs} if subs else name)
            if not g['fields']:
                name = uniq(d2['n'], d1['n']); seen.add(name)
                urls[name] = f'https://philpapers.org/browse/{d2["slug"]}'
                g['fields'].append(name)
            dv['groups'].append(g)
        if dv['groups']: br['divisions'].append(dv)
    if br['divisions']: branches.append(br)
pp = {'version': 2, 'source': {'label': 'PhilPapers', 'home': 'https://philpapers.org'},
      'branches': branches, 'fields': {}, 'urls': urls}
json.dump(pp, open(f'{APP}/frontend/data/philpapers.json', 'w'), ensure_ascii=False, indent=1)
def cnt(e): return 1 + (len(e['sub']) if isinstance(e, dict) else 0)
n = sum(cnt(f) for b in branches for dv in b['divisions'] for g in dv['groups'] for f in g['fields'])
print('philpapers.json rebuilt nested:', n, 'entries')

# ---------------- msc latex ----------------
m = open(f'{APP}/frontend/data/msc.json').read()
m2 = re.sub(r'\\\\\((.+?)\\\\\)', r'\1', m)
open(f'{APP}/frontend/data/msc.json', 'w').write(m2)
print('msc.json latex fixed:', m.count('\\\\(') , 'occurrences')
