# Reproducibility Guide

Three tiers (see also `submission/REPRODUCIBILITY_STATEMENT.md`):

- **A. Full reproduction** — re-execute experiments from the public Derm7pt/PH²
  releases. Requires: Python 3.12.13 + `requirements-cycle2.txt`; Derm7pt at
  `data/Derm7pt/release_v0/` and PH² at `data/PH2/` (gitignored; obtain under their
  original research terms); feature caches under `data/features/` (regenerate with
  the extraction scripts — CLIP: `experiments/clip_encoder_evaluation/extract_clip_features.py`;
  ResNet-50 feature extraction lives in the pre-slim tree in git history).
  Then run, from the repository root:

  ```bash
  python experiments/cycle2_crossfitted_label_head/run_e1.py   # then run_e2.py, run_e6.py
  python experiments/cycle2_unfiltered_pool/run_e3.py
  python experiments/cycle2_folding_dissection/run_e4.py
  python experiments/cycle2_concept_value/run_e5.py
  python -m pytest tests/test_cycle2.py
  ```

- **B. Analysis reproduction** — regenerate all manuscript/supplementary tables
  from committed artifacts (no raw data needed):
  `python submission/build_supplementary.py` and
  `python submission/validate_submission.py`.
- **C. Artifact inspection** — read `experiments/**/results*.json` and metrics CSVs;
  every manuscript number traces to one of these files.

Preregistration: `research_audit/CYCLE2_PREREGISTRATION.md` (filed before runs).
Frozen pre-Cycle-2 artifacts: `research_audit/cycle2_frozen_manifest.sha256`
(experiment entries verify exactly; living audit docs appended later are the only
expected SHA mismatches).

Known limits: DermLIP arms need research-use-only features (not redistributed);
Session 33 agent draws need a local Ollama `qwen2.5:3b` and overwrite a frozen log —
do not rerun casually (the log is hash-verified instead). The notebook
(`concept_cbm_guidelines.ipynb`) re-executes Sessions 30–32/34–36 live and is the
fastest single entry point for tiers B–C.
