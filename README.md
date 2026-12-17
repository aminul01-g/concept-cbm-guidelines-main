# Cross-fitted concept bottlenecks on Derm7pt: equivalence testing, folding sensitivity, and the filtered-pool effect

**Deliverables:** [Thesis report (PDF, 54 pp.)](Concept-CBM-Report-Overleaf/Concept-CBM-Final-Report.pdf) · [Journal manuscript (PDF, 17 pp.)](submission/manuscript/main.pdf) · [Supplementary material (PDF, 3 pp.)](submission/supplementary/supplementary_material.pdf) · [One-page research brief (PDF)](Concept-CBM-Research-Brief.pdf) · [Research profile showcase](RESEARCH_SHOWCASE.md)

> **One-line honest summary:** under cross-fitted training, a soft concept bottleneck
> is equivalent to a black box within ±0.03 AUROC in the pooled estimand on the filtered
> 534-case Derm7pt pool — not within ±0.02, not as a single model, and not on the
> unfiltered pool, where the gap widens and every AUROC falls. Hard bottlenecks trail
> under every protocol examined. The encoder, the folding scheme, the estimand, and
> the label-dependent pool filter each move the answer.

**Submission package:** `submission/` (audit, venue requirements, manuscript,
supplementary material, availability/ethics statements, validation report).
**Status:** technically complete; author declarations pending (see
`submission/SUBMISSION_CHECKLIST.md`). **No clinical use** — this is a measurement
study on public research data and supports no diagnosis, triage, or deployment.

## Abstract

Concept bottleneck models (CBMs) are often reported to match black-box accuracy, but
equivalence claims on Derm7pt rest on three unexamined choices: training the label
head on in-sample concept predictions, random folds although Derm7pt filename
prefixes are diagnosis-coded, and a label-dependently filtered case pool. We
preregistered a measurement study (frozen ResNet-50 and CLIP ViT-B/16 features;
logistic heads; repeated 5-fold CV) that (E1) compares in-sample (legacy) versus
cross-fitted label-head training, (E2) tests soft-CBM/black-box equivalence with
DeLong paired intervals against preregistered margins, (E3) repeats the contrasts on
the unfiltered 609-case pool, (E4) dissects folding via leave-one-prefix-out and a
prefix-permutation null, (E5) decomposes the value of each checklist concept, and
(E6) audits calibration. Cross-fitting slightly *lowered* AUROC, so the legacy
protocol was mildly optimistic. On the filtered pool the cross-fitted soft CBM
trailed the black box by −0.006 (ResNet-50) / −0.004 (CLIP) per single model; pooled
differences (−0.003/−0.004) establish equivalence at margin 0.03, not 0.02. Hard
bottlenecks trailed robustly (−0.054…−0.072). On the unfiltered pool the soft gap
widened to −0.020 (pooled) and oracle AUROC fell 0.957→0.924. Permuted prefixes
behaved like random folds, identifying prefix identity as the carrier of the grouping
effect. Cross-fitting rotated calibration slopes across 1.0 (ResNet-50 soft
0.68→1.23). "Mediation costs nothing" is defensible only in qualified form: soft
mediation, cross-fitted training, pooled estimand, filtered pool, margin 0.03.

## Research problem and objectives

Do soft/hard concept bottlenecks cost discrimination versus a black box on identical
frozen features — and does the answer survive corrected label-head training,
explicit equivalence margins, grouped folding, both estimands, and removal of the
label-dependent pool filter? Objectives (preregistered, E1–E6):
`research_audit/CYCLE2_PREREGISTRATION.md`.

## Main contributions

1. Paired cross-fitted estimate of the CBM mediation cost on Derm7pt (measurement contribution; no systematic-review novelty claim), paired against
   the legacy in-sample protocol on identical folds (E1).
2. Explicit DeLong/TOST equivalence testing at preregistered margins (0.05/0.03/0.02)
   instead of "no significant difference" language (E2).
3. Quantified filtered-vs-unfiltered pool contrast with exact reconstruction of the
   609-case pre-filter pool (E3).
4. Folding dissection (leave-one-prefix-out + prefix-permutation null) separating
   prefix identity from fold construction (E4).
5. Deterministic per-concept value decomposition of the 7-concept bottleneck (E5).
6. Calibration audit showing discrimination equivalence ≠ calibration equivalence (E6).

