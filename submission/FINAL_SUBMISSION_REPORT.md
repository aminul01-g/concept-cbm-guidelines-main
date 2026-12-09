# Final Submission Report — Concept-CBM Guidelines

**Date:** 2026-12-09 · **Prepared venue:** *Artificial Intelligence in Medicine*
(Elsevier); alternatives *Journal of Biomedical Informatics*, *Scientific Reports*
(see `VENUE_REQUIREMENTS.md`).

## What was completed

- Full repository audit (`REPOSITORY_SUBMISSION_AUDIT.md`): structure, git state,
  frozen-evidence integrity (SHA-256: all `experiments/` entries verify), licence
  separation, and a critical remote-state finding (below).
- Submission manuscript (`submission/manuscript/`): publisher elsarticle template,
  abstract compressed to the venue limit (249 words), Highlights added, Table 1
  fitted, two bibliography records corrected, and the Data/Code availability
  paragraph rewritten — the preserved draft PDF renders that paragraph garbled
  (unescaped backticks/asterisks); the submission PDF compiles with **0 LaTeX
  errors**. No scientific result was altered.
- Supplementary material (`submission/supplementary/`): 3 pp. PDF, tables S1–S7
  generated programmatically from committed result artifacts
  (`submission/build_supplementary.py`), incl. labelled legacy context.
- Complete statement package: data/code availability, ethics & disclosures,
  contributions (CRediT placeholder), competing interests (placeholder), cover
  letter draft, reproducibility statement (tiers A/B/C distinguished honestly).
- Reviewer-facing root `README.md` rewrite (Cycle-2 foreground), `docs/`
  (reproducibility, data documentation, limitations), `data/README.md`, `Makefile`.
- Automated validator (`submission/validate_submission.py`) and generated
  `SUBMISSION_VALIDATION_REPORT.md`: **16 PASS, 0 FAIL, 1 BLOCKER, 3 WARN**.

## What was changed vs preserved

- **Changed/added:** `submission/` package (new), root `README.md`, `.gitignore`
  (+`.pytest_cache/`), `Makefile`, `docs/`, `data/README.md`.
- **Preserved untouched:** all `experiments/` artifacts, `journal-manuscript/`
  draft, thesis report, notebook, `research_audit/` trail, data manifests,
  licences. No files were relocated; no history was rewritten.

## What was independently verified this cycle

- Headline numbers vs `results*.json` (validator spot checks 6/6; broader manual
  checks of E1/E2/E3/E5/E6 values all match).
- Frozen manifest: 32/32 `experiments/` SHA-256 entries intact.
- Tests: `pytest tests/test_cycle2.py` — 6 passed (Python 3.12.13 pinned venv).
- Citations: 20/20 cited = bibliography; Nápoles et al. DOI verified via Crossref.
- Both new PDFs build with 0 LaTeX errors; abstract/keywords/highlights limits pass;
  secrets scan clean (177 tracked text files); no tracked restricted data; all
  internal links resolve.
- Venue requirements checked 2026-12-09 (Sci Rep guidelines fetched in full;
  Elsevier items from official-domain excerpts — re-verify at submission).

## What remains unresolved (author action required)

1. **Author declarations (BLOCKER):** CRediT roles, funding, competing interests,
   institutional ethics determination, corresponding-author email. Placeholders are
   explicit; nothing was fabricated.
2. **APC/route decision** for the primary venue (subscription = no fee; OA =
   USD 3,440 + tax — verify at submission).
3. **Archival DOI** for the artifact release (optional/recommended; none claimed).
4. **Scientific evidence ceiling** (new research, not documentation): clinician
   validation, patient-level IDs, multi-site data, end-to-end training.

## Critical remote-state finding (requires author decision)

The GitHub repository is **PUBLIC** (brief assumed private; visibility unchanged by
this pass). Remote `main` @ `74a186d` has an **unrelated history** to the local
9-commit Cycle-2 branch and its tree **publicly tracks 2,059 Derm7pt image paths,
PH² paths, and 16 feature-cache files** under `data/` — contrary to `NOTICE.md`'s
statement that these are not redistributed. Updating remote `main` to the local tree
would remove those paths from the `main` tree (history would retain them) and would
require either a merge of unrelated histories or a history/tree replacement.
This pass did **not** force-push, rewrite history, delete remote files, or change
visibility. Recommended author decision: (a) confirm intended visibility; (b) decide
whether `data/` paths should be removed from the `main` tree as a licence remediation
(they remain in git history regardless — true removal needs a history rewrite, which
only the author can authorise); (c) choose the merge strategy for bringing Cycle 2 +
this package onto `main` (e.g. PR from the pushed branch).

**Git status for this submission package:** committed on
`cycle2/crossfit-equivalence` (`4ff6cd3` docs(submission), plus this report-update
commit on top) and **pushed to origin as branch `cycle2/crossfit-equivalence`**
(verified by push output 2026-12-09; PR creation link issued by GitHub).
Remote `main` was deliberately **not** updated, force-pushed, or rewritten,
pending the author decision above.

## Submission-readiness verdict

**Not yet submission-ready** — sole blockers are the author declarations/email
(item 1 above) and the remote-visibility/main-branch decision. Technically, the
package is complete: once the author supplies the declarations in
`SUBMISSION_CHECKLIST.md`, the manuscript and supplementary files in
`submission/manuscript/` and `submission/supplementary/` can be uploaded to
*Artificial Intelligence in Medicine* without further preparation work.
