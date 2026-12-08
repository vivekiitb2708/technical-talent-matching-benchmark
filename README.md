# Technical Talent Matching & Recommendation Benchmark

**TalentMatch — an evidence-aware evaluation lab for technical job recommendations**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB)](https://www.python.org/) ![Synthetic data](https://img.shields.io/badge/data-synthetic-176c68) [![Local test report](https://img.shields.io/badge/local%20tests-100%20passed-176c68)](reports/test_results.txt)

A reproducible, synthetic benchmark for assessing whether job recommendations align with documented developer skills, role requirements, experience and stated seniority preferences. Built as a portfolio evaluation prototype, not an automated recruitment decision system.

**Dashboard:** open [`docs/index.html`](docs/index.html) locally, or enable GitHub Pages as described in [DEPLOYMENT.md](DEPLOYMENT.md). No server, API key, account or runtime dependencies are necessary.

**Website:** [GitHub Pages dashboard](https://vivekiitb2708.github.io/technical-talent-matching-benchmark/) (available after Pages is enabled).

## What the project demonstrates

- Structured candidate–role comparisons across 10 engineering domains and three seniority levels.
- Separation of required and preferred skills; supported, claimed and undocumented evidence.
- Review flags for missing evidence, insufficient or unknown experience, leadership evidence and seniority gaps.
- Weighted scores with written rationales, deterministic tie-breaking and transparent status-first ranking.
- Ranking evaluation against a small designed reference set: Precision@3, Recall@3, NDCG@3, and MRR@3.
- Audit of supplied external recommendation rankings, without claiming external model results.
- Interactive explorer, side-by-side rankings, result charts, edge-case inspection and JSON/CSV exports.

## Dataset and locally measured results

| Component | Count |
|---|---:|
| Fictional developer profiles | 50 |
| Fictional job descriptions | 30 |
| Evaluated profile–job pairs | 1,500 |
| Designed reference judgments | 100 (20 queries × 5 jobs) |
| Seeded edge scenarios | 50 |
| Local automated unit tests | 100 passed |

| Metric | Keyword baseline | Evidence-aware rubric |
|---|---:|---:|
| NDCG@3 (judged pool) | 0.839575 | 1.000000 |
| Precision@3 (judged pool) | 0.833333 | 0.833333 |
| Recall@3 (judged pool) | 1.000000 | 1.000000 |
| MRR@3 (judged pool) | 1.000000 | 1.000000 |
| Documented experience below minimum @5 (catalog) | 20.4% | 0.0% |
| Seniority gap @5 (catalog) | 24.8% | 4.0% |
| Required skill evidence gap @5 (catalog) | 75.2% | 79.2% |
| Any review or gap @5 (catalog) | 79.2% | 79.2% |

All 50 seeded checks detected the expected flag. The higher evidence-gap rate is a trade-off, not hidden. Results are derived from templated fictional profiles and design-authored relevance labels, not independent human annotations, real hiring outcomes or an external LLM. The rubric was refined on this same designed benchmark; perfect NDCG is not held-out validation. Gap diagnostics are computed by the same rubric used for ranking. The keyword baseline is intentionally simple and ignores evidence levels and seniority. See [METHODOLOGY.md](METHODOLOGY.md) for formulas and limitations.

Run the optional browser smoke test below to generate dashboard and results screenshots.

## Run locally

Python 3.10 or later; standard library only. From the repository root:

```bash
python -m talentmatch.fixtures
python -m talentmatch.benchmark
python -m unittest discover -s tests -v
python build_site.py
```

Open `docs/index.html` in a browser. Alternatively, serve the website:

```bash
python -m http.server 8000 --directory docs
```

Navigate to `http://localhost:8000`. Python is not required simply to open the generated HTML.

### Audit external rankings

Supply a JSON object mapping synthetic profile IDs to complete, unique permutations of the 30 job IDs. This is an example of the format, not a real model run:

```bash
python -m talentmatch.benchmark --external examples/external_rankings.json --out reports/external
```

The sample input is a catalog-order ranking for one profile. Replace it with actual model rankings if you run an external model yourself, and document model/version, prompt, parameters, date, and raw outputs separately. External metrics are computed only for profiles supplied; compare methods on matched query subsets, not unequal denominators.

### Optional browser check

The included Playwright script is optional developer tooling, not a runtime dependency:

```bash
python -m pip install playwright
python -m playwright install chromium
python scripts/browser_smoke.py
```

The local checks used system Chromium with `CHROMIUM_PATH` set and loaded the generated HTML through `set_content` because direct file navigation was restricted in the test environment. See [browser test log](reports/browser_checks.txt).

## Architecture

```mermaid
flowchart LR
    A[Synthetic profiles and jobs] --> B[Evidence-aware rubric]
    A --> C[Keyword baseline]
    B --> D[Match scores and review flags]
    C --> E[Baseline ranking]
    D --> F[Ranking and gap audit]
    E --> F
    G[Designed reference judgments] --> F
    H[External ranking JSON - optional] --> F
    F --> I[JSON and CSV reports]
    I --> J[Static interactive dashboard]
```

```text
technical-talent-matching-benchmark/
├── talentmatch/              # fixture generator, scoring, ranking and reporting
├── data/                     # synthetic JSON fixtures and reference judgments
├── tests/                    # 100 automated tests including 50 seeded edge cases
├── examples/                 # sample external ranking format
├── website/template.html     # editable HTML, CSS and JavaScript
├── docs/index.html           # generated standalone GitHub Pages website
├── reports/                  # actual run results, CSV and logs
├── scripts/browser_smoke.py  # optional browser checks
├── .github/workflows/ci.yml  # Linux/Windows Python test matrix
├── build_site.py             # embed reproducible benchmark data into website
├── METHODOLOGY.md
├── DEPLOYMENT.md
└── PORTFOLIO_NOTES.md
```

## Responsible use

No personal candidate data, scraped resumes or protected characteristics. Never infer inability from undocumented evidence; human review is necessary. A compatibility score is not a probability of success. This project is not affiliated with any recruitment platform, is not validated for consequential hiring, and should not be used to accept or reject real applicants. Expand to independently annotated, representative evaluation data and obtain appropriate review before considering real-world use.
