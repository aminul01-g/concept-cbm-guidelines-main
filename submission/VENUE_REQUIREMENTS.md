# Venue Requirements — Concept-CBM Guidelines submission

**Prepared:** 2026-12-09 · **Primary target:** *Artificial Intelligence in Medicine*
(Elsevier) · **Alternatives:** *Journal of Biomedical Informatics* (Elsevier),
*Scientific Reports* (Springer Nature).

Requirements below were checked against publisher sources on 2026-12-09 (see Sources).
Elsevier's guide pages blocked direct fetching in this environment; Elsevier items are
taken from official-domain search excerpts (elsevier.com / sciencedirect.com) and are
marked accordingly. **Re-verify every item on the publisher site at submission time** —
no requirement below should be treated as pre-approved.

## 1. Primary target: Artificial Intelligence in Medicine (AIM)

- **Publisher / ISSN:** Elsevier, 0933-3657. Hybrid journal (subscription route: no
  publication fee; open-access route: Article Publishing Charge **USD 3,440 excluding
  taxes**, per the ScienceDirect journal page).
- **Scope fit:** original articles on the theory and practice of AI in medicine,
  medically-oriented human biology, and health care. This manuscript is an AI-methods
  measurement/evaluation study in dermoscopy — a specialist-journal-sized contribution,
  explicitly **not** a new-model or clinical-system claim. This matches the venue class
  selected in `research_audit/PUBLICATION_READINESS_ASSESSMENT.md` (Cycle-2 addendum).
- **Abstract:** ≤ 250 words (official guide excerpt). **Keywords:** 1–7 (official guide
  excerpt). The submission version (`submission/manuscript/`) has a 249-word structured
  abstract (crude count) and 7 keywords.
- **References:** numbered style (elsarticle-num in the submission version).
- **Highlights:** the submission version includes 5 highlights (Elsevier format);
  the guide excerpt marks highlights optional via secondary summary — include them;
  they are harmless if unused.
- **Declarations:** Elsevier requires competing-interest, funding, and author-contribution
  (CRediT) statements at submission. Drafts with explicit `AUTHOR TO CONFIRM` markers are
  in `submission/manuscript/main.tex`, `submission/CONTRIBUTIONS_STATEMENT.md`,
  `submission/CONFLICT_OF_INTEREST.md`, and `submission/ETHICS_AND_DISCLOSURES.md`.
- **Data/code:** Elsevier expects a data availability statement; the manuscript and
  `submission/DATA_AVAILABILITY_STATEMENT.md` / `CODE_AVAILABILITY_STATEMENT.md` provide
  repository-linked statements with licence restrictions stated.

## 2. Alternative 1: Journal of Biomedical Informatics (JBI)

- **Publisher / ISSN:** Elsevier, 1532-0464. Hybrid; APC **USD 3,550 excluding taxes**
  (ScienceDirect journal page excerpt).
- **Scope fit:** biomedical informatics methodology and evaluation rigour; the journal
  emphasises methodological innovation over applications/evaluations. Our reporting-
  standards contribution fits, but the innovation bar is higher than AIM's.
- **Abstract:** structured, ≤ 300 words, headings Objective / Methods / Results /
  Conclusion (official guide excerpt). Our structured abstract would need heading
  renaming only.
- **Use as:** second choice if AIM rejects on scope/novelty grounds.

## 3. Alternative 2: Scientific Reports

- **Publisher / ISSN:** Springer Nature, 2045-2322 (online). Fully open access;
  APC USD 2,850 / EUR 2,490 / GBP 2,290 list (DOAJ record; verify on the publisher
  APC page at submission). Soundness-based review (no novelty threshold of the
  selective-journal type) — the realistic fallback for a qualified measurement result.
- **Verified from the official submission guidelines (fetched 2026-12-09):**
  - Abstract ≤ 200 words, **unstructured** (no section headings), no references/figures.
  - ≤ 6 keywords. Title ≤ 20 words, single scientifically accurate sentence, no puns.
  - Main text ideally ≤ 4,500 words (excluding Abstract/Methods/References/legends)
    and ≤ 11 typeset pages (recommended, not strict). ≤ 8 display items recommended.
  - References ≤ 60, Nature style (numbered in square brackets, sequential).
  - Mandatory: cover letter (corresponding-author affiliation/contact; why the work
    fits; suggested/excluded referees; prior editor discussion), data availability
    statement, competing interests statement, author contributions statement.
  - Supplementary information as a single PDF ≤ 50 MB; figures ≥ 300 dpi or vector.
  - Statistical reporting: named tests, n, exact P values, multiplicity handling.
- **Adaptation needed if chosen:** unstructured ≤200-word abstract (current structured
  249-word abstract must be rewritten), ≤6 keywords, Nature reference style,
  IMRaD-with-Methods-at-end structure. The submission manuscript is AIM-formatted;
  do not submit it unchanged to Scientific Reports.

## 4. Compliance of the submitted package (checked 2026-12-09)

| Requirement | Status |
|---|---|
| Title ≤ 20 words (13 words) | ✅ both venues |
| Abstract ≤ 250 (AIM) / ≤ 200 unstructured (Sci Rep) | ✅ AIM version (249 w, structured); ❌ Sci Rep as-is (needs rewrite, §3) |
| Keywords ≤ 7 (AIM) / ≤ 6 (Sci Rep) | ✅ AIM (7); Sci Rep needs 6 |
| Publisher template compiles clean | ✅ AIM elsarticle build: 0 LaTeX errors |
| Highlights | ✅ included in AIM version |
| CRediT / funding / competing interests | ⚠️ drafts with AUTHOR TO CONFIRM placeholders — **blocker until authors complete** |
| Corresponding-author email | ⚠️ repository contact only — **blocker** |
| Data/code availability statements | ✅ manuscript + standalone statements |
| Supplementary PDF | ✅ `submission/supplementary/supplementary_material.pdf` (3 pp.) |
| APC decision | ⏳ author decision: AIM subscription route (no fee) vs open access (USD 3,440 + tax) |

## 5. Venues explicitly not recommended

Top-tier ML conferences (NeurIPS/ICML/ICLR main track) and MICCAI main track: no new
method, single small dataset, no human study — a predictable wasted review cycle
(prior assessment, reaffirmed). IEEE JBHI: topical fit but selective for a
sensitivity study without a new method. No predatory or pay-to-publish outlets are
under consideration; all three venues above are established publisher journals.

## Sources (accessed 2026-12-09)

- Scientific Reports submission guidelines (official, nature.com/srep/author-instructions/submission-guidelines) — fetched in full.
- Artificial Intelligence in Medicine guide for authors & journal page (elsevier.com / sciencedirect.com, official-domain excerpts: abstract limit, keywords, APC USD 3,440).
- Journal of Biomedical Informatics guide for authors & journal page (elsevier.com / sciencedirect.com excerpts: structured abstract ≤300 words, APC USD 3,550).
- Scientific Reports APC list price via DOAJ record (USD 2,850).
- Prior internal decision record: `research_audit/PUBLICATION_READINESS_ASSESSMENT.md`.
