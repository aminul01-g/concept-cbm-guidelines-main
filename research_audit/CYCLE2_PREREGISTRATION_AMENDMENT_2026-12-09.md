# Cycle-2 Preregistration Amendment Note (2026-12-09)

**Status:** post-hoc transparency record. The preregistration
(`CYCLE2_PREREGISTRATION.md`, Integrity rules) requires a dated amendment
*before* rerunning an affected analysis after a deviation. No Cycle-2
analysis was rerun because of any deviation below; the frozen result
artifacts are unchanged (validator: 32/32 `experiments/` SHA-256 entries
verify). This note records the deviations so a reviewer does not have to
discover them by diffing the preregistration against the scripts.

## Deviations recorded

1. **E5 pooled-OOF case-bootstrap CIs were not produced.**
   Preregistration E5 (lines 86–87) promised "pooled-OOF case-bootstrap
   CIs" alongside per-repeat paired differences. `run_e5.py` /
   `results.json` contain only repeat-level contrasts (10 repeats, t-CI +
   Wilcoxon). No pooled E5 interval is claimed anywhere in the reports;
   all E5 statements are per-repeat (estimand A). Recorded as an omission,
   not silently dropped.

2. **E6 includes a legacy (in-sample) condition not in the preregistered
   condition list.** Preregistration E6 (lines 93–94) lists BB, CBM3-S-3lvl,
   CBM3-L-3lvl per encoder. `run_e6.py` additionally reports
   `legacy_CBM3-S-3lvl`, which is required for the calibration-rotation
   claim (legacy slope → cross-fitted slope on identical pooled OOF
   predictions) and reproduces the Session-32 slopes exactly. It is a
   comparator row, not a new confirmatory contrast.

3. **Holm adjustment stored only at margin 0.05.** Preregistration E2
   (line 52) requires Holm adjustment "across the two primary encoder
   contrasts for any p-values"; `run_e2.py` stored it only at the primary
   margin 0.05 (`tost_p_margin0.05_holm2`), while the reported established
   margin is 0.03. On 2026-12-09 (three-component audit) the Holm
   adjustment at margins 0.03 and 0.02 was derived arithmetically from the
   stored TOST p-values in `results_e2.json` (no refitting; stored in
   notebook §9c): at 0.03, Holm-adjusted p = 0.033 (ResNet-50) and 0.029
   (CLIP) — both < 0.05, conclusion unchanged; at 0.02 neither raw p is
   < 0.05 (0.124 / 0.090), conclusion unchanged.

## Post-hoc code/test changes (2026-12-09 audit; no result regenerated)

4. **`equivalence_report` degenerate-SE branch fixed.**
   `experiments/cycle2_common.py` forced TOST p = 1.0 (never equivalent)
   when the DeLong SE was 0, contradicting its own [0, 0] CI for identical
   models. The branch now evaluates equivalence by CI inclusion in the
   se→0+ limit (equivalent at margin *m* iff |diff| < *m*), guarded by
   `tests/test_cycle2_units.py::test_equivalence_se_zero_semantics`. No
   frozen number is affected: the minimum `se_delong` across all committed
   Cycle-2 reports is 0.0088 > 0.

5. **Tests expanded (6 → 13).** `tests/test_cycle2.py` gained
   clone-runnability skip markers for the two data-dependent pool-gate
   tests (gitignored caches absent on a clean clone). New
   `tests/test_cycle2_units.py` adds data-free unit/regression tests:
   DeLong known-values vs an independent brute-force implementation,
   a spy-model leakage detector for the cross-fitting property,
   determinism, fold identity/disjointness, calibration known-values,
   and `summarise_diffs`/`holm`/`subset_cols` values. All 13 pass in the
   pinned venv.

6. **Session-30 pooled soft bootstrap archived.**
   The thesis quotes pooled repeat-averaged-OOF soft−BB case-bootstrap
   CIs that existed only inside the notebook (§2). They are now archived
   with their generating script
   (`experiments/prefix_grouped_cv_encoding/recompute_pooled_soft_bootstrap.py`
   → `pooled_soft_bootstrap_audit.json`), reproducing the notebook's
   seeded computation exactly (ResNet-50 grouped −0.0036 [−0.0292, +0.0217];
   DermLIP grouped +0.0071 [−0.0098, +0.0242]). New files only; no frozen
   artifact modified.

## `partial_*` checkpoint semantics (E1)

`experiments/cycle2_crossfitted_label_head/partial_*` files are per-block
checkpoints written by `run_e1.py --block ENC SCHEME` and combined by
`merge()`. They were verified content-identical to the merged outputs
(AUROC max diff 0.0; pooled NPZ identical) during the 2026-12-09 audit.
`merge()` performs no hash/freshness check, so partials from a stale
interrupted run could in principle be merged silently — a provenance
risk on partial reruns only. `run_e1.py`'s docstring now states this.
