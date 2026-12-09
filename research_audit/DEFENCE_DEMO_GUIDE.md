# Defence Demo Guide — tomorrow's walkthrough (2026-12-09)

**Open in this order:** (1) `Concept-CBM-Report-Overleaf/main.pdf` abstract (p. ii) →
(2) `concept_cbm_guidelines_defence.html` §1, §2, then **§9b** →
(3) thesis Ch. 4 Cycle-2 figures (Figs. 4.6–4.10) → (4) Ch. 5 limitations. Both PDFs in
`Concept-CBM-Report-Overleaf/` (`main.pdf`, `Concept-CBM-Final-Report.pdf`) are identical
current builds (55 pp.).

## 90-second pitch
"Concept bottleneck models promise interpretability at no accuracy cost. On Derm7pt I
tested whether that claim survives correct measurement. Three findings: first, the
field-standard way of training the label head (in-sample concept predictions) is
mildly optimistic — cross-fitting lowers AUROC slightly, especially for hard
bottlenecks. Second, with a preregistered equivalence margin, the soft bottleneck is
equivalent to the black box within ±0.03 AUROC in the pooled estimand — not within
±0.02, and it trails slightly as a single model. Third, the benchmark's own
label-dependent filter inflates every number: on the unfiltered pool the gap widens
and the oracle drops from 0.957 to 0.924. Hard bottlenecks trail robustly. So the
honest claim is qualified five ways — and that qualification *is* the contribution:
a reporting standard (cross-fitting, named margin and estimand, folding disclosure,
unfiltered sensitivity) for CBM equivalence claims."

## Notebook demo path (HTML is fastest; .ipynb shows code on request)
1. **§1 Data audit** — filtered pool, 75 benign deletions, diagnosis-coded prefixes. Pause: "read this before trusting any AUROC."
2. **§2 legacy results** — briefly: "this is the archived protocol; §9b corrects it."
3. **§9b E1 table + Fig.** — legacy reproduces exactly; cross-fitting doesn't rescue.
4. **§9b E2** — equivalence figure: point at ±0.03 lines vs ±0.02 failure.
5. **§9b E3** — filtered vs unfiltered bars (oracle 0.957→0.924).
6. **§9b E4/E5/E6** — permutation null, concept-value bars, calibration slopes 0.68→1.23.
7. Close on §9b honest-reading markdown (7 numbered conclusions).

## Anticipated questions (short honest answers)
- **"What is new?"** Measurement, not method: first cross-fitted paired estimate + margin-tested equivalence + filter-effect quantification on Derm7pt. CBMs/stacking/TOST/rough-set ceilings are prior art (cited, incl. Nápoles et al. 2026).
- **"Why ±0.03 but not ±0.02?"** At 149 positives, single-AUROC SE ≈0.024 (Hanley–McNeil); 0.02 is below resolution. Pooled 90% CI [−0.027,+0.021] (R50) fits ±0.03 only.
- **"Is your soft CBM deployable?"** No clinical claim. Frozen features, linear heads, no clinician validation, calibration still encoder-dependent.
- **"Patient leakage?"** Derm7pt has no patient IDs; prefix is diagnosis-coded. LOPO + permutation null bound the effect; patient-level splitting is impossible on this release — stated, not hidden.
- **"DermLIP licence?"** Research-use-only → sensitivity arm only. Primary line is ResNet-50 + CLIP.
- **"The LLM agent?"** Bank choice responds to the prompt (9/9 diverge); downstream effect inconclusive (−0.016) with mode-collapsed draws. E5 replaces it deterministically: dots-and-globules carries the bank.
- **"Reproduce it?"** Preregistration filed before runs; frozen artifacts hash-verified; E1 block re-run bit-identical; `requirements-cycle2.txt` pins the env; 6/6 tests pass. Commands in README/notebook §0.
- **"Hard CBMs are useless then?"** No: hard trails −0.04…−0.07 here under logistic heads on frozen features — a protocol-bound measurement, not a universal verdict (cf. CEM/hybrid literature, Ch. 2).

## Never claim
Clinical utility • population equivalence at 0.02 • patient-level generalisation •
guideline/LLM downstream benefit • novelty for CBMs, stacking, TOST, filtering, or the
seven-point rule • that pooled (ensemble) equivalence implies single-model parity.

## Pre-defence checklist (5 minutes, tonight)
- [x] Title page: supervisor filled — Ashifur Rahman (ASR), Lecturer, CSE (specializations on title page); proofread spelling/designation once.
- [ ] Confirm BUBT format rules (margins/font/declaration pages) — the report notes no official guideline was supplied; reconcile before university submission.
- [ ] Offline copies: thesis PDF + defence HTML on the laptop (HTML is self-contained).
- [ ] Open the .ipynb once to confirm it renders; demo from HTML for speed.
- [ ] Git state if asked: local branch `cycle2/crossfit-equivalence` @ latest commit; not pushed (awaiting owner decision) — say so plainly if asked.
