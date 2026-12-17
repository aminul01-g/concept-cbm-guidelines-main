# Research Profile Brief — Md Aminul Islam Bhuiyan Amin

### Cross-fitted concept bottlenecks on Derm7pt: equivalence testing, folding sensitivity, and the filtered-pool effect

*With AL Imran Khan and Parvez Hasan Sharif · Supervisor: Ashifur Rahman (ASR), Department of CSE, BUBT*

**Repository:** https://github.com/aminul01-g/concept-cbm-guidelines-main

---

## The one-minute version

**Question.** A concept bottleneck model (CBM) explains a skin-lesion prediction through
clinically named dermoscopic concepts (pigment network, dots and globules, blue-whitish
veil). Does that mediation cost diagnostic discrimination — and does the answer survive
cross-fitted training, an explicit equivalence margin, grouped folds, and removal of a
label-dependent pool filter?

**What we built.** A preregistered, fully reproducible measurement study over frozen
ResNet-50, CLIP ViT-B/16 and DermLIP features on the 534-case Derm7pt pool and an external
PH² cohort: 10×5 repeated cross-validation, in-sample vs cross-fitted label-head training,
DeLong/TOST equivalence testing against preregistered margins (0.05/0.03/0.02), random vs
diagnosis-prefix-grouped folds, leave-one-prefix-out and a prefix-permutation null, an
exactly reconstructed unfiltered 609-case pool, per-concept value decomposition,
calibration re-audit, cross-cohort transfer, a guideline-prompted LLM concept-bank
experiment, prefix debiasing, and concept-label-noise sensitivity.

**What we found (Cycle 2, confirmatory).**

| Finding | Result |
|---|---|
| Soft CBM vs black box (cross-fitted, pooled repeat-averaged OOF) | **Equivalent within ±0.03 AUROC, not ±0.02**: ResNet-50 −0.003, 90 % DeLong CI [−0.027, +0.021]; CLIP −0.004, [−0.024, +0.016] |
| Soft CBM, single-model per-repeat estimand | Trails slightly: −0.006 (ResNet-50), −0.004 (CLIP) |
| Hard CBM vs black box | **Trails robustly** under every protocol: −0.054 (ResNet-50), −0.072 (CLIP) per-repeat grouped |
| Cross-fitting vs legacy in-sample label head | Cross-fitting slightly **lowered** AUROC (soft −0.001 to −0.004; hard grouped ResNet-50 −0.010) — the legacy protocol was mildly optimistic |
| Unfiltered 609-case pool | Pooled soft gap widens to **−0.020**; oracle AUROC 0.957 → 0.924; seven-point rule 0.953 → 0.926 — the asymmetric filter flatters every condition |
| Folding dissection | Permuted-prefix folds behave like random folds (pooled BB 0.795–0.798 vs 0.804 random, 0.778 grouped; 3 permutations, descriptive); leave-one-prefix-out tracks grouped per-repeat |
| Per-concept value | Seven-concept soft CBM within +0.010/−0.002 AUROC of the black box; dots-and-globules strongest single concept; dropping blue-whitish veil hurts most (ResNet-50) |
| Calibration (cross-fitted, grouped pooled OOF) | Discrimination equivalence ≠ calibration equivalence: ResNet-50 soft slope 0.68 → 1.23 (ECE 0.054); CLIP black-box slope 1.01 |
| Legacy-protocol context (Sessions 30–36) | Folding changes black-box AUROC by +0.026/+0.013; 3-level vs binary oracle differs by −0.002 despite a 97.38 % accuracy ceiling; transfer is direction-dependent (PH²→Derm7pt +0.064 [0.029, 0.101]; reverse +0.001 [−0.046, +0.041]); a guideline prompt changes the selected bank in 9/9 pairs with no detectable downstream gain (−0.016 [−0.066, +0.035]); prefix debiasing (−0.008) and 20 % synthetic concept-label noise (−0.045 / −0.121) are negative/sensitivity evidence |

---

