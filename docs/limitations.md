# Limitations (summary)

Canonical sources: manuscript §Limitations (`submission/manuscript/main.tex`),
`research_audit/INDEPENDENT_SCIENTIFIC_AUDIT.md`, and the notebook §0. This file is a
one-page index; it introduces no new claims.

1. **Label-dependently filtered primary pool.** The inherited 534-case pool drops 75
   non-melanoma cases only; filtered-pool AUROCs/gaps do not estimate performance on
   unfiltered clinical populations (Cycle-2 E3 quantifies the effect).
2. **No patient identifiers.** Prefix grouping is a diagnosis-coded proxy; grouped
   folds are partly class-disjoint, so random-vs-grouped differences are a
   folding-scheme effect, not a pure leakage estimate.
3. **Single small dataset family.** Derm7pt (534/609 cases, 149 melanomas) plus PH²
   (40 melanomas) for prior-session checks only; transfer claims at PH² scale are
   direction-dependent and partly inconclusive.
4. **Frozen features, linear heads.** Absolute AUROC levels are protocol-bound and do
   not estimate end-to-end CBM training.
5. **Two estimands, two questions.** Per-repeat CIs measure split-seed variability on
   a fixed case set; pooled-OOF intervals target a 10-model ensemble estimand.
   Equivalence holds only in the pooled estimand at margin 0.03.
6. **No human validation.** No clinician study of explanations/interventions was
   performed (protocol written, not executed); no clinical use is supported.
7. **Licence-restricted sensitivity encoder.** DermLIP features are research-use-only
   with assumed row alignment; primary claims use ResNet-50/CLIP.
8. **Agent evidence is narrow.** One 3B model, one prompt, mode-collapsed draws;
   the guideline downstream effect is inconclusive, not negative proof
   (Session 33, prior-session context only).
