# Data licenses

The code is MIT, see [LICENSE](LICENSE). The datasets under `frontend/data/` and the raw captures under `scripts/` come from different places and do not all carry the same terms. This file records what applies to each.

## Authored here, CC0 1.0

`frontend/data/knowledge.json`, to the extent it is my own work. That means the branch, division and group structure, the placement decisions, the editorial notes and the cross-links. Dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). No attribution required, though it is welcome.

Field names inside that file which were imported from the catalogues below keep whatever terms those catalogues carry. Each imported field is identifiable by its entry in the file's `urls{}` map.

`frontend/data/philosophy.json` and `frontend/data/fieldmaps.json` are also entirely my own work under the same [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The selection of works, the dating, the field assignments, the lines of influence and every line of the `why` column are written here, not copied from anywhere. Titles, authors and dates are facts and carry no copyright of their own. Nothing in that file is derived from the catalogues below.

## arXiv, CC0 1.0

`frontend/data/arxiv.json`. The category taxonomy and the category descriptions are arXiv metadata, and arXiv dedicates all metadata to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Free to reuse.

## Wikipedia, CC BY-SA 4.0

`frontend/data/wiki.json` holds article titles, lead extracts and canonical URLs from the English Wikipedia. Wikipedia text is [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), so reusing this file means crediting Wikipedia and its contributors and releasing your version under the same license. Every entry keeps the canonical article URL, which is where the authorship history lives.

## MSC 2020, CC BY-NC-SA 4.0

`frontend/data/msc.json` reproduces the labels of the Mathematics Subject Classification 2020, published jointly by [zbMATH Open](https://zbmath.org) and [Mathematical Reviews](https://mathscinet.ams.org) under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Those terms follow the derivative, so attribution, non-commercial use only and share-alike.

This is the only non-commercial clause in the repository. To reuse everything else commercially, delete `frontend/data/msc.json` and the `msc` row from `frontend/data/datasets.json`. Nothing else depends on it.

## ACM CCS, JEL, PhilPapers, SSRN

`frontend/data/acm.json`, `jel.json`, `philpapers.json` and `ssrn.json`, plus the raw captures `scripts/acm_raw.json`, `scripts/ssrn_raw.json` and `scripts/pp_nested.json`.

These carry category labels and links back to the source pages. No prose from those sites is copied. None of the four publishes an open license for its taxonomy, so the labels stay theirs. The ACM Computing Classification System belongs to the ACM, the JEL codes to the American Economic Association, the topic tree to PhilPapers and the subject areas to SSRN. I claim nothing over them and make no representation about your reuse of them. The arrangement, and the scripts that produced these files, are MIT.
