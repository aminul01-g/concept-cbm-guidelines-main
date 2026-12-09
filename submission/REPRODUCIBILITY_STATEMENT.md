# Reproducibility Statement

**Manuscript:** Cross-fitted concept bottlenecks on Derm7pt: equivalence testing,
folding sensitivity, and the filtered-pool effect.

This repository supports three distinct levels of verification. They are not
interchangeable, and only the first two are claimed.

## A. Full reproduction (re-execution from original inputs)

Re-run the Cycle-2 experiments from the public Derm7pt/PH² releases:

```bash
python3.12 -m venv .venv && .venv/bin/pip install -r requirements-cycle2.txt
# place the Derm7pt release at data/Derm7pt/ and PH² at data/PH2/ (gitignored,
# obtained under their original research terms), and regenerate or provide the
# feature caches under data/features/ as described in docs/reproducibility.md
.venv/bin/python experiments/cycle2_crossfitted_label_head/run_e1.py
.venv/bin/python experiments/cycle2_crossfitted_label_head/run_e2.py
.venv/bin/python experiments/cycle2_crossfitted_label_head/run_e6.py
.venv/bin/python experiments/cycle2_unfiltered_pool/run_e3.py
.venv/bin/python experiments/cycle2_folding_dissection/run_e4.py
.venv/bin/python experiments/cycle2_concept_value/run_e5.py
.venv/bin/python -m pytest tests/test_cycle2.py   # 6 tests, all must pass
```

Seeds, margins, estimands, and the preregistered analysis plan are frozen in
`research_audit/CYCLE2_PREREGISTRATION.md`; configurations are recorded in each
`results*.json`. DermLIP arms require research-use-only features that are **not**
redistributed — full reproduction of the DermLIP sensitivity arm is therefore
possible only for a researcher who lawfully holds those features. All primary
claims use ResNet-50/CLIP and do not have this limitation.

## B. Analysis reproduction (regeneration from committed artifacts) — claimed

Every number in the manuscript and supplementary material can be regenerated from
the committed result artifacts without re-running the experiments:

```bash
python submission/build_supplementary.py   # regenerates supplementary tables from JSON
python submission/validate_submission.py   # structural + numerical spot checks
```

The E2 equivalence results are computed from the committed pooled OOF predictions
(`experiments/cycle2_crossfitted_label_head/oof_pooled.npz`); E6 calibration from
the same artifacts. Prior-session (legacy) results are likewise archived as
`results*.json` + metrics CSVs + OOF `.npz` files.

## C. Artifact inspection — claimed

A reviewer can inspect every claim's supporting artifact without executing code:
each manuscript table/figure maps to a `results*.json` (generating script:
`journal-manuscript/make_figures.py` for the draft figures;
`submission/supplementary/supplementary_material.tex` for supplementary tables).
Frozen pre-Cycle-2 artifacts are SHA-256 manifested in
`research_audit/cycle2_frozen_manifest.sha256` (living audit documents appended
after the freeze are the only expected mismatches, by design).

## What is NOT claimed

- Bit-identical end-to-end reproduction on a reviewer's machine has not been
  re-verified in this submission cycle (the pinned environment matches the frozen
  record exactly, and the test suite passes; the original bit-identical reruns are
  documented in `research_audit/FINAL_RESEARCH_ASSESSMENT.md`).
- Analysis reproduction (B) is not presented as full reproduction (A).
- Cached results are never silently substituted for execution: re-running an
  experiment script overwrites its outputs only when the script is executed.
