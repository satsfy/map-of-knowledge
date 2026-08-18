"""Pass 3: gentle retry of unresolved fields. Passes 1-2 ran at 8 workers and hit
Wikipedia rate limits; obvious articles failed. 3 workers, paced, exponential backoff."""
import json, re, time, urllib.parse, urllib.request, urllib.error, os
from concurrent.futures import ThreadPoolExecutor

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {'User-Agent': 'map-of-knowledge/1.0 (personal knowledge map; renatobritto.professional@gmail.com)'}

data = json.load(open(f'{APP}/frontend/data/knowledge.json'))
names = []
for b in data['branches']:
    for dv in b['divisions']:
        for g in dv['groups']:
            for e in g['fields']:
                if isinstance(e, str): names.append(e)
                else: names.append(e['n']); names.extend(e.get('sub', []))
wiki = json.load(open(f'{APP}/frontend/data/wiki.json'))
todo = [n for n in names if n not in wiki]
print(f'pass3 targets: {len(todo)}', flush=True)

def get(url):
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                time.sleep(2 ** attempt * 2)
                continue
            return None
        except Exception:
            time.sleep(1 + attempt)
    return None

def queries(name):
    q = re.sub(r'\s*\([^)]*\)', '', name).replace('&', 'and').strip()
    out = [q]
    m = re.sub(r'\s+(research|studies|study|science)$', '', q, flags=re.I)
    if m != q: out.append(m)
    hm = re.match(r'^(.*?)\s+history$', q, flags=re.I)
    if hm: out.append('History of ' + hm.group(1))
    return list(dict.fromkeys(out))

def title_search(q):
    r = get('https://en.wikipedia.org/w/rest.php/v1/search/title?q=' + urllib.parse.quote(q) + '&limit=1')
    pages = (r or {}).get('pages') or []
    return pages[0]['key'] if pages else None

def fulltext(q):
    r = get('https://en.wikipedia.org/w/api.php?action=query&list=search&format=json&srlimit=1&srsearch=' + urllib.parse.quote(q))
    hits = ((r or {}).get('query') or {}).get('search') or []
    return hits[0]['title'] if hits else None

def summary(title):
    sm = get('https://en.wikipedia.org/api/rest_v1/page/summary/' + urllib.parse.quote(title.replace(' ', '_'), safe='_'))
    if not sm or sm.get('type') == 'disambiguation': return None
    ext = (sm.get('extract') or '').strip()
    url = (sm.get('content_urls') or {}).get('desktop', {}).get('page')
    if ext and url: return {'t': sm.get('title'), 'd': ext[:600], 'u': url}
    return None

def resolve(name):
    time.sleep(0.15)
    for q in queries(name):
        for finder in (title_search, fulltext):
            title = finder(q)
            if not title: continue
            val = summary(title)
            if val: return name, val
    return name, None

done = 0
with ThreadPoolExecutor(max_workers=3) as ex:
    for name, val in ex.map(resolve, todo):
        done += 1
        if val: wiki[name] = val
        if done % 100 == 0:
            print(f'{done}/{len(todo)} total_resolved={len(wiki)}', flush=True)
            json.dump(wiki, open(f'{APP}/frontend/data/wiki.json', 'w'), ensure_ascii=False)
json.dump(wiki, open(f'{APP}/frontend/data/wiki.json', 'w'), ensure_ascii=False)
missing = [n for n in names if n not in wiki]
json.dump(missing, open(f'{APP}/frontend/data/_unresolved.json', 'w'), ensure_ascii=False, indent=0)
print(f'PASS3 DONE, total resolved {len(wiki)}/{len(names)}, still missing {len(missing)}')
