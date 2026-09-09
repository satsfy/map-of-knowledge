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
- `frontend/js/philosophy.js` is the field-map renderer, a different shape of view over a different shape of data (see The field maps below). It registers `window.loadPhilosophy` and `app.js` dispatches to it.
- `backend/main.py` is the whole backend: static file serving plus `/healthz`. No auth, no DB. It reads `fieldmaps.json` at import and adds one route per field map, so a new one needs no Python change.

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

## The field maps

The catalogue tabs all file knowledge as a tree. Some fields are not shaped like a tree, and get their own map instead. The "Field maps" dropdown in the topbar lists them; `frontend/data/fieldmaps.json` is the registry, one row per map with its `path`, data `file` and `kind`. Adding a map means writing the data, adding the row, and teaching `app.js` about the `kind` if it is a new one.

### Philosophy

`/philosophy` is a chronological tech tree over 450 books, from the Maxims of Ptahhotep to the Age of Surveillance Capitalism. Time runs left to right on a piecewise scale, one lane per field of philosophy, and an edge means the later work read the earlier one. Every work carries a `why`, the condition in the world that produced it at that moment rather than three centuries earlier, which is the column the map exists for.

The header is the whole timeline squeezed into the pane width. Click or drag it to jump to a period, and the lit box shows where you are. The lane names ride the horizontal scroll in a fixed left column, era names ride it inside their own band. Clicking a work lights its ancestry three generations back and its descendants two forward; hovering one lights its immediate neighbours. `Compact` halves the row height by dropping to a single title line. `#p/<work-id>` deep-links a work.

`scripts/build_philosophy.py` holds the whole dataset as source and emits `frontend/data/philosophy.json`. It refuses to write if an influence names a work that does not exist, or one that comes later in time, or if a work has no `why`. Regenerate after editing:

```bash
python3 scripts/build_philosophy.py
```

The lanes, the eras and the px-per-year of each stretch of time all live at the top of that script. Widening a stretch spreads its works out horizontally and usually removes a row of vertical stacking.

### Statecraft

`/statecraft` is the same kind of tree over 385 works, from the Maxims of Ptahhotep to the current papers on machine persuasion. Where the philosophy map asks what people thought, this one asks how a population gets made: law codes, mirrors for princes, monastic rules, school statutes, cameralist manuals, propaganda handbooks, intelligence doctrine and surveillance prospectuses. The lanes are instruments rather than fields of enquiry, twelve of them, from rule and reason of state through to machines and the digital order.

`scripts/build_statecraft.py` holds the dataset and emits `frontend/data/statecraft.json`, with the same validation as the philosophy build, no dangling influences, none pointing forward in time, no work without a `why`.

```bash
python3 scripts/build_statecraft.py
```

### Spirituality

`/spirituality` covers 250 works across every major tradition, from the Pyramid Texts to the current literature on psychedelics and machine consciousness. Scriptures, creeds, commentaries, rules of life, liturgies, mystical treatises, grimoires and polemics, plus the modern scholarship that studies all of it from outside. The lanes are kinds of work rather than religions, so a Buddhist commentary and a Lutheran one sit in the same lane and the traditions are a colour filter across the top.

It is not written from inside any one tradition and does not pretend the traditions agree. Where a text is a forgery, a fabrication or a later attribution, the `why` says so.

```bash
python3 scripts/build_spirituality.py
```

### Economics

`/economics` covers 281 works, from Hesiod's Works and Days to the current arguments about trade imbalances and carbon prices. Household manuals, tax treatises, bullion pamphlets, systems of political economy, marginalist theory, national accounts, econometrics, growth models, and the heterodox literature that keeps arguing the whole apparatus measures the wrong thing. The lanes are kinds of question rather than schools, thirteen of them, from value and money through to method and behaviour, with the school as a colour filter.

```bash
python3 scripts/build_economics.py
```

### Sociology

`/sociology` covers 159 works, from Ibn Khaldun on group feeling to the current work on algorithmic administration of the poor. Solidarity and anomie, slums and suburbs, bureaucracy, deviance, race, gender, movements and networks. Thirteen lanes, by kind of question rather than by school, with the school as a colour filter.

```bash
python3 scripts/build_sociology.py
```

### Anthropology

`/anthropology` covers 119 works, from Herodotus on Egypt to the current arguments about ontology and indigenous refusal. Traveller reports, evolutionist ladders, fieldwork monographs, kinship algebra, structural analyses of myth, medical and linguistic work, archaeology, and the reckoning with the colonial conditions that made the fieldwork possible.

```bash
python3 scripts/build_anthropology.py
```

### Psychology

`/psychology` covers 137 works, from Aristotle on the soul to the replication projects. Psychophysics, conditioning, case histories, intelligence testing, cognitive models, brain lesions, attachment, heuristics, and the statistical reckoning of the last fifteen years.

```bash
python3 scripts/build_psychology.py
```

### Geography and demography

`/geography` covers 115 works, from Anaximander's map to global forest monitoring. Measurements of the earth, itineraries, projections, atlases, regional monographs, spatial models, life tables, censuses, epidemiological maps, climate reconstruction and the political ecology that asks who the description serves. Demography sits in the same map because the two subjects have shared their data and their arguments since Graunt.

```bash
python3 scripts/build_geography.py
```

### Communication and media

`/media` covers 111 works, from Gorgias to the current work on platform moderation. Rhetorics, print controversies, journalism codes, propaganda manuals, audience studies, semiotics, medium theory, political economy of ownership and the platform literature.

```bash
python3 scripts/build_media.py
```

All the maps are rendered by `frontend/js/philosophy.js`, since `kind` is `timeline` for each. A timeline dataset can set `meta.gutter` to name what its lanes are; the philosophy map leaves it unset and gets the default. Lane keys are unique across all the datasets so each map's hues can be defined once in `app.css`.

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