## Methodology in brief

Frozen ResNet-50/CLIP features (primary; CLIP artifact carries an unverified permissive-use assertion); DermLIP only as a
licence-restricted sensitivity arm. Scaler → PCA-128 → per-concept logistic heads
(C=0.01) → label head (C=1.0); black box C=0.01 on PCA features; 10×5 repeated CV,
random-stratified and prefix-grouped, identical folds across conditions. Cross-fitted
variant trains the label head on inner out-of-fold concept predictions (stacked
generalization); legacy variant retained as paired comparator. Two estimands are
reported throughout (per-repeat single-model; pooled repeat-averaged OOF) because
they answer different questions and can disagree. Full protocol:
`experiments/cycle2_common.py`, manuscript §3, `docs/methodology` pointers in
`research_audit/`.

## Main findings (Cycle 2, confirmatory)

| # | Finding | Evidence |
|---|---|---|
| 1 | Cross-fitting *lowered* AUROC slightly (soft −0.001…−0.004; hard grouped R50 −0.010): legacy was mildly optimistic | E1 (`experiments/cycle2_crossfitted_label_head/`) |
| 2 | Soft CBM3 ≡ black box **at ±0.03 pooled, not ±0.02** (R50 diff −0.003, 90% DeLong CI [−0.027,+0.021]; CLIP −0.004 [−0.024,+0.016]); per-repeat single-model gaps −0.006/−0.004 | E1+E2 |
| 3 | Hard CBM trails robustly (per-repeat −0.054 R50 / −0.072 CLIP grouped) | E1 |
| 4 | Unfiltered 609 pool: pooled soft gap −0.020; oracle 0.957→0.924; seven-point rule 0.953→0.926 — the asymmetric filter flatters every condition | E3 |
| 5 | Permuted-prefix folds ≈ random folds (pooled BB 0.795–0.798 vs 0.804 random-pooled, 0.778 grouped-pooled): consistent with prefix *identity* carrying the grouping effect (3 permutations, descriptive); LOPO tracks grouped per-repeat | E4 |
| 6 | CBM7-S ≈ black box; dots-and-globules strongest singleton; dropping blue-whitish veil hurts most (R50) | E5 |
| 7 | Cross-fitting rotates calibration (R50 soft slope 0.68→1.23, ECE 0.054; CLIP BB slope 1.01) | E6 |

Prior-session (legacy-protocol) context — Sessions 30–36 (folding/encoding, transfer,
calibration, agent banks, PD-CBM negative remedy, label-noise sensitivity, CLIP
evaluation) — is archived under `experiments/` and summarised in Supplementary
Table S6. It supports no confirmatory claim; where it conflicts with Cycle 2, Cycle 2 wins.

## Repository structure

```
submission/                  Submission package (start here for review)
  REPOSITORY_SUBMISSION_AUDIT.md   What existed, defects found/fixed, blockers
  VENUE_REQUIREMENTS.md            Primary venue + alternatives (verified 2026-12-09)
  manuscript/                      elsarticle submission source + PDF (17 pp. preprint layout)
  supplementary/                   Supplementary material (generated tables S1–S7)
  DATA_/CODE_AVAILABILITY_STATEMENT.md, ETHICS_AND_DISCLOSURES.md,
  CONTRIBUTIONS_STATEMENT.md, CONFLICT_OF_INTEREST.md (AUTHOR TO CONFIRM),
  COVER_LETTER.md, REPRODUCIBILITY_STATEMENT.md, SUBMISSION_CHECKLIST.md,
  SUBMISSION_VALIDATION_REPORT.md, FINAL_SUBMISSION_REVIEW.md, FINAL_SUBMISSION_REPORT.md
  validate_submission.py           Automated validator (writes the validation report)
  build_supplementary.py           Regenerates supplementary tables from results JSON

journal-manuscript/          Preserved pre-submission draft (article class) + its PDF —
                             note: its Data-availability paragraph renders garbled
                             (see submission audit §3); use submission/manuscript/ instead
Concept-CBM-Report-Overleaf/ Degree thesis report (54 pp.), LaTeX source + PDF, independent deliverable
Concept-CBM-Research-Brief.pdf   One-page recruiter-facing research brief
RESEARCH_SHOWCASE.md          Short profile brief (findings, skills, artifacts, links)
generate_research_brief.py    Rebuilds the one-page research brief from the verified numbers
experiments/                 Session 30–36 legacy packages + Cycle-2 E1–E6 packages
                             (scripts + results*.json + metrics; frozen, SHA-256 manifested)
data/manifests/              Tracked pool definitions (534 filtered / 609 unfiltered)
data/Derm7pt/, data/PH2/, data/features/   Gitignored local inputs (NOT redistributed)
research_audit/              Preregistrations, independent audit, peer review, frozen manifest
tests/                       Cycle-2 correctness tests (13: 6 core + 7 data-free unit/regression)
docs/                        reproducibility.md · data_documentation.md · limitations.md
concept_cbm_guidelines.ipynb Audited notebook (Sessions 30–36 + Cycle-2 §9b, append-only)
Makefile                     test / supp / manuscript / validate targets
```

