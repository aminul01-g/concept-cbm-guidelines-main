# Final Independent Submission Review (adversarial)

**Role assumed:** journal editor + peer reviewer for *Artificial Intelligence in Medicine*.
**Date:** 2026-12-09. Issues classified Critical blocker / Major / Minor / Optional.
Every resolvable issue was resolved in this package; unresolved items are listed, not concealed.

## Critical blockers

1. **Author declarations absent.** CRediT roles, funding, competing interests per
   author, institutional ethics determination, and corresponding-author email are not
   recorded anywhere in the repository. The submission manuscript carries explicit
   `AUTHOR TO CONFIRM` placeholders (5 markers). *Cannot be resolved by the preparation
   pass without fabricating author information.* → Author action required.
2. **Repository visibility discrepancy.** The commissioning brief stated the repository
   must remain private; the GitHub API shows it is **PUBLIC** (since 2026-12-05).
   Visibility was not changed in this pass. → Author must confirm intended visibility;
   if a private/anonymous artifact is required for double-blind review, a separate
   anonymised copy must be prepared by the author (not done automatically).
3. **Preserved draft PDF is defective.** `journal-manuscript/main.pdf` renders its
   Data-and-code-availability paragraph garbled (unescaped backticks/asterisks →
   LaTeX math-mode errors). The submission version in `submission/manuscript/` fixes
   this and compiles with 0 errors, but the preserved draft must never be uploaded.
   → Resolved by substitution; disclosed in audit §3 and manuscript README.

## Major issues

4. **Abstract length vs venue.** Draft abstract (~359 words, structured) exceeds AIM's
   250-word limit and Sci Rep's 200-word unstructured rule. Submission version compresses
   to 249 words (AIM). If Scientific Reports is chosen instead, a further unstructured
   ≤200-word rewrite + ≤6 keywords + Nature reference style are required (documented in
   `VENUE_REQUIREMENTS.md` §3). → Resolved for primary venue; adaptation path documented.
5. **Scope/novelty risk (editor's likely first objection).** Single small dataset, no new
   method, no human study. The manuscript frames the contribution as measurement/reporting
   standards and states this plainly; a desk rejection on scope remains possible.
   → Mitigated by honest framing; not eliminable without new research (see audit §9).
6. **Pooled-estimand equivalence could be misread.** The headline equivalence (±0.03) is
   an ensemble estimand; the single-model gap is −0.004…−0.006 and the unfiltered-pool
   gap is −0.020. Abstract and conclusions name all qualifiers. → Resolved in text.
7. **DermLIP licence.** Sensitivity arm only; licence field verified in-file
   (`research-use-only`); row alignment assumed and disclosed. Primary claims rest on
   ResNet-50/CLIP. CLIP in-file permissive assertion still needs registry verification
   (recorded in `NOTICE.md`). → Disclosed; residual verification is the author's.

## Minor issues

8. Figure filenames in `journal-manuscript/figures/` are out of printed order
   (fig5 = printed Fig. 3, etc.). Printed numbering is sequential and correct;
   filenames retained for provenance. → Noted; no renumbering (would break provenance).
9. Bibliography "empty pages" BibTeX warnings for 5 conference entries (proceedings
   articles without page ranges in the source records). Entries render correctly. → Noted.
10. `CITATION.cff` splits the first author's name unusually
    (`family-names: "Bhuiyan Amin"`). Left unchanged pending author preference.
11. Duplicate thesis PDFs (byte-identical `main.pdf` / `Concept-CBM-Final-Report.pdf`).
    Deliberate alias; retained.
12. elsarticle preprint layout paginates to 17 pp. (publisher typesetting will differ);
    duplicate `page.1` hyperref destination warning from frontmatter numbering. Harmless.

## Optional improvements

13. Deposit a tagged release with an archival DOI (e.g. Zenodo) and cite it in the
    data/code statements — recommended if the venue encourages/requires it.
14. Anonymised reviewer copy of the repository if double-blind review is requested
    (requires author decision; see blocker 2).
15. `scripts/`-style one-command full reproduction on a clean machine was not re-verified
    bit-identically in this cycle (pinned env + tests pass; original rerun record in
    `research_audit/FINAL_RESEARCH_ASSESSMENT.md`).

## Verified strengths (evidence-checked this cycle)

- All headline numbers spot-checked against `results*.json` (validator: 6/6 match).
- Frozen `experiments/` artifacts SHA-256 intact (32/32 manifest entries verify).
- Test suite: 6 passed (pinned venv, Python 3.12.13).
- Bibliography: 20/20 cited = bib entries; Nápoles et al. DOI verified in Crossref.
- No secrets, no tracked restricted data, no file > 5 MB; all internal links resolve.

## Editor's verdict

Technically complete and honestly framed, but **not yet submittable**: blockers 1–2
require author-supplied information/decisions. Once declarations and the corresponding
email are completed and venue requirements re-verified on the publisher site, the
package is ready for submission to the primary venue without further preparation work.
