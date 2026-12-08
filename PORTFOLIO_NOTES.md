# Portfolio, resume and interview notes

## Portfolio card

**Technical Talent Matching & Recommendation Benchmark** — A synthetic technical job recommendation evaluation lab with evidence-aware candidate–role scoring, seniority checks, ranking metrics, structured rationales and an interactive dashboard. Evaluates 1,500 synthetic profile–job pairs with 100 automated tests.

Stack: Python, JSON, CSV, HTML, CSS, JavaScript, unittest, GitHub Actions configuration.

Repository slug: `technical-talent-matching-benchmark`. Add verified repository and demo links after publication.

## Resume wording — use only after personal review and validation

- Implemented and reviewed an evidence-aware technical job recommendation benchmark covering 50 synthetic developer profiles, 30 roles and 1,500 candidate–job comparisons.
- Evaluated recommendation rankings with Precision@3, Recall@3, NDCG@3 and MRR@3; generated structured rationales and flags for mandatory skill evidence, experience and seniority gaps.
- Validated 50 seeded edge scenarios within a 100-test local automated suite; developed an interactive dashboard for inspecting evaluations and exporting JSON/CSV reports.

Do not present generated artifacts as entirely independently authored if they were AI-assisted. Be ready to explain, modify and reproduce every component. Do not claim recruitment clients, hiring experience, independently labeled data or live LLM results from this project.

## Interview practice

**Why separate mandatory requirements from the weighted score?** A high aggregate score can conceal a documented constraint gap. Expose status and flags independently and rank by status before score; unresolved evidence requires review rather than automatic rejection.

**What is the difference between claimed and supported skills?** A claimed skill has no supporting evidence in the fictional fixture; supported skill has designated evidence. A skill not mentioned may still exist. The rubric distinguishes these conditions and avoids overstating certainty.

**Why NDCG?** It rewards highly relevant roles appearing near the top and handles graded relevance. Precision and recall treat grades >=2 as relevant; NDCG captures ordering and graded utility. Restrict to the five judged jobs for each query instead of assuming the others are irrelevant.

**Why did the rubric achieve 1.0 NDCG?** The dataset is intentionally templated and the design-authored labels informed rubric refinement, so the result demonstrates alignment with this fixture, not generalization. Independent labels and a held-out test are necessary before claiming quality improvements.

**What did not improve?** Required-evidence-gap rate increased from 75.2% to 79.2% among the top five. The rubric favored fewer known experience/seniority gaps, while the catalog was sparse for many fictional profiles. This demonstrates the trade-off; investigate abstention and better relevance coverage instead of claiming universal superiority.

**What if a new model supplies incomplete rankings?** The audit validates completeness and uniqueness before computing metrics. Missing or extra IDs should be reported as input errors, not silently imputed.

**How do you ensure consistency?** Freeze rubric versions, record examples and rationales, validate inputs, use deterministic ranking and tests, then use independent reviewer calibration and adjudication in a future real evaluation.

**Do you have three years of technical recruitment experience?** Do not imply the project substitutes for professional experience. Explain your actual background, the skills shown by this benchmark, and what you learned while independently testing and reviewing it.
