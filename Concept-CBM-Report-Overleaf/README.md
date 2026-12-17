# Concept-CBM Research Project Report — LaTeX/Overleaf Source

## Contents
- `main.tex`: modular LaTeX report entry point.
- `chapters/`: abstract, key findings, six report chapters, bibliography and appendices (Cycle-2 complete).
- `references.bib`: verified bibliography (20 archived + 9 Cycle-2 methodology/prior-art entries).
- `figures/`: architecture, data-flow, results, transfer, calibration, agent, noise and Cycle-2 figures.
- `main.pdf` and `Concept-CBM-Final-Report.pdf`: identical current 54-page builds.

## Compile on Overleaf
Upload this folder as a new project, set `main.tex` as the main document and select pdfLaTeX.
Local build: `pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex`
(clean build: no undefined references or citations).

## Scope and integrity notes
- The report combines the Session-30–36 experiments on the label-dependently filtered 534-case
  pool with the preregistered Cycle-2 follow-up (E1–E6, executed 2026-12-09).
- Cycle 2 quantifies the filter effect on the reconstructed unfiltered 609-case pool; filtered-pool
  results do not estimate performance on an unfiltered clinical population.
- Derm7pt has no patient identifiers; diagnosis-prefix grouping is not patient-level validation.
- The agent result demonstrates prompt-sensitive bank choice, not a downstream guideline benefit.
- DermLIP features are research-use-only and row alignment is assumed; ResNet-50 and CLIP are the
  redistributable encoder line.
- The official test set is reporting-only because of documented earlier use; it is not a pristine holdout.
- Soft-CBM equivalence is established only at ±0.03 AUROC in the pooled repeat-averaged estimand
  (not ±0.02, not single-model parity); hard CBMs trail. See Chapter 4, Cycle-2 sections.
