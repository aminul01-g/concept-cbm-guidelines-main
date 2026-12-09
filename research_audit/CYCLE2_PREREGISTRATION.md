# Cycle 2 Preregistration — Cross-fitted label heads, equivalence, and sensitivity analyses

**Filed:** 2026-12-09, **before** any Cycle-2 experiment was executed (code for E1–E6
written after this file; Session 30–36 artifacts frozen, see
`research_audit/cycle2_frozen_manifest.sha256`). Local slim tree only; no remote contact.
Shared protocol inherited unchanged from Session 30 v2 (primary): StandardScaler →
PCA-128 (randomized SVD, fold-seeded) on frozen features; per-concept logistic heads
(C=0.01); label heads C=1.0; black box C=0.01; 10×5 repeats; random folds
`RepeatedStratifiedKFold(random_state=20261205)`, prefix-grouped folds
`StratifiedGroupKFold(random_state=777000+r)`. Encoders: **ResNet-50 and CLIP ViT-B/16
primary** (redistributable); DermLIP sensitivity-only (research-use-only licence),
grouped folds only, never in a primary claim.

## E1 — Cross-fitted label-head training (confirmatory)

- **Flaw addressed:** Sessions 30–36 train the label head on in-sample concept-head
  probabilities for train cases (Koh et al. sequential convention as implemented).
- **Method (preregistered):** within each outer train fold, in the outer-fold
  scaler+PCA space: inner 5-fold split of train indices (StratifiedKFold for random
  outer scheme, StratifiedGroupKFold by prefix for grouped outer scheme; seed
  `910000 + 100*r + f`, r = repeat, f = outer fold index). Concept heads fitted on
  inner-train predict inner-test → out-of-fold (OOF) concept matrix for all train
  cases; label head (C=1.0) fitted on that OOF matrix. Final concept heads fitted on
  the full outer train set predict the test fold; the OOF-trained label head is applied.
  Soft: 3-level aligned class probabilities / binary P(concept=1). Hard: argmax /
  threshold 0.5 applied to *both* the inner-OOF and test concept matrices.
  PCA/scaler are fitted on the full outer train fold only (unsupervised; never on test).
- **Conditions per encoder×scheme:** BB, CBM3-S-3lvl, CBM3-L-3lvl, CBM3-S-bin,
  CBM3-L-bin, OR7-3lvl, OR7-bin; each learned CBM in **legacy (in-sample)** and
  **cross-fitted** variants, all other elements identical and paired on identical folds.
- **Hypotheses:** H-E1a cross-fitted ≥ legacy AUROC for soft CBM (in-sample concept
  probabilities are over-confident, biasing the label head); H-E1b the soft−BB gap
  under cross-fitting is the first unbiased estimate of the mediation cost in this
  project. No directional claim is made for hard CBM (argmax saturates in-sample
  memorisation differently).

## E2 — Equivalence of soft CBM vs black box (confirmatory, on E1 cross-fitted OOF)

- **Primary contrast:** CBM3-S-3lvl (cross-fitted) − BB, prefix-grouped folds,
  pooled repeat-averaged OOF, ResNet-50 and CLIP separately.
- **Estimators:** (i) DeLong paired-AUROC variance → 90% CI (TOST α=0.05 logic) and
  95% CI; (ii) case bootstrap (2000 resamples, seed 12345) percentile 95% CI;
  (iii) per-repeat diffs (10 repeats): mean, t-95% CI labelled *split-seed variability
  on a fixed dataset*, never population inference.
- **Margins:** primary ±0.05 AUROC (the margin used for Session-24-era equivalence
  language); sensitivity ±0.03 and ±0.02. Report the **smallest margin at which
  equivalence is established** (90% DeLong CI inside ±m). "Equivalent at ±m" is claimed
  only under that criterion; a CI merely containing 0 is reported as *inconclusive*,
  never as parity. Power context: Hanley–McNeil SE for a single AUROC at n=534
  (149 positives) reported alongside; no post-hoc power claims beyond this.
