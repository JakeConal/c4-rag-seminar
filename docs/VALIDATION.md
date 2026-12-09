# Validation — 2026-11-21

Current presentation: the original **nine-page** `slides.pdf` was restored on December 9, 2026. TALK.md and the default slide renderer follow that layout. Older expanded-deck checks below are historical; see the restoration entry at the end for current validation.

## Tests and real environment

- `make test`: **16 tests passed** after the independent review. They cover recall/rank formulas, parent collapse, window coverage, paired latency, raw-score reconstruction, incomplete/changed run rejection, and submission-check false positives. Output: [tests.log](../results/verification/tests.log).
- `make smoke`: standard-Python synthetic logging/replay check. Fixtures are ignored under results/smoke and are not scientific evidence.
- `python3 -m compileall -q ragstudy scripts tests` and `bash -n scripts/bootstrap.sh`: passed.
- The real CPU environment imports successfully and executes a CPU tensor; all 34 installed packages match the hash lock. See [environment evidence](ENVIRONMENT.md) and [resolved versions](../results/environment/requirements.resolved.txt).

## Fresh-clone study

Source commit: `a3d85f5`. Created a new local clone and a new virtual environment. Only verified download caches were shared with the original working directory. An optional offline-only setup attempt missed one cached wheel. The documented network-enabled `make setup` then succeeded; preparation and measurement used the pinned local inputs offline.

Commands: `make setup`, `make prepare`, `make study`.

Preparation regenerated the same JSON bytes from 5,183 documents, producing 12,434 chunks and 300 labeled test queries. Prepared-data SHA-256: `e03460dc22c768f7e2be4c545f5ec13ee3585b884a1aa8ad55da7fb56f38d231`.

All five complete primary passes are saved in [the official run directory](../results/20261121T122915162545Z/). Each pass contains both arms for every query. No paid inference API, GPU, query-result cache or fixture prediction was used.

`make replay RESULTS=results/20261121T122915162545Z` succeeded with standard Python. Output: [replay.log](../results/verification/replay.log). It reconstructed all document rankings from raw scores and reproduced the stored summary.

The independent [review](REVIEW.md) checked every per-pass metric and all across-pass statistics, all query texts/judgments, source/model hashes, and mirrored raw files. Quality is identical across passes; latency spread is measured from the five real passes. The shared top-50 pools always contain at least five parents, so the baseline gives the exact first five vector-ranked parents.

## Scope

The full `make study` pipeline exited 0, including the separate 96/32 window comparison. Standard-Python secondary replay succeeded; output is in [chunk-replay.log](../results/verification/chunk-replay.log). This comparison is vector-only quality and matrix storage analysis. Its single deterministic pass is not a latency result or a reranker interaction study.

Publication, all-member recording, public-link access and final self-assessment calibration require their own completion checks; local PDFs or a draft archive do not establish those facts.

## Expanded presentation — 2026-11-26

The regenerated `slides.pdf` contains twelve core slides and four appendix slides at 960 × 540 points. Visual inspection covered all sixteen pages; the text bounds fit the pages, the metric example matches the narration, and the displayed scientific values and cases agree with the saved observations. The deck's six source cards contain clickable links. The renderer's `--slides-only` mode leaves the three-page report untouched and produces identical PDF bytes on repeat; `presentation-values.json` is unchanged.

The main narration contains approximately 916 spoken words across all three named speakers. The 7:45 schedule allows a prepared log demonstration; it remains a rehearsal target rather than a verified video duration. The separate live extension and Q&A notes are excluded from the short recording. The three-case terminal snippet in TALK.md executed successfully for claims 5, 535 and 132. All sixteen existing tests pass. Final recording and public repository access remain pending.

## Public repository verification — 2026-11-26

Published at https://github.com/JakeConal/c4-rag-seminar. An unauthenticated GitHub API request confirmed public visibility. A fresh HTTPS clone with credential helpers disabled succeeded, then standard-Python replay passed for both the primary study and the supplementary chunk comparison. This verifies public access and the published logs; no new inference or latency measurement was performed. GitHub Actions run 45785146027 passed the existing offline checks for publication commit 81a64ac. Write invitations to Toanapr and XuXinhNo1 are pending acceptance. The recording remains pending.

