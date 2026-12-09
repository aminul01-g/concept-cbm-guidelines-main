# Three-Component Research Traceability Matrix

**Scope:** Jupyter notebook (`concept_cbm_guidelines.ipynb`, 66 cells after
§9c append) ↔ experimental implementation (`experiments/`, Cycle-2 E1–E6 +
legacy Sessions 30–36) ↔ academic reports (`Concept-CBM-Report-Overleaf/`
thesis, `submission/manuscript/`, `journal-manuscript/`).
**Method:** independent read-only audits of each component (2026-12-09),
headline-number recomputation from committed artifacts, full LaTeX rebuilds,
validator + test-suite runs. **No experiment was refit and no frozen artifact
was modified** during this pass; all corrections are wording, labelling,
provenance, tests, or newly archived re-displays of committed predictions.

## 0. Frozen-evidence status (verified, not assumed)

| Check | Result |
|---|---|
| `experiments/` SHA-256 vs `cycle2_frozen_manifest.sha256` (76 entries) | **32/32 experiments entries verify**; 25 mismatches are living documents (README, notebook, thesis, audit prose) intentionally updated after the freeze in named commits (`59a26a3` notebook §9b append, `5d8b378` thesis completion, submission package commits). Manifest is a pre-Cycle-2 snapshot; experiments evidence itself is untouched. |
| Tests | 13/13 pass in pinned venv (`/tmp/opencode/venv-c2`, Python 3.12.13): 6 original + 7 new data-free unit/regression tests. Two pool-gate tests skip cleanly on a clone without gitignored caches. |
| Builds | Thesis 55 pp., submission 17 pp., journal draft 12 pp. — all rebuilt 2026-12-09 with **0 LaTeX errors, 0 undefined citations**. Journal draft previously failed (4 errors, garbled Data-availability paragraph from unescaped underscores); fixed. |
| Submission validator | 16 PASS / 0 FAIL / 1 BLOCKER (author declarations) / 3 WARN (`submission/SUBMISSION_VALIDATION_REPORT.md`, regenerated with `VALIDATE_RUN_TESTS=1`). |
| Recomputation | All E2 DeLong diffs/SEs and E6 calibration values recompute from committed `oof_pooled.npz` to printed precision; all `condition_metrics.csv` recompute exactly from per-repeat CSVs; E1 legacy arms reproduce Session-30/36 numbers exactly. Minimum committed DeLong SE = 0.0088 (> 0), so the post-hoc `se==0` code fix cannot alter any frozen number. |

## 1. Research-question chains (confirmatory Cycle 2)

Estimand key used throughout: **(A)** per-repeat single-model (mean AUROC over
10 repeats; interval = split/refit variability only) vs **(B)** pooled
repeat-averaged OOF (AUROC of 10×5-ensemble-averaged predictions; DeLong/
bootstrap intervals conditional on those fixed predictions). Confusing (A)
and (B) was the single most common defect found; see §4.

### RQ5a / E1 — Does cross-fitting change the mediation cost?
- **Design:** `experiments/cycle2_crossfitted_label_head/run_e1.py` on
  `experiments/cycle2_common.py` (scaler→PCA-128 fit on outer-train only;
  inner 5-fold OOF concept matrix for the cross-fitted label head; legacy
  in-sample comparator on identical folds; seeds centralised).
- **Notebook:** §9b cell 38 (loads `condition_metrics.csv`/`results.json`);
  §9c estimand table.
- **Outputs:** `results.json` (40 repeat contrasts), `per_repeat_metrics.csv`,
  `condition_metrics.csv`, `oof_pooled.npz`.
- **Reported:** thesis §4.9.1, journal/submission E1, README finding 1.
- **Verified:** soft xfit−legacy −0.001…−0.004 (grouped R50 −0.0013, CLIP
  −0.0024); hard grouped R50 −0.0099 [−0.0190, −0.0008]. Cross-fitting is
  correctly implemented (inner-OOF coverage asserted; new spy-model leakage
  test guards the property). One qualification now stated in §9c: inner OOF
  is generated in the outer-fold scaler+PCA space (preregistered; no
  outer-test leakage).

### RQ5b / E2 — At what margin is soft CBM equivalent to the black box?
- **Design:** `run_e2.py` + `cycle2_common.equivalence_report` (paired
  DeLong placements covariance; TOST via 90% CI; margins 0.05 primary /
  0.03 / 0.02; case bootstrap 2000, seed 12345; Holm over 2 primaries).
- **Notebook:** §9b cell 40 (prints stored reports; does not recompute
  DeLong); §9c.3 TOST-reading cell + Holm-at-0.03 computation.