## What makes this work different

- **Preregistered, then audited.** The Cycle-2 protocol (E1–E6) was filed before execution;
  a deviation/audit trail, claim-by-claim scientific audit, adversarial peer review, and
  literature-and-novelty matrix live in [`research_audit/`](research_audit/).
- **Equivalence tested, not inferred from a non-significant test.** Margins were fixed in
  advance and judged with 90 % DeLong/TOST intervals; the smallest established margin is
  reported. "Confidence interval contains zero" is never reported as parity.
- **Negative results are first-class.** Cross-fitting did not raise AUROC as hypothesised;
  prefix debiasing hurt; the guideline prompt changed bank choice without a downstream gain.
- **Reproducible.** A pinned environment, 13/13 passing Cycle-2 tests, a frozen-artifact
  SHA-256 manifest, bit-identical re-runs of a complete E1 block, and an automated
  submission validator.
- **Submission-ready.** A 17-page Elsevier-format manuscript, 3-page supplementary material
  generated from result artifacts, and data/code/ethics/reproducibility statements are in
  [`submission/`](submission/). The target venue is *Artificial Intelligence in Medicine*.
- **Explicit limitations.** Label-dependent filtering, absence of patient identifiers,
  diagnosis-coded prefix confounding, frozen linear heads, the ensemble nature of pooled
  estimands, and lack of clinician validation are stated where they constrain a claim.

---

## Methods and technical skills demonstrated

| Area | What I used |
|---|---|
| Statistics & inference | AUROC, DeLong paired intervals, TOST equivalence testing, Hanley–McNeil SE, bootstrap CIs, Wilcoxon signed-rank tests, Holm correction, calibration slope/intercept, ECE, Brier score |
| Evaluation design | Repeated stratified K-fold and StratifiedGroupKFold CV, nested/cross-fitted label-head training (stacked generalization), leave-one-prefix-out, prefix-permutation null, filtered-vs-unfiltered pool reconstruction |
| Models | Concept bottleneck models (soft/hard), logistic heads on frozen features, PCA-128, IPW prefix-debiased CBM, oracle concept references |
| Encoders | ResNet-50, CLIP ViT-B/16 (OpenCLIP), DermLIP |
| LLM agents | Qwen2.5-3B via Ollama, paired prompt arms, Jaccard bank divergence, hash-verified logged calls |
| Engineering | Python, NumPy, pandas, scikit-learn, SciPy, matplotlib, PyTorch / OpenCLIP, pytest, Makefile, Jupyter, Git, LaTeX (BibTeX) |

---

## Selected artifacts

| Artifact | Link |
|---|---|
| Research project report (PDF, 54 pp.) | [`Concept-CBM-Report-Overleaf/Concept-CBM-Final-Report.pdf`](Concept-CBM-Report-Overleaf/Concept-CBM-Final-Report.pdf) |
| Journal manuscript (Elsevier format, 17 pp.) | [`submission/manuscript/main.pdf`](submission/manuscript/main.pdf) |
| Supplementary material (3 pp.) | [`submission/supplementary/supplementary_material.pdf`](submission/supplementary/supplementary_material.pdf) |
| One-page research brief (PDF) | [`Concept-CBM-Research-Brief.pdf`](Concept-CBM-Research-Brief.pdf) |
| Preregistration & audit trail | [`research_audit/`](research_audit/) |
| Cycle-2 code & results (E1–E6) | [`experiments/`](experiments/) |
| Audited notebook + defence HTML | [`concept_cbm_guidelines.ipynb`](concept_cbm_guidelines.ipynb) · [`concept_cbm_guidelines_defence.html`](concept_cbm_guidelines_defence.html) |
| Reproducibility & data docs | [`docs/`](docs/) · [`submission/REPRODUCIBILITY_STATEMENT.md`](submission/REPRODUCIBILITY_STATEMENT.md) |

---

*Open to applied research collaboration and research-assistant / research-intern opportunities.
Best reached via GitHub.*