## Report revision — 2026-11-26

The enriched report retains three A4 pages, with a research abstract, explicit protocol and metric definitions, primary and supplementary tables, query-level failure analysis, limitations and references. Visual inspection and PDF text-bound checks passed; repeated rendering produces identical bytes. Relative evidence links resolve to public GitHub URLs in the standalone PDF. The report's additional any-hit counts were recomputed from `run-01.json` and `chunk-map.json`: 61 reranked misses comprise 32 missing candidates and 29 ordering failures; 25 claims gain their first top-five hit and 10 lose all such hits. These counts are distinct from the existing MRR/recall change counts. No scientific run was replaced or repeated.

## Research-paper format — 2026-11-26

Applied the source-backed decision in [REPORT-FORMAT.md](REPORT-FORMAT.md). The final report has three pages, correct Unicode author names, all six numbered sections, two captioned tables and four separate bibliography entries. Visual inspection covered the rendered pages; text-bound and deterministic-regeneration checks passed. Metric definitions and aggregation now appear in Methods; the measured result tables and failure analysis are preserved. The renderer uses a bundled licensed font for author names and built-in PDF fonts for the body. The automated readiness checker still identifies only the pending recording URL.

## Presentation script expansion - 2026-12-09

Replaced the overlapping English/Vietnamese and rehearsal/recording scripts with one authoritative `TALK.md`: full Vietnamese explanations for 12 core slides and 4 appendix slides, three speaker assignments, explicit per-slide guidance, one saved-log demonstration, twelve Q&A answers, a glossary and a data sheet. The script deliberately has no fixed-duration plan; it is written for completeness, and any recorded version still needs a timed check against its own limit. The four removed variants (`TALK.vi.md`, `TALK.full.vi.md`, `TALK.record.vi.md`, `TALK.record.vi.txt`) are superseded by this file. All displayed numbers were checked against `presentation-values.json`; the readiness checker passes every automated check except the pending recording URL.

## Original nine-slide deck restored — 2026-12-09

Recovered the original PDF from commit `8437dcc9d171e52dd806dc7115c626655b327577` in the Git objects stored inside `dist/23120045-23120124-23120175_DRAFT.zip`. The archive's top-level PDF was already expanded; the older Git tree held the actual nine-page deck. Its SHA-256 exactly matches the historical `results/verification/artifacts.json` value: `84106d2f12b9e7c47110b82d8849e4781f7431b2f75962695d8279e2186712c0`. No Git reset, history replacement or report rollback was performed.

TALK.md now has exactly nine numbered slide sections and nine narration/instruction blocks. Speaker assignments return to Hưng 1–3, Hiếu 4–7 and Toàn 8–9; the log demonstration is on slide 7. Full conceptual explanations and limitations are retained. The A/B metric example is spoken during slide 4, while former appendix material remains unnumbered preparation notes. All numbered slide references are within 1–9.

The renderer now defaults to the historical nine-page layout; `--expanded-slides` explicitly selects the preserved 16-page layout. With the hash-locked documentation dependencies, both layouts render with text inside page boundaries. Every regenerated compact page matches the restored PDF's extracted text and rendered pixels. Repeated compact output is byte-identical in the same environment; its compressed bytes differ from the historical artifact across environments, so the checked-in PDF remains the exact recovered artifact. `report.pdf` was unchanged. The display-value JSON's content was unchanged; the exporter converted its line endings on Windows, so its original LF bytes were restored after the checks.

PDF files are explicitly marked binary in `.gitattributes`: the restored PDF contains ASCII-encoded streams, which otherwise caused Git on Windows to treat it as text and consider line-ending conversion. The binary attribute protects the exact PDF bytes and its cross-reference offsets.

Both new renderer-selection tests passed. The full test run passed 17 of 18 tests; the existing submission test fails on Windows because it expects `results/experiment` while `measured_directories` returns `results\\experiment`. This path-separator issue is unrelated to slide selection and was not changed in this task. No new model inference or latency measurement was run.
