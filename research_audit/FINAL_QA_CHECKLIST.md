# Final QA Checklist — pre-defence recheck (2026-12-09, evening)

Executed checks (all commands run this session; results observed, not assumed):

| Area | Check | Result |
|---|---|---|
| Git | Branch `cycle2/crossfit-equivalence`, HEAD history, tree state | Clean after commit (0 modified); 141 tracked files; **0 tracked** `data/Derm7pt|PH2|features` paths; 0 secret-pattern files; no remote configured (not pushed, owner decision) |
| Notebook | nbformat validate; error outputs; output coverage; section order | Valid; 54 cells (30 code, 23 markdown + title); **0 errors; 0 code cells without outputs**; order: title → verdicts → how-to-read → **defence reading path** → §0–§8 → §9 (banner) → **§9b Cycle 2** → §10 → §11 → rerun |
| Defence HTML | Contains §9b + defence path; regenerated from current notebook | Yes (1.7 MB) |
| Notebook integrity note | One uncommitted heading edit found in working tree («§9b» prefix stripped) | Restored committed version for cross-reference consistency |
| Thesis PDF | Fresh pdflatex+bibtex×3 rebuild; pages; undefined refs/citations; `??` in text | **55 pp.; 0 undefined; 0 `??`**; `main.pdf` ≡ `Concept-CBM-Final-Report.pdf` (copied after rebuild) |
| Journal PDF | Fresh rebuild with bibtex pass | **11 pp.; 0 undefined** after proper aux sequencing (an intermediate stale-aux pass showed warnings — resolved, not shipped) |
| Tests | `pytest tests/test_cycle2.py` | **6 passed** |
| Frozen manifest | SHA-256 vs `cycle2_frozen_manifest.sha256` | 25 mismatches, **all in the intentionally-updated set**: 7 audit docs (addenda), 14 thesis files (Cycle-2 completion), `README.md`, notebook + defence HTML. **0 mismatches in `experiments/*` (S30–36), `data/manifests/`, or original figures** |
| Numbers consistency | E1/E2/E3 headline values re-read from `results*.json` vs README/manuscript/thesis/guide claims | 7/7 exact matches; equivalence claim present consistently in all four documents |
| E1 rerun | One block re-executed earlier | Bit-identical per-repeat CSV |

## Known open items (owner/department, cannot be closed here)

1. ~~Supervisor name blank~~ — **filled 2026-12-09**: Ashifur Rahman (ASR), Lecturer, Dept. of CSE (specializations as provided); title page re-rendered on page 1 and rebuilt clean. Proofread spelling/designation against department records.
2. **BUBT format compliance unconfirmed** — no official department guideline was supplied; layout is conventional A4/12pt/1.5. Reconcile margins/declarations/page rules before university submission.
3. **Journal submission mechanics** — move `journal-manuscript/` content into publisher `elsarticle` template; verify aims/APC; post arXiv (owner account).
4. **Push (Gate 3)** — remote untouched this cycle by owner instruction.

## Defence-day file map

| Show | Path |
|---|---|
| Thesis (print/PDF) | `Concept-CBM-Report-Overleaf/main.pdf` |
| Notebook demo | `concept_cbm_guidelines_defence.html` (or `.ipynb`, §9b after §9) |
| Talk track + Q&A | `research_audit/DEFENCE_DEMO_GUIDE.md` |
| Journal version | `journal-manuscript/main.pdf` |
| Full audit trail | `research_audit/FINAL_RESEARCH_ASSESSMENT.md` (Cycle-2 addendum) |
