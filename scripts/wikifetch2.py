"""Pass 2: resolve fields wiki.json pass 1 missed, via Wikipedia FULL-TEXT search
(searches article content, so 'DSGE modelling' finds 'Dynamic stochastic general
equilibrium'). Merges into frontend/data/wiki.json."""
import json, re, time, urllib.parse, urllib.request, os
from concurrent.futures import ThreadPoolExecutor

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {'User-Agent': 'map-of-knowledge/1.0 (personal knowledge map; renatobritto.professional@gmail.com)'}

data = json.load(open(f'{APP}/frontend/data/knowledge.json'))
names = [f for b in data['branches'] for dv in b['divisions'] for g in dv['groups'] for f in g['fields']]
wiki = json.load(open(f'{APP}/frontend/data/wiki.json'))
todo = [n for n in names if n not in wiki]
print(f'pass2 targets: {len(todo)}')

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.load(r)

STRIP = re.compile(r'\s*\((?:practice|applied|formal|integrated|critical|physical|biological|chemical|clinical|historical|academic|mining)[^)]*\)\s*$', re.I)

def queries(name):
    q = re.sub(r'\s*\([^)]*\)', '', name).replace('&', 'and').strip()
    out = [q]
    m = re.sub(r'\s+(research|studies|study|science)$', '', q, flags=re.I)
    if m != q: out.append(m)
    hm = re.match(r'^(.*?)\s+history$', q, flags=re.I)
    if hm: out.append('History of ' + hm.group(1))
    return list(dict.fromkeys(out))

def fulltext(q):
    u = ('https://en.wikipedia.org/w/api.php?action=query&list=search&format=json'
         '&srlimit=1&srsearch=' + urllib.parse.quote(q))
    r = get(u)
    hits = r.get('query', {}).get('search') or []
    return hits[0]['title'] if hits else None

def summary(title):
    sm = get('https://en.wikipedia.org/api/rest_v1/page/summary/'
             + urllib.parse.quote(title.replace(' ', '_'), safe='_'))
    if sm.get('type') == 'disambiguation': return None
    ext = (sm.get('extract') or '').strip()
    url = sm.get('content_urls', {}).get('desktop', {}).get('page')
    if ext and url: return {'t': sm.get('title'), 'd': ext[:600], 'u': url}
    return None

def resolve(name):
    for q in queries(name):
        try:
            title = fulltext(q)
            if not title: continue
            val = summary(title)
            if val: return name, val
        except Exception:
            time.sleep(1)
    return name, None

done = 0
with ThreadPoolExecutor(max_workers=8) as ex:
    for name, val in ex.map(resolve, todo):
        done += 1
        if val: wiki[name] = val
        if done % 200 == 0:
            print(f'{done}/{len(todo)} total_resolved={len(wiki)}', flush=True)
            json.dump(wiki, open(f'{APP}/frontend/data/wiki.json', 'w'), ensure_ascii=False)
json.dump(wiki, open(f'{APP}/frontend/data/wiki.json', 'w'), ensure_ascii=False)
print(f'PASS2 DONE {done}, total resolved {len(wiki)} of {len(names)}')
missing = [n for n in names if n not in wiki]
json.dump(missing, open(f'{APP}/frontend/data/_unresolved.json', 'w'), ensure_ascii=False, indent=0)
print('unresolved list written:', len(missing))
