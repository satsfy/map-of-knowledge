# Map of Knowledge

Static map of the fields of knowledge, served by a small FastAPI app. No build step, no database.

## Run it locally

```bash
python3 -m venv venv
venv/bin/pip install -r requirements.txt
FORCE_HTTPS=0 venv/bin/uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload --reload-dir backend --reload-dir frontend
```

Then open http://127.0.0.1:8000

`--reload` restarts the server whenever a file under `backend/` or `frontend/` changes. Python edits take effect on the next request. Edits to HTML, CSS or JS need a browser refresh, and because the app sends no-cache headers a plain reload is enough, no hard refresh required.

`FORCE_HTTPS=0` matters locally, otherwise the middleware redirects to a https URL nothing listens on.

## Docker

```bash
docker build -t map-of-knowledge .
docker run --rm -p 8000:8000 -e FORCE_HTTPS=0 map-of-knowledge
```

## Environment

`FORCE_HTTPS=1` redirects http to https, keep it on behind a proxy and off locally. `PORT` defaults to 8000. There is no authentication.

## Layout

- `frontend/` is the whole site. `index.html`, `css/app.css`, `js/app.js` for rendering, the sidebar tree and the SVG cross-link arcs. Served under `/static/`.
- `frontend/data/knowledge.json` is the entire dataset (~8700 fields). The frontend fetches it at load; no content lives in JS or HTML.
- `frontend/data/wiki.json` is a generated sidecar mapping each field to its Wikipedia article (title, extract, canonical URL), fetched from the Wikipedia API by `scripts/wikifetch.py`. Fields without a confident article match get a Wikipedia search link in the UI instead, so links never break. Regenerate after adding fields: `venv/bin/python scripts/wikifetch.py`.
- `backend/main.py` is the whole backend: static file serving plus `/healthz`. No auth, no DB.

In the search box, Enter jumps to the first match and each further Enter advances through matches, looping. ArrowUp or Shift+Enter goes backward.

## Dataset tabs

The topbar has one tab per dataset, registered in `frontend/data/datasets.json`. The house map is the default; the others are scraped classification systems, each field linking back to its page on the source site:

- `arxiv.json` from [arxiv.org/category_taxonomy](https://arxiv.org/category_taxonomy) via `scripts/scrape_arxiv.py` (155 categories with official descriptions, links to listing pages)
- `philpapers.json` from [philpapers.org/browse/all](https://philpapers.org/browse/all) via `scripts/scrape_philpapers.py` (~7400 categories, links to category pages)
- `ssrn.json` from the SSRN browse tree via `scripts/build_ssrn.py` over `scripts/ssrn_raw.json` (~990 subject areas, links to browse pages). The raw tree has to be walked in a real browser because SSRN sits behind Cloudflare, by calling its treeview XHR endpoints from the page context.
- `msc.json` from the official [MSC_2020.csv](https://msc2020.org/MSC_2020.csv) via `scripts/scrape_msc.py` (6006 codes across 63 sections, links to zbMATH per code)
- `acm.json` from the ACM CCS flat view via `scripts/build_acm.py` over `scripts/acm_raw.json` (1786 concepts; the tree was extracted in a real browser since dl.acm.org is Cloudflare-gated; links to dl.acm.org topic pages)
- `jel.json` from the AEA's official [classificationTree.xml](https://www.aeaweb.org/econlit/classificationTree.xml) via `scripts/scrape_jel.py` (856 codes, links to the JEL guide anchors)

To add a dataset: produce a JSON file in the same schema, drop it in `frontend/data/`, add a row to `datasets.json`. An optional top-level `urls{}` maps field names to external pages, and `source{label, home}` names the origin.

## Data schema

Everything editable lives in `frontend/data/knowledge.json`:

```
branches[]           code, name, description, mode
  divisions[]        name (null = branch has no division level, e.g. 00)
    groups[]         name
      fields[]       plain strings, globally unique; an entry may instead be
                     {n, sub[]} to nest one further level of subfields
fields{}             per-field annotations, keyed by field name:
                     status (absent = settled | contested | emerging),
                     note, links[{to, dimension}]
urls{}               optional field -> external source page (used for
                     catalogue-imported fields; panel links there)
```

Every string exists in exactly one place. `links[].to` must name an existing field. Adding content means editing this one file; the renderer picks it up on refresh.

## The Concordance

The seven classification systems joined on concept identity, baked into the app in two places. Every selected field's panel shows where the other systems file it, and the "Compare the systems" control in the topbar opens the full view: per-concept side-by-side placements with source links, a battlegrounds index of the most-claimed concepts, and a pairwise overlap matrix. A placement's leaf name jumps to that dataset's own tab. `scripts/build_concordance.py` folds every node name of every dataset to a join key and emits `frontend/data/concordance.json`, every concept claimed by two or more systems with the full path each system files it under. The `/concordance` path and any `map2.*` hostname open the app on that view; `#c/<key>` deep-links a concept. Regenerate after editing any dataset: `python3 scripts/build_concordance.py`.

## License

Code is MIT, see [LICENSE](LICENSE).

The datasets are a mix. What I wrote is CC0. The rest is derived from third-party classification systems and keeps their terms, which range from CC0 (arXiv) through share-alike (Wikipedia) to non-commercial share-alike (MSC 2020). [DATA-LICENSES.md](DATA-LICENSES.md) goes file by file.