- **Outputs:** `results_e2.json`, `fig_e2_equivalence.png`.
- **Reported:** thesis §4.9.2, journal/submission E2, abstract.
- **Verified:** R50 grouped pooled (B) diff −0.0030, 90% DeLong
  [−0.0272, +0.0211], smallest established margin **0.03**; CLIP −0.0040
  [−0.0236, +0.0157], margin 0.03; neither at 0.02. Holm at 0.03 (derived
  2026-12-09 from stored p-values, amendment note §3): 0.033 / 0.029 —
  conclusion survives. **Scope that must travel with the claim:** estimand
  (B) is a 10-model ensemble; single-model gaps (A) are −0.0056 / −0.0043
  with no TOST test. Hard grouped pooled establishes no margin
  (−0.0245 / −0.0394); R50 *random* pooled hard does establish ±0.05 —
  the "no margin" statement is grouped-pooled only (now stated).

### RQ6a / E3 — Does the label-dependent 534 filter flatter results?
- **Design:** `cycle2_unfiltered_pool/run_e3.py`; 609-pool gated
  reconstruction in `cycle2_common.load_pool609` (534 rows byte-located;
  75 recovered all `y=0`).
- **Notebook:** §9b cell 42 — **found mislabelled** (unlabeled lists in CSV
  order [BB, OR7, xfit-L, xfit-S]; oracle 0.9572 reads as soft CBM).
  Corrected by §9c.2 labelled re-display; original cell preserved.
- **Outputs:** `cycle2_unfiltered_pool/results.json` (+ pooled gaps).
- **Reported:** thesis §4.9.3, journal/submission E3, README finding 4.
- **Verified:** grouped pooled (B) soft gap −0.0200 [−0.0488, +0.0088],
  equivalent at ±0.05 (only margin E3 tested; CI not inside ±0.03);
  per-repeat (A) −0.0257; oracle 0.957→0.924; seven-point rule
  0.953→0.926. Prose in all reports now gives consistent estimand pairs
  (was: per-repeat −0.006 "to" pooled −0.020).

### RQ6b / E4 — Is the grouping effect carried by prefix identity?
- **Design:** `cycle2_folding_dissection/run_e4.py` (fold census; LOPO
  33 folds; prefix-permutation null, 3 perms seeds 555001–3, R50).
- **Notebook:** §9b cell 44; §9c.6 figure/provenance notes.
- **Outputs:** `cycle2_folding_dissection/results.json`, `prefix_census.csv`,
  `lopo_oof_*.npz`.
