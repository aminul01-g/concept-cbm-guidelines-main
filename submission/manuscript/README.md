# Submission manuscript (Artificial Intelligence in Medicine)

Publisher-template submission version of the Cycle-2 journal manuscript.
The preserved draft remains in `../../journal-manuscript/` — do not edit it for
submission; edit this copy.

## Contents

- `main.tex` — elsarticle (Elsevier, numbered references) source.
- `references.bib` — 20 entries; two records corrected during submission prep
  (Mahinpei et al. title/authors; Oikarinen et al. full author list).
- `figures/` — 6 manuscript figures (identical files to the draft).
- `elsarticle.cls`, `elsarticle-num.bst`, `elsarticle-num-names.bst` — official
  Elsevier template files from the CTAN `elsarticle` bundle (LPPL; Copyright
  Elsevier Ltd). Included so the PDF builds from this repository alone.
- `main.pdf` — built submission PDF (preprint layout; pagination will change
  under publisher typesetting).

## Build

```bash
pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
```

Verified 2026-12-09: 0 LaTeX errors, no undefined citations.

## Differences from the preserved draft

1. elsarticle template (draft used the generic `article` class).
2. Structured abstract compressed to the venue limit (249 words by crude count;
   draft was ~359 words with the same findings).
3. Highlights added (5 bullets).
4. Data and code availability paragraph rewritten — the draft's unescaped
   backticks/asterisks rendered garbled in the draft PDF (see
   `../REPOSITORY_SUBMISSION_AUDIT.md` §3). A similar path-formatting fix was
   applied in Methods.
5. Table 1 fitted to text width.
6. Declaration sections added (CRediT, competing interest, funding, ethics) —
   currently explicit `AUTHOR TO CONFIRM` placeholders; **must be completed by
   the authors before submission** (see `../CONTRIBUTIONS_STATEMENT.md`,
   `../CONFLICT_OF_INTEREST.md`, `../ETHICS_AND_DISCLOSURES.md`).

No scientific result, number, or conclusion was altered in this conversion.
