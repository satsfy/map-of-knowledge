"""Resolve every field name to a Wikipedia article: title, one-paragraph extract, URL.
Output: frontend/data/wiki.json  {field: {t, d, u}}  (fields with no match are omitted)."""
import json, re, time, urllib.parse, urllib.request, os
from concurrent.futures import ThreadPoolExecutor

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {'User-Agent': 'map-of-knowledge/1.0 (personal knowledge map; renatobritto.professional@gmail.com)'}

data = json.load(open(f'{APP}/frontend/data/knowledge.json'))
names = [f for b in data['branches'] for dv in b['divisions'] for g in dv['groups'] for f in g['fields']]

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.load(r)

def clean(q):
    q = re.sub(r'\s*\([^)]*\)', '', q)          # drop parenthetical qualifiers
    q = q.replace('&', 'and')
    return q.strip()

def resolve(name):
    for q in dict.fromkeys([clean(name), clean(name).split(' — ')[0]]):
        try:
            s = get('https://en.wikipedia.org/w/rest.php/v1/search/title?q='
                    + urllib.parse.quote(q) + '&limit=1')
            pages = s.get('pages') or []
            if not pages: continue
            key = pages[0]['key']
            sm = get('https://en.wikipedia.org/api/rest_v1/page/summary/'
                     + urllib.parse.quote(key, safe=''))
            if sm.get('type') == 'disambiguation': return name, None
            ext = (sm.get('extract') or '').strip()
            url = sm.get('content_urls', {}).get('desktop', {}).get('page')
            if ext and url:
                return name, {'t': sm.get('title'), 'd': ext[:600], 'u': url}
        except Exception:
            time.sleep(1)
    return name, None

out, done = {}, 0
with ThreadPoolExecutor(max_workers=8) as ex:
    for name, val in ex.map(resolve, names):
        done += 1
        if val: out[name] = val
        if done % 250 == 0:
            print(f'{done}/{len(names)} resolved={len(out)}', flush=True)
            json.dump(out, open(f'{APP}/frontend/data/wiki.json', 'w'), ensure_ascii=False)
json.dump(out, open(f'{APP}/frontend/data/wiki.json', 'w'), ensure_ascii=False)
print(f'FINAL {done}/{len(names)} resolved={len(out)}')