- **Secondary:** same procedure for hard CBM (CBM3-L-3lvl − BB) and for the random-fold
  scheme. Holm adjustment across the two primary encoder contrasts for any p-values.

## E3 — Unfiltered-pool sensitivity (confirmatory for direction, ResNet-50 only)

- **Pool reconstruction (gated before modelling):** 609-case pool = official
  train+valid (616) minus PD-06 exclusions {565, 800, 824, 833, 839, 844, 851}.
  Identity/order verified by three independent gates: (1) the 534 grouped-pool
  feature rows occur in the 609-row feature file in the same relative order
  (exact row-byte matching); (2) the 75 recovered rows are exactly the remaining
  rows, all y=0; (3) (y, 3-level concepts) from the feature file match the
  manifests/meta-derived values for all 609 cases. Any gate failure aborts E3.
- **Design:** identical protocol to E1 (legacy + cross-fitted), ResNet-50, both fold
  schemes, 609 cases. Comparators: E1 ResNet-50 results on the filtered 534 pool
  (different case set → **not** a paired test; gaps reported with their own CIs,
  difference-of-gaps interpreted descriptively). Published seven-point rule AUROC
  recomputed on both pools.

## E4 — Folding-scheme dissection (ResNet-50 + CLIP, cross-fitted heads)

- (a) Descriptive: per-fold melanoma prevalence/count ranges under random vs grouped
  folds (from the preregistered fold generators).
- (b) **Leave-one-prefix-out (LOPO):** 33 folds (one prefix held out each), single
  pass, cross-fitted label heads; pooled AUROC per condition. Most stringent grouping.
- (c) **Prefix-label permutation null:** group labels permuted across cases preserving
  group sizes (3 permutations, seeds 555001–555003), StratifiedGroupKFold 5×5 repeats,
  ResNet-50, cross-fitted. If the grouped-vs-random effect is a prefix-identity effect,
  permuted-group folds should behave like random folds.
- (d) **Class-disjointness census:** fraction of grouped test folds whose held-out
  prefixes are single-class, and the prevalence of those prefixes.

## E5 — Concept value decomposition (grouped folds, cross-fitted, ResNet-50 + CLIP)

Conditions sharing one set of 7 concept heads per fold: BB; CBM7-S (all 7 concepts,
3-level soft); CBM3-S; seven leave-one-concept-out CBM6-S; seven single-concept
CBM1-S. Primary estimands: per-repeat paired AUROC differences vs CBM7-S (mean, t-CI
over 10 repeats), and pooled-OOF case-bootstrap CIs. This replaces any LLM-agent
downstream claim with a deterministic, reproducible value analysis. The Session-33
agent result remains a logged identifiability result only.

## E6 — Calibration of cross-fitted models (grouped, pooled repeat-averaged OOF)

Per condition (BB, CBM3-S-3lvl, CBM3-L-3lvl × ResNet-50/CLIP primary, DermLIP
sensitivity): calibration intercept/slope from logistic recalibration
`y ~ logit(p)`, ECE (10 equal-count bins), Brier score; case-bootstrap (1000, seed
999) CIs for slope and ECE. Repeat-averaged OOF estimand declared (matches Session 32);
slope instability across repeats was Session-24-era evidence and is not hidden.

## Integrity rules for Cycle 2

Frozen Session 30–36 artifacts are never overwritten (manifest-checked at the end).
New results under `experiments/cycle2_<name>/` with `results.json` recording config,
seeds, library versions, and runtime. Held-out official test (n=393) and the 80-case
primary split are **not** used for any Cycle-2 claim. Non-significant ≠ equivalent;
exploratory findings labelled as such; failed gates abort the affected experiment and
are reported. Deviations from this document require a dated amendment *before* the
affected analysis is rerun.
