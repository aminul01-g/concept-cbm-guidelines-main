# Submission Validation Report

**Generated:** 2026-12-17 by `submission/validate_submission.py`
**Summary:** 15 PASS, 0 FAIL, 1 BLOCKER, 4 WARN
**Verdict:** NOT submission-ready (author blockers outstanding)

| Status | Check | Evidence |
|---|---|---|
| PASS | Required submission files exist | 22/22 present |
| PASS | PDF readable: submission/manuscript/main.pdf | 765177 bytes, 17 pages |
| PASS | PDF readable: submission/supplementary/supplementary_material.pdf | 186335 bytes, 3 pages |
| PASS | PDF readable: journal-manuscript/main.pdf | 772703 bytes, 12 pages |
| PASS | Bibliography keys match citations | cited=20 bib=20 missing=[] uncited=[] |
| PASS | Manuscript figures present | 6 referenced, missing=[] |
| PASS | Abstract word count <= 250 (AIM) | 246 words (crude counter) |
| PASS | Keywords 1-7 | 7 keywords |
| PASS | Highlights present, each <= 85 chars | 5 highlights, all within limit (crude count) |
| BLOCKER | Author declarations completed in manuscript | 5 AUTHOR TO CONFIRM markers remain; these require author-supplied CRediT/funding/competing-interest/email information and cannot be completed by the preparation pass |
| PASS | Headline numbers match result artifacts | all 6 spot checks match manuscript values |
| PASS | Frozen experiment artifacts unchanged (SHA-256) | 32/32 experiments/ entries verify |
| PASS | No credential patterns in tracked text files | scanned 188 tracked files |
| PASS | No tracked file > 5 MB | none |
| PASS | Restricted raw datasets not tracked | tracked data files: ['data/README.md', 'data/manifests/excluded_inconsistent_cases.csv', 'data/manifests/excluded_non_dermoscopic_cases.csv', 'data/manifests/official_splits.csv', 'data/manifests/primary_splits.csv', 'data/manifests/split_summary.json'] |
| PASS | Internal markdown links resolve | all relative links resolve |
| WARN | Test suite (pytest tests/test_cycle2.py) | not run by this validator invocation; run with VALIDATE_RUN_TESTS=1 using the pinned venv (documented result 2026-12-09: 6 passed) |
| WARN | Venue requirements re-verified at submission time | UNVERIFIED by this script: APCs, template version, and declaration wording must be re-checked on the publisher site before actual submission |
| WARN | Author declarations & corresponding email | UNVERIFIED until authors confirm (see BLOCKER check above) |
| WARN | Code/data archival DOI | UNVERIFIED: no DOI claimed; deposit a tagged release if the venue requires one |

Checks are limited to what this script actually performed. Items marked
UNVERIFIED were not checked and are not claimed as passed.