- **Reported:** thesis §4.9.4, journal/submission E4, README finding 5.
- **Verified (pooled B):** permuted BB 0.7949/0.7973/0.7982 vs random-pooled
  0.8043 vs true-grouped-pooled 0.7784; LOPO pooled BB R50 0.7659 (tracks
  grouped per-repeat 0.7673). **Defect found and fixed:** README/journal/
  submission mixed pooled permuted values with per-repeat comparators
  (0.794 random / 0.767 grouped); all reports now use consistent pairs and
  descriptive language ("consistent with prefix identity carrying the
  effect; 3 permutations, no paired interval") — numbers unchanged.

### E5 — Which concepts carry value?
- **Design:** `cycle2_concept_value/run_e5.py` (one 7-head set/fold; LOCO +
  singletons on shared inner-OOF matrix; deterministic).
- **Notebook:** §9b cell 44 (selected contrasts) + fig cell 45.
- **Outputs:** `cycle2_concept_value/results.json`.
- **Verified:** R50 CBM7−BB +0.0096 [+0.0029, +0.0164] (A); CLIP −0.0015;
  LOCO veil-drop R50 −0.0116 (largest R50) but CLIP largest is
  dots-and-globules −0.0072 (veil −0.0031) — now disclosed (was R50-only in
  text). "Matches the black box" replaced everywhere: no margin was tested
  for CBM7-S. Preregistration deviation: promised pooled bootstrap CIs were
  not produced (amendment note §1); all E5 claims are per-repeat.

### E6 — Does discrimination parity imply calibration parity?
- **Design:** `run_e6.py` on E1 grouped pooled OOF (logistic recalibration
  slope/intercept; ECE-10 equal-count; Brier; bootstrap seed 999).
- **Notebook:** §9b cell 46; §9c.5 scope cell (intercepts + CLIP direction).
- **Outputs:** `results_e6.json`.
- **Verified:** R50 soft slope legacy 0.676 → xfit 1.225 [0.972, 1.490],
  ECE 0.054, intercept flips −0.295 → +0.216; CLIP ECE worsens
  0.028 → 0.042 under cross-fitting. Reports now state slope > 1 =
  under-confidence (not "fixed") and that E6 is ensemble (B) calibration.
  Deviation recorded: legacy row added beyond preregistered list
  (amendment §2).

## 2. Legacy chains (Sessions 30–36; context only, Cycle 2 wins on conflict)

| RQ | Experiment | Notebook | Key verified numbers | Status |
|---|---|---|---|---|
| RQ1 folding/encoding | `prefix_grouped_cv_encoding/` (S30) | §§1–2 (cells 5–14) | BB random−grouped +0.0263 R50; soft pooled −0.0036 [−0.0292, +0.0217] | Values ✓; pooled CIs were notebook-only → **now archived** (`pooled_soft_bootstrap_audit.json`, exact seeded reproduction). Cell-13 caption conflates (A)/(B) — flagged in §9c.1, original preserved. |
| RQ3 transfer | `cross_dataset_transfer/` (S31) | §3 (cells 15–18) | Derm→PH² soft +0.0008 [−0.0464, +0.0413] inconclusive; PH²→Derm +0.0643 [+0.0292, +0.1014] | ✓ "in this fit" scoping correct. |
| RQ4 calibration | `calibration_audit/` (S32) | §4 (cells 19–22) | R50 slopes 0.63–0.71; DermLIP 0.91–1.00 | ✓ repeat-averaged scope stated. |
| RQ2 agent bank | `agent_bank_identifiability/` (S33, local Ollama qwen2.5:3b, `calls.jsonl` frozen) | §5 (cells 23–26) | 9/9 diverged; Δ −0.0159 [−0.0663, +0.0346] | ✓ correctly demoted to identifiability-only; CIs optimistic (1 G bank) disclosed. |
| RQ4 debiasing | `prefix_debiased_cbm/` (S34) | §6 (cells 27–29) | PD−STD −0.0080 all repeats negative; Eval-C2 official −0.0019 [−0.0334, +0.0310] n=393 | ✓ negative remedy; contaminated official test correctly not used for Cycle-2 claims. |
| RQ4 noise | `concept_label_noise_sensitivity/` (S35) | §7 (cells 30–32) | 20% noise: train −0.0446, oracle −0.1211 | ✓ single-split scope stated. |
| Encoder | `clip_encoder_evaluation/` (S36) | §8 (cells 33–35) | CLIP grouped BB 0.8243 / soft 0.8225; transfer soft −0.0497 | ✓ point estimates only; "53% of gain" is hard-coded point arithmetic (flagged §9c.4). |

Two legacy numbers remain notebook/live-computation only (no
`results*.json`): the seven-point-rule intervals (0.9443 [0.8926, 0.9842]
n=80; 0.9533 [0.9356, 0.9689] pool) and the legacy H1 tolerance floor
≈0.064. Both are now explicitly provenance-labelled in the thesis
(§4.1, §1) instead of appearing as archived results.

## 3. Notebook integrity statement

- Cells 0–53 are **byte-identical** to the pre-audit edition (verified by
  cell-wise comparison); §9c (cells 54–65) is append-only errata following
  the §9b precedent. Stored outputs of cells 50/52 predate §9b (execution
  counts 19–20 vs 21–30) — flagged in §9c.7, not re-executed in place.
- §9b/§9c code cells load committed artifacts only (no refitting). The one
  new computation is Holm adjustment of stored E2 p-values and a sorted
  re-display of committed E3 CSVs. Live-refit legacy cells (11/16/20/28/
  31/34) overwrite frozen artifacts without backup if re-run — warning now
  in §9c.7; do not re-run them against the frozen tree.
- Fresh-clone reality (now stated in notebook §9c.7): cell 5 and all live
  cells require gitignored `data/` caches (incl. licence-restricted
  DermLIP); stored kernel `venv30` and `/home/aminul/Development/...`
  paths do not exist here — pinned env is `/tmp/opencode/venv-c2`.
  §9b/§9c display cells need only committed artifacts (+ journal figures),
  inventoried and hashed in the final §9c cell.

## 4. Discrepancies found across components — and their resolution

| # | Discrepancy | Resolution |
|---|---|---|
| D1 | Notebook cell 42 unlabeled/misordered E3 lists (oracle reads as soft CBM) | §9c.2 labelled table; original preserved |
| D2 | Estimand (A)/(B) conflation: cell-13 caption; README/journal E4 comparators; E3 "−0.006 → −0.020 pooled" shorthand; thesis Ch6 hard range | §9c.1 glossary + side-by-side table; consistent pairs in README, thesis, journal, submission |
| D3 | §9b cell 48: hard range excludes −0.0768 (CLIP random); "no margin" unscoped (R50 random pooled hard ≡ at ±0.05); 609 equivalence-at-0.05 omission; cross-fitting direction vs cell 2 unreconciled; cell 1 "≤0.007" vs −0.0071 | §9c.4 errata quoting corrected ranges/scopes; thesis/abstract ranges fixed (−0.041…−0.072 grouped) |
| D4 | E6 selective reading (R50 slope only; no intercepts; CLIP ECE worsening omitted) | §9c.5 + thesis E6 paragraph (already detailed) + Ch6 |
| D5 | Thesis package self-contradiction: supervisor filled vs README/QA "blank"; stale 34-pp build log vs 55-pp PDF/QA | README/QA corrected to filled-by-author; `LATEX_BUILD_LOG.txt` regenerated from verified build |
| D6 | "First cross-fitted estimate" novelty claim (thesis/journal/submission/README) with no systematic search | Removed/qualified everywhere ("measurement contribution; no systematic-review novelty claim") |
| D7 | CLIP licence: thesis hedges ("assertion, not verified") vs submission/journal/README assert "permissive/redistributable" | Aligned to the hedged (true) version in all reports |
| D8 | E5 "matches the black box" (equivalence language, no margin tested) + R50-only LOCO ranking | Rewritten with per-repeat diffs + CLIP reversal disclosed |
| D9 | Causal "carrier" language from n=3 permutations | Softened to descriptive consistency in all reports |
| D10 | Bibliography divergence across the three manuscripts (Koh, Roberts, Argenziano, Kawahara, Espinosa Zarlenga, Mendonça, Mahinpei, Oikarinen records; Piaggio DOI missing; thesis missing Mahinpei/Yuksekgonul citations for post-hoc claims) | Verified against PMLR/Nature/PubMed/IEEE/DBLP/arXiv records (2026-12-09); all three `.bib` files harmonised; thesis now cites both post-hoc papers; Piaggio DOI 10.1001/jama.295.10.1152 added. "All DOI-verified" QA claim corrected. Three 2026 entries (Napoles, Tapli, Wang) remain as-recorded — flagged unverifiable from record alone, not asserted verified. |
| D11 | Preregistration deviations (E5 bootstrap omission; E6 legacy row; Holm only at 0.05) with no amendment | `CYCLE2_PREREGISTRATION_AMENDMENT_2026-12-09.md`; Holm@0.03 derived, conclusions unchanged |
| D12 | Thesis completeness signals: 359-word Ch6 answering no RQ explicitly; missing concept-head-performance & pooled-SE limitations; wrong appendix §-refs; orphan figure labels/files | Ch6 RQ-by-RQ adjudication paragraph added; limitations (12)/(13) added; appendix refs fixed (CLIP 3.4, E1 3.5); figure `\ref`s added; orphan `fig_grouped_vs_random.png` retained unused (documented) |
| D13 | Journal draft uncompilable (4 errors, garbled availability paragraph) | Underscore escapes fixed; rebuilds 0-error (12 pp.) |
| D14 | `se==0` TOST inconsistency in shared code; no leakage-regression test; tests unrunnable on clone | Code branch fixed + 7 new tests; clone skip markers (see §0) |

## 5. Reproducibility tiers (as documented; not overstated)

- **Tier A (full):** re-execute E1–E6 — requires gitignored Derm7pt/PH²
  releases + feature caches; R50 extraction script survives only in
  pre-slim git history; CLIP re-extraction now pinned in
  `requirements-extract.txt` (open_clip 4.2.2, torch 2.15.0+cpu; Pillow
  version was never recorded). Tier A is **not** self-contained from HEAD.
- **Tier B (analysis):** regenerate tables/reports from committed artifacts
  (`submission/build_supplementary.py`, `validate_submission.py`, notebook
  §9b/§9c display cells, `recompute_pooled_soft_bootstrap.py`) — runnable
  from a clone except module imports of gitignored caches in Tier-A scripts.
- **Tier C (inspection):** read `results*.json` directly. This audit
  recomputed headline values from committed OOF predictions (Tier B/C
  evidence); it did not re-execute E1–E6 fitting (Tier A).

## 6. Remaining limitations (honest carry-forward)

1. Equivalence at ±0.03 is a **pooled-ensemble** statement; no single-model
   population equivalence test exists (per-repeat OOF predictions are not
   committed, so one cannot be computed without refitting — deliberately
   not done against frozen evidence).
2. Pooled DeLong/bootstrap SEs exclude repeat-training variability.
3. Filtered 534 pool is label-dependent (E3 quantifies, cannot undo);
   no patient IDs (prefix is diagnosis-coded; grouped folds partly
   class-disjoint); PH² only 40 melanomas; frozen features + linear heads.
4. Per-concept predictive performance under grouped CV is **not** in the
   archived artifacts — mediation cost cannot be decomposed by
   concept-prediction failure from the committed record (thesis Ch5 #12).
5. E4 permutation evidence is n=3, one encoder, descriptive.
6. DermLIP arm rests on assumed row alignment (no stored y) and a
   research-use-only licence; CLIP licence assertion unverified.
7. Secondary repeat-level p-values (E1/E3/E5 families) are unadjusted and
   exploratory; only E2 primaries carry Holm adjustment.
8. Author declarations / supervisor-detail confirmation / venue
   re-verification remain the sole submission blockers (validator).
