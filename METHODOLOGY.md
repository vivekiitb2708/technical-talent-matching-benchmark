# Evaluation methodology

## Scope and data

This benchmark evaluates recommendations for fictional developers, not applicants. Ten role families: frontend, backend, full-stack, DevOps, data engineering, machine learning, mobile, cloud, security and QA automation. Each role family has five templated profile variants and three job levels (junior, mid, senior). Years thresholds are illustrative choices (0/2/5), not universal industry standards. Senior roles require synthetic leadership evidence. Each profile includes a declared target level; target level is not inferred from age, identity or years.

`data/profiles.json` has ID, title, domain, level, target_level, years (nullable), skill evidence, portfolio descriptions and leadership boolean. `data/jobs.json` has ID, title, domain, level, minimum years, required and preferred skills and leadership requirement. Skills are exact strings from a small role taxonomy; aliases and transferable competencies are not automatically expanded. Supported means supported by the fictional fixture design; it does not mean independently verified from a real portfolio. `data/judgments.json` records grades and reasons for five jobs for each of 20 practitioner/lead queries. `data/edge_cases.json` has 50 explicit profile perturbations and expected flags.

## Rubric

- Technical evidence (35 points): average over required skills. Supported = 1, claimed = 0.35, not documented = 0. The latter is not proof of inability.
- Seniority (25): 60% minimum experience ratio (capped at 1; unknown = 0.4) and 40% level alignment. Level alignment = max(0, 1 − 0.5 × absolute level distance) from stated target. If target absent, only below-target level is penalized. These numerical choices are illustrative.
- Domain (15): exact domain equality. This deliberately misses transferable skills.
- Portfolio (15): capped count of two project descriptions within matching domain; a proxy, not project quality verification.
- Preferred (10): same evidence weighting as technical skills; no preferred requirements yields full credit.

Each weighted component is rounded to two decimals, then summed. The score is a descriptive heuristic (0–100), not probability or a hiring threshold.

Status logic: known years below stated minimum => `documented_gap`; otherwise any required evidence, unknown years, leadership or seniority flag => `needs_review`; otherwise `meets_documented_requirements`. The last status does not guarantee job suitability. The ranking sorts by status, then score descending, then job ID. No automated rejection; every job remains in the displayed ranking. The baseline uses fraction of mentioned required skills, count of mentioned preferred skills and job ID; it does not consider evidence quality, target, leadership or years.

## Reference labels and metrics

Relevance grade 0 = unsuitable for this designed scenario; 1 = weak; 2 = plausible; 3 = strong. The 100 grades are design-authored alongside synthetic fixture templates, not independently collected. Two query profiles per domain; five judged roles per query. The same designed cases informed the scoring refinement. There is no held-out set. To avoid equating unjudged roles with irrelevance, restrict the ranked list to judged IDs before evaluating at K=3. Grade ≥2 is binary relevance for precision, recall and MRR.

- Precision@K = relevant results in top K / number returned (up to K).
- Recall@K = relevant results in top K / all relevant results in the judged pool.
- NDCG@K = DCG / ideal DCG; gain = 2^grade − 1, logarithmic rank discount log2(rank + 1).
- MRR@K = reciprocal rank of first relevant result within K, or 0 if none.
- Catalog diagnostics at K=5 use all 30 roles, flagging required evidence gaps, below-minimum years, seniority gaps and any review/gap. Report rates over top 5 and macro-average across all 50 profiles. These diagnostics are rubric-derived rather than independent gold metrics.

External rankings must contain all 30 unique job IDs for each supplied profile. For apples-to-apples external comparisons, filter `query_metrics` and `profile_metrics` in `benchmark.json` to the same profile IDs for each method before averaging. No external model was queried for the included baseline.

## Seeded challenge cases

Each of the ten senior-domain profiles is altered in five ways: required skill claimed only, required skill undocumented, unknown duration, duration below minimum, leadership undocumented. A check passes if the expected flag is present. Tests also cover input validation, evidence handling, metrics, deterministic outputs, report integrity and external ranking validation. These are designed checks, not random real-world failure rates.

## Improvements to pursue

Independently annotate a broader held-out pool with multiple reviewers, quantify inter-rater agreement and uncertainty, expand skill aliases and evidence citations, document model provenance and prompt versions, compare stronger ranking baselines, assess non-overlapping domains and include reviewer calibration. Use only appropriate consented data; do not make automated employment decisions.