## Installation and reproduction

Environment (pinned): Python 3.12.13, numpy 2.5.5, pandas 3.1.2, scikit-learn 1.9.1,
scipy 1.18.1, matplotlib 3.11.2, pytest 9.2.0 (`requirements-cycle2.txt`).

```bash
python3.12 -m venv .venv && .venv/bin/pip install -r requirements-cycle2.txt
.venv/bin/python -m pytest tests/test_cycle2.py     # 6 tests
make validate                                       # full submission checks
```

Three tiers — see `docs/reproducibility.md` and
`submission/REPRODUCIBILITY_STATEMENT.md`:
**(A) Full reproduction** re-executes E1–E6 scripts (requires the gitignored
Derm7pt/PH² releases + feature caches; DermLIP arms additionally require
research-use-only features). **(B) Analysis reproduction** regenerates every table
from committed artifacts (`submission/build_supplementary.py`,
`submission/validate_submission.py`) — the tier a reviewer can run immediately.
**(C) Artifact inspection** reads the `results*.json` files directly.
Analysis reproduction is never presented as full reproduction.

Manuscript build: `make manuscript` (elsarticle submission version) or
`cd journal-manuscript && pdflatex main.tex && bibtex main && pdflatex main.tex ×2`
(preserved draft; see defect note above).

## Data access

Derm7pt and PH² images are **not** redistributed (original research terms;
`data/Derm7pt/`, `data/PH2/` are gitignored). Tracked manifests define both pools
exactly. DermLIP features are research-use-only (embedded licence field) and excluded
from redistribution; ResNet-50/CLIP features are regenerable from the public releases.
No patient identifiers exist in Derm7pt. Details: `docs/data_documentation.md`, `NOTICE.md`.

## Results and figures

Manuscript figures/tables: `submission/manuscript/` (PDF + sources);
supplementary tables: `submission/supplementary/`; experiment-level figures and
metrics: each `experiments/*/` package; thesis figures: `Concept-CBM-Report-Overleaf/figures/`.

## Known limitations

Label-dependently filtered inherited pool (Cycle-2 E3 quantifies it); no patient IDs
(prefix is diagnosis-coded, grouped folds partly class-disjoint); single small dataset
family (PH²: 40 melanomas, prior-session only); frozen features + linear heads;
pooled estimand is a 10-model ensemble; no clinician/human validation (protocol
written, not executed); DermLIP sensitivity arm licence-restricted. Full list:
`docs/limitations.md`.

## Citation

```bibtex
@misc{bhuiyan2026crossfitted,
  title  = {Cross-fitted concept bottlenecks on Derm7pt: equivalence testing,
            folding sensitivity, and the filtered-pool effect},
  author = {Bhuiyan Amin, Md Aminul Islam and Khan, AL Imran and Sharif, Parvez Hasan},
  year   = {2026},
  note   = {Preregistered measurement study (Cycle 2); manuscript in submission/manuscript/},
  url    = {https://github.com/aminul01-g/concept-cbm-guidelines-main}
}
```

See also `CITATION.cff`.

## Licence and contact

Code and authored text: MIT (`LICENSE`). Datasets, images, and derived features are
**not** covered by the MIT licence — see `NOTICE.md`. Corresponding author:
Md Aminul Islam Bhuiyan Amin, Dept. of CSE, BUBT, Dhaka — contact via the GitHub
repository (institutional email to be confirmed by the author; see
`submission/CONTRIBUTIONS_STATEMENT.md`).
