# Submission Checklist

**Venue (primary):** *Artificial Intelligence in Medicine* (Elsevier) — see
`VENUE_REQUIREMENTS.md`. **Date prepared:** 2026-12-09.

## Automated / technical (verified 2026-12-09 — see SUBMISSION_VALIDATION_REPORT.md)

- [x] Submission manuscript compiles clean (elsarticle, 0 LaTeX errors, no undefined citations)
- [x] Supplementary PDF builds clean (3 pp., tables generated from artifacts)
- [x] Abstract ≤ 250 words (249 crude count); 7 keywords; 5 highlights ≤ 85 chars
- [x] Bibliography: 20 cited = 20 entries; figures all present; links resolve
- [x] Headline numbers match result artifacts (6/6 spot checks)
- [x] Frozen experiment artifacts SHA-256 intact (32/32)
- [x] Test suite passes (6 passed, pinned venv)
- [x] No secrets / restricted data / oversize files in the tracked tree
- [x] README reviewer-facing; data/code/ethics statements drafted

## Author actions required before submission (BLOCKERS)

- [ ] CRediT contributions per author → `CONTRIBUTIONS_STATEMENT.md`
- [ ] Competing-interest declaration per author → `CONFLICT_OF_INTEREST.md`
- [ ] Funding statement (or "no funding") → manuscript §Funding
- [ ] Institutional ethics determination, if required → `ETHICS_AND_DISCLOSURES.md`
- [ ] Corresponding-author institutional email → manuscript frontmatter
- [ ] Confirm repository visibility intent (currently PUBLIC; brief assumed private)
- [ ] APC decision (AIM subscription route = no fee; OA = USD 3,440 + tax, verify)
- [ ] Re-verify venue requirements/APC/template on publisher site at submission time
- [ ] Cover letter: complete bracketed items; suggested/excluded referees; prior-discussion statement
- [ ] Optional: archival DOI deposit for the artifact release

## If the fallback venue (Scientific Reports) is chosen instead

- [ ] Rewrite abstract unstructured ≤ 200 words; ≤ 6 keywords; title ≤ 20 words (already 13)
- [ ] Nature reference style; Methods-at-end structure; ≤ 8 display items (currently 8)
- [ ] Single supplementary PDF (already prepared) ≤ 50 MB (currently 186 KB)

## Never submit

- [ ] Do NOT upload `journal-manuscript/main.pdf` (preserved draft; garbled paragraph — see audit §3)
- [ ] Do NOT upload `data/Derm7pt/`, `data/PH2/`, or DermLIP feature caches (licence-restricted)
