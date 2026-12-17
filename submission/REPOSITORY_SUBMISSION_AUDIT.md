# Repository Submission Audit — Concept-CBM Guidelines

**Date:** 2026-12-09 · **Auditor:** submission-preparation pass (this cycle) ·
**Local tree:** branch `cycle2/crossfit-equivalence` @ `81a44c1`, clean working tree at
audit start · **Remote:** `https://github.com/aminul01-g/concept-cbm-guidelines-main`
(default branch `main`, **visibility PUBLIC** since 2026-12-05 per GitHub API — see §7).

This audit establishes the actual pre-submission state from direct inspection. It does
not adopt the prior completion report's conclusions without re-verification.

## 1. What exists (verified 2026-12-09)

| Component | State |
|---|---|
| Journal manuscript (Cycle 2) | `journal-manuscript/main.tex` + `references.bib` (20 entries, all cited, none missing) + 6 figures + built 12 pp. PDF (rebuilt 2026-12-09 after fixing unescaped-underscore compile errors); **article class, not the publisher template** |
| Thesis report | `Concept-CBM-Report-Overleaf/` — modular LaTeX, 55 pp. PDF (two byte-identical copies: `main.pdf`, `Concept-CBM-Final-Report.pdf`); separate degree document, not the journal submission |
| Experiments | 7 legacy packages (Sessions 30–36) + 5 Cycle-2 packages (E1–E6) under `experiments/`; each with scripts + `results*.json` + metrics CSVs; shared protocol `experiments/cycle2_common.py` |
| Frozen evidence | `research_audit/cycle2_frozen_manifest.sha256` (76 entries). Re-verified this cycle: **all `experiments/` entries match (0 failures)**; 25 mismatches are living audit/thesis/docs appended after the freeze by design (Cycle-2 addenda) |
| Tests | `tests/test_cycle2.py` — 6 tests, **all pass** in the pinned venv (`/tmp/opencode/venv-c2`, Python 3.12.13) |
| Notebook / defence HTML | `concept_cbm_guidelines.ipynb` (54 cells, 30 code, 0 error outputs), regenerated defence HTML + dashboard PNG |
| Data manifests | `data/manifests/` (5 tracked files: splits, exclusions, `split_summary.json`). Raw `data/Derm7pt/`, `data/PH2/`, `data/features/` are gitignored and **untracked** (142 tracked files total; 5 under `data/`) |
| Licences | MIT (`LICENSE`, code/text only), `NOTICE.md` licensing separation, `CITATION.cff`, `requirements-cycle2.txt` (exact pins: numpy 2.5.5, pandas 3.1.2, scikit-learn 1.9.1, scipy 1.18.1, matplotlib 3.11.2, pytest 9.2.0) |
| Audit trail | `research_audit/` (14 documents: preregistrations, independent audit, peer review, readiness assessment, frozen manifest) |

## 2. What is complete

- Preregistered Cycle-2 programme E1–E6 executed and archived with result artifacts;
  headline numbers in the manuscript **re-verified against the JSON artifacts this
  cycle** (all spot-checked values match: per-repeat soft gaps −0.006/−0.004, pooled
  −0.003/−0.004 with smallest established margin 0.03, hard gaps −0.054…−0.072,
  unfiltered pooled soft gap −0.020, oracle 0.957→0.924, rule 0.953→0.926, calibration
  slope rotation 0.68→1.23, permutation-null AUROCs 0.795–0.798).
- Citations: all 20 cited keys resolve; no uncited bibliography entries. Spot-verified
  externally: Nápoles et al. (Sci Rep 2026, DOI 10.1038/s41598-026-56927-2) exists in
  Crossref (published 2026-06-11).
- Licence separation documented; DermLIP feature file embeds `licence = research-use-only`
  (verified by loading the gitignored cache locally); CLIP cache embeds a permissive-use
  assertion that still requires registry verification (recorded in `NOTICE.md`).
- No secrets found in tracked text (pattern scan: tokens/keys/private-key blocks — none).
  Largest tracked file 1.7 MB (well under GitHub limits).

## 3. Defects found in the manuscript (fixed in `submission/manuscript/`, original preserved)

1. **Critical:** the draft's Data and code availability paragraph contained unescaped
   backticks and asterisks (`experiments/cycle2_*/`), producing LaTeX "Missing $"
   errors and rendering that paragraph **garbled/truncated in the committed draft PDF**
   (694 pt overfull box). The same defect pattern (unescaped `_` in a path) existed in
   Methods §3.6. Both fixed in the submission version; the draft in
   `journal-manuscript/` is preserved untouched and its defect is disclosed here and in
   `FINAL_SUBMISSION_REVIEW.md`.
2. Draft used the generic `article` class (elsarticle unavailable locally at draft time);
   converted to the publisher `elsarticle` template (CTAN, LPPL) in the submission version.
