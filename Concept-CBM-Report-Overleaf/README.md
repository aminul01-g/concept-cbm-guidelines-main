# Concept-CBM Research Project Report — Overleaf Source

## Contents
- `main.tex`: modular LaTeX report entry point.
- `chapters/`: abstract, six report chapters, and appendices (Cycle-2 complete).
- `references.bib`: verified bibliography (20 archived + 9 Cycle-2 methodology/prior-art entries).
- `figures/`: architecture, data-flow, results, transfer, calibration, agent, noise, and Cycle-2 figures (cross-fitted protocol, mediation gaps, equivalence, pools, concept value, reliability).
- `main.pdf` and `Concept-CBM-Final-Report.pdf`: identical current LaTeX builds (54 pp.).

## Compile on Overleaf
Upload this ZIP as a new project. Set `main.tex` as the main document. Select pdfLaTeX.
If citations or references are unresolved on the first pass, recompile; Overleaf will run BibTeX as needed.
Local build: `pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex` (clean: no undefined references/citations).

## Important formatting limitation
The supplied six-page PDF is an IEEE conference paper, not a complete university project-report formatting guide. No separate official formatting PDF or Overleaf template was found in the uploaded materials or the archive's Git history. This source therefore uses a conventional A4, 12-point, 1.5-spaced `report` layout. Confirm margins, title-page rules, declarations, supervisor details, page numbering, and citation style against the department's actual requirements before submission. **The supervisor name on the title page (Ashifur Rahman (ASR), Lecturer, CSE) was supplied by the author; confirm it against department records before submission.**

## Scientific-integrity notes
- The report is based on the audited local notebook and archived experiment outputs, completed by the preregistered Cycle-2 experiments (E1–E6) executed 2026-12-09 (`research_audit/CYCLE2_PREREGISTRATION.md` in the parent repo; frozen artifacts hash-verified).
- The 534-case pool is label-dependently filtered; Cycle 2 quantifies the effect on the reconstructed unfiltered 609-case pool (grouped soft gap: per-repeat −0.006 filtered; pooled −0.003 filtered → −0.020 pooled unfiltered). Filtered-pool results do not estimate performance on an unfiltered clinical population.
- Derm7pt has no patient identifiers; diagnosis-prefix grouping is not patient-level validation.
- The agent result demonstrates prompt-sensitive bank choice, not a downstream guideline benefit.
- DermLIP features are research-use-only and row alignment is assumed. CLIP's feature artifact contains a licence assertion that still requires independent verification.
- The official test set is reporting-only/contaminated by earlier use; do not describe it as a pristine holdout.
- Soft-CBM equivalence is established only at ±0.03 AUROC in the pooled repeat-averaged estimand (not ±0.02, not single-model parity); hard CBMs trail. See Chapter 4, Cycle-2 sections.
