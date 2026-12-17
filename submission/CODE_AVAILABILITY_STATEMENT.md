# Code Availability Statement

**Manuscript:** Cross-fitted concept bottlenecks on Derm7pt: equivalence testing,
folding sensitivity, and the filtered-pool effect.

All code for this study is publicly available under the MIT License
(see `LICENSE` in the repository root; the licence covers code and authored text only,
not datasets or derived features — see `NOTICE.md`):
https://github.com/aminul01-g/concept-cbm-guidelines-main

- Cycle-2 confirmatory experiments: `experiments/cycle2_crossfitted_label_head/`
  (E1/E2/E6), `experiments/cycle2_unfiltered_pool/` (E3),
  `experiments/cycle2_folding_dissection/` (E4),
  `experiments/cycle2_concept_value/` (E5); shared protocol
  `experiments/cycle2_common.py`; tests `tests/test_cycle2.py`.
- Prior-session context experiments (legacy protocol): `experiments/` Session 30–36
  packages listed in the root `README.md`.
- Manuscript sources: `journal-manuscript/` (preserved draft) and
  `submission/manuscript/` (publisher-template submission version, with
  `submission/build_supplementary.py` generating the supplementary tables).

Environment: Python 3.12.13 with the exact pins in `requirements-cycle2.txt`
(numpy 2.5.5, pandas 3.1.2, scikit-learn 1.9.1, scipy 1.18.1, matplotlib 3.11.2,
pytest 9.2.0). Execution requires the gitignored Derm7pt/PH² releases and feature
caches as local inputs for full re-execution; analysis reproduction from the committed
result artifacts requires only the pinned packages. See
`submission/REPRODUCIBILITY_STATEMENT.md` for the exact pathways and their limits.

Restrictions: Derm7pt/PH² images and DermLIP-derived features are not redistributed
(research terms; see `NOTICE.md`). The Session-33 agent experiment additionally
requires a local Ollama `qwen2.5:3b` model to draw new agent calls; the frozen logged
calls in `experiments/agent_bank_identifiability/calls.jsonl` are hash-verified and
must not be casually overwritten.