3. Table 1 overflowed the text width (~142 pt overfull); fitted with `\resizebox`.
4. Two bibliography records corrected: Mahinpei et al. (title is *Promises and Pitfalls of
   Black-Box Concept Learning Models*, arXiv:2106.13314; full author list) and Oikarinen
   et al. (full 4-author list from arXiv).
5. A `\citet` to a numbered-style entry triggered an "Author undefined" warning; rewritten.

## 4. What is incomplete (author confirmation required — not invented here)

- CRediT contributions for all three authors (no roles are recorded in the repository).
- Funding statement (none asserted anywhere in the repository).
- Competing-interest declaration per author.
- Institutional email for the corresponding author (repository gives only a GitHub handle).
- Institutional ethics determination, if required by BUBT for secondary analysis of
  public de-identified data (no approval is claimed).
- Suggested/reviewer exclusions for the cover letter; prior-discussion statement.
- Optional: archival DOI for the code/data release (e.g. Zenodo) — recommended, not done
  (requires author account action).

## 5. Duplication and unnecessary material

- `Concept-CBM-Report-Overleaf/main.pdf` and `Concept-CBM-Final-Report.pdf` are
  byte-identical duplicates (deliberate alias for Overleaf/manual use; retained).
- Experiment figure PNGs are duplicated between experiment dirs and manuscript/thesis
  figure dirs (by generation design; `journal-manuscript/make_figures.py` documents
  provenance). Retained — they are the frozen artifacts.
- `concept_cbm_guidelines_defence.html` + notebook embed the same outputs (presentation
  artefact; retained, labelled as legacy-protocol presentation material).
- `research_audit/MANUSCRIPT_REVISION.md` is a superseded historical merge package
  (self-labelled); retained as audit history.

## 6. What must be preserved

- All files under `experiments/` (frozen results; SHA-256 verified).
- `research_audit/cycle2_frozen_manifest.sha256` and `CYCLE2_PREREGISTRATION.md`.
- The `data/manifests/` case lists (the only tracked data-derived artifacts; they encode
  the 534/609 pool definitions).
- The thesis report tree (degree deliverable, independent of the journal submission).
- Git history (no rewriting in this cycle).

## 7. What prevents submission (blockers)

1. **Author declarations** (§4) — the manuscript cannot be submitted with
   `AUTHOR TO CONFIRM` placeholders in CRediT/funding/competing-interest/ethics sections
   and no corresponding-author email. These are factual author information that this
   preparation pass must not fabricate.
2. **Venue-format finalisation:** abstract compressed to the primary venue's limit in the
   submission version (249 words by crude count); if the fallback venue is chosen instead,
   the abstract/structure must be re-adapted (see `VENUE_REQUIREMENTS.md`).
3. **Repository visibility discrepancy:** the mission brief stated the repository must
   "remain private", but the GitHub API shows it is **PUBLIC** (default branch `main`,
   last pushed 2026-12-05). This pass did **not** change visibility. The author must
   confirm the intended visibility before any further push is treated as private.
4. **Remote state (resolved during this pass):** the local branch
   (`cycle2/crossfit-equivalence`, 9-commit orphan history) is unrelated to remote
   `main` @ `74a186d`. Remote `main`'s tree was inspected via the GitHub API: it
   publicly tracks 2,059 `data/Derm7pt/` paths plus PH²/feature paths (2,139 tree
   entries total) — pre-existing remote content, contrary to `NOTICE.md`. The
   submission package was therefore committed (`4ff6cd3`) and pushed as the new
   branch `cycle2/crossfit-equivalence` (no force). Remote `main` was **not**
   updated: doing so would require an unrelated-history merge or tree replacement
   that removes those `data/` paths from the `main` tree, which needs an explicit
   author decision. See `FINAL_SUBMISSION_REPORT.md` (Critical remote-state finding).

## 8. What needs correction (done this cycle unless noted)

- Manuscript defects §3 (done in `submission/manuscript/`).
- Root `README.md` rewritten reviewer-first with Cycle-2 foreground (done).
- `CITATION.cff` author splitting (`family-names: "Bhuiyan Amin"`) is unusual;
  **left unchanged** pending author preference (minor).
- Dormant `__pycache__` directories are gitignored; no action.

## 9. What needs additional scientific evidence (cannot be fixed by documentation)

- Clinician/human validation of explanations or interventions (protocol written,
  `research_audit/CLINICIAN_VALIDATION_PROTOCOL.md`; not executed, must not be simulated).
- Patient-level independence (no patient IDs exist in Derm7pt).
- External/multi-site validation beyond Derm7pt+PH² (40 PH² melanomas).
- End-to-end (non-frozen-feature) CBM training.
These are disclosed as limitations in the manuscript and `docs/limitations.md`; they cap
the venue tier realistically available (see `VENUE_REQUIREMENTS.md`) and are **not**
papered over in this package.
