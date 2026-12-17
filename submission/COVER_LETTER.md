# Cover Letter (draft) — Artificial Intelligence in Medicine

> Draft prepared 2026-12-09. Bracketed items require author completion before use.
> Do not submit with placeholders.

[Date]

Editor-in-Chief
*Artificial Intelligence in Medicine*

Dear Editor,

We submit our manuscript, **"Cross-fitted concept bottlenecks on Derm7pt: equivalence
testing, folding sensitivity, and the filtered-pool effect"**, for consideration as an
original research article.

**Problem.** Concept bottleneck models are widely reported to match black-box accuracy,
but on the Derm7pt dermoscopy benchmark such equivalence claims typically rest on
in-sample label-head training, random folds despite diagnosis-coded filename prefixes,
and a label-dependently filtered case pool. Each choice can move the conclusion.

**Contribution.** In a preregistered measurement study with frozen ResNet-50 and CLIP
features, we (i) pair the legacy in-sample protocol against cross-fitted label-head
training on identical folds, (ii) test soft-CBM/black-box equivalence with DeLong
intervals against preregistered margins (equivalence is established at ±0.03 AUROC
in the pooled estimand, not at ±0.02), (iii) quantify the filtered-pool effect on an
exactly reconstructed unfiltered 609-case pool (oracle AUROC 0.957 → 0.924), (iv)
identify prefix identity — not fold construction — as the carrier of the
grouping effect via a permutation null, (v) decompose per-concept value
deterministically, and (vi) show that cross-fitting rotates calibration across 1.0
even where discrimination is unchanged. We make no claim to a new model, dataset, or
clinical system; the contribution is a set of minimum reporting standards for CBM
equivalence claims.

**Fit.** The work is an AI-methods evaluation study in medical imaging with fully
disclosed limitations (single small public dataset, no patient identifiers, no human
validation, no clinical use). We believe it fits the journal's remit for rigorous
evaluation methodology in AI in medicine.

All code, the preregistration, configurations, seeds, and result artifacts are
publicly available at https://github.com/aminul01-g/concept-cbm-guidelines-main under the
MIT License (code/text); dataset redistribution restrictions are stated in the
manuscript. [AUTHOR TO CONFIRM: competing interests, funding, CRediT contributions,
corresponding-author email, prior discussion with an editor, suggested/excluded
referees.]

Thank you for considering our manuscript.

Sincerely,
[AUTHOR TO CONFIRM: name, affiliation, email — corresponding author]
Department of Computer Science and Engineering, Bangladesh University of Business
and Technology (BUBT), Dhaka, Bangladesh
