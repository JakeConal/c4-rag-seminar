# Presentation source and run of show

`slides.pdf` uses the original **nine-slide, 16:9 deck**, restored from the archived Git tree at `8437dcc9d171e52dd806dc7115c626655b327577` (before the presentation expansion). Its SHA-256 is `84106d2f12b9e7c47110b82d8849e4781f7431b2f75962695d8279e2186712c0`, matching the historical record in `results/verification/artifacts.json`.

[TALK.md](../TALK.md) follows these nine pages. It preserves the full Vietnamese explanations, three speaking assignments, saved-log demo and twelve Q&A answers. RAG context and encoder explanations share slide 2; metric definitions and the spoken A/B example share slide 4; limitations and recommendations share slide 9. Reproducibility, follow-up experiments and sources remain preparation notes, not additional PDF pages. No fixed-duration narration target is imposed.

| Slide | Content | Speaker |
| --- | --- | --- |
| 1 · Topic and question | RAG, chunking and reranking; why retrieval failure hides evidence; question and headline numbers | Dương Khánh Khải Hưng |
| 2 · One candidate pool, two rankings | RAG context, shared vector top 50, baseline versus cross-encoder, five distinct parents | Hưng |
| 3 · Chunk boundaries affect what ranks | 192/32 windows, overlap, context and alternative splitters | Hưng |
| 4 · Five paired passes on SciFact | Dataset, machine, controls, timing and metric definitions; A/B example spoken only | Nguyễn Minh Hiếu |
| 5 · How do the top-five ranks change? | MRR@5, recall@5, point changes, pass ranges and first-hit regressions | Hiếu |
| 6 · What does reranking cost per query? | Baseline, treatment and paired added p50/p95; median and range over passes | Hiếu |
| 7 · Inspect the ranks behind the means | Claims 5, 535 and 132; missing candidates; terminal demo; spoken pool ceiling | Hiếu |
| 8 · What changes with shorter windows? | 192 vs. 96 tokens; fixed absolute overlap; vector quality and matrix storage | Huỳnh Thái Toàn |
| 9 · Use a measured retrieval budget | Recommendation, candidate coverage, limitations and validation on the target workload | Toàn |

## Recording versus live presentation

Use slides 1–9 and their narration in TALK.md. Prepare claim 5's saved rankings before the demonstration on slide 7. The old deck has no separate workflow diagram, parent-deduplication example, A/B metric diagram, Better/Same/Worse table, limits slide or appendix cards; the script explains these concepts verbally without pointing to absent graphics. Do not read setup commands or preparation notes as part of the presentation.

All three members should be able to explain the complete study. Neither the slide count nor a written script establishes that a completed recording meets the rubric.


## Regenerate the PDFs

Run from the repository root after `make setup`. The separate PDF environment uses pinned packages and hashes. [ReportLab 4.4.4](https://pypi.org/project/reportlab/4.4.4/) · [markdown-it-py 4.0.0](https://pypi.org/project/markdown-it-py/4.0.0/) · [PyMuPDF 1.26.6](https://pypi.org/project/pymupdf/1.26.6/)

```bash
.cache/uv-bin/uv venv --python .venv/bin/python --allow-existing .cache/docs-venv
.cache/uv-bin/uv pip sync --python .cache/docs-venv/bin/python --require-hashes --only-binary :all: requirements-docs.txt
.cache/docs-venv/bin/python -m scripts.render_seminar --results results/20261121T122915162545Z
```

The renderer lays out [REPORT.md](../REPORT.md) as `report.pdf` and reads the primary run's environment, aggregate, candidate map, first run, and supplemental chunking summary to populate `slides.pdf`. It also saves source paths and displayed-value rounding in `presentation-values.json` in the result directory. The worked metric example is explicitly illustrative; measured results remain sourced from the saved observations. After adding the repository URL, run `.cache/docs-venv/bin/python -m scripts.render_seminar --report-only` to refresh the report PDF.

To refresh only the deck, use `.cache/docs-venv/bin/python -m scripts.render_seminar --results results/20261121T122915162545Z --slides-only`. This leaves the report PDF untouched.

The default output is the original nine-page layout. The optional `--expanded-slides` flag retains the 16-page layout if explicitly needed later; it overwrites `slides.pdf`, so omit it for the current presentation. Regeneration in the tested environment matches the historical nine-page PDF's text and rendered pixels, although compressed PDF bytes can differ across environments. Repeated generation in the same environment was deterministic.

The report uses a separate single-column research-paper layout. Its format research and adaptation notes are in [REPORT-FORMAT.md](REPORT-FORMAT.md); the required author font and license are tracked under `assets/fonts/`.
