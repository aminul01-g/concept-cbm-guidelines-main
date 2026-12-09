# Research Contribution Defence — Concept-CBM Guidelines

**Date:** 2026-12-05 · Companion to `INDEPENDENT_SCIENTIFIC_AUDIT.md`. Answers are
evidence-bound; "demonstrated" means supported by artifacts inspected in this cycle
(notebook embedded outputs, `data/`, Session 30 outputs) at the confidence stated there.

## 1. What is genuinely original about this research?

Narrowly, three measurement contributions — no new model, dataset, or concept-generation
method (all prior art, Literature Matrix rows 1–12):

1. **The diagnosis-coded-prefix analysis and its experimental follow-up.** Identifying
   that Derm7pt's filename prefix is a diagnosis code (Cramér's V = 0.584 with the label)
   and quantifying what random folding does to CBM equivalence claims under that grouping
   (Sessions 26 + 30). Grouped-CV leakage itself is known (Yagis 2021); applying it to
   CBM cost claims under a *diagnosis-coded* grouping variable is the novel slot.
2. **The empirical encoding ablation.** Session 27 bounded encodings theoretically;
   Session 30 fitted both and found the AUROC penalty ≈ 0 (−0.002), refuting the naive
   extrapolation from the accuracy ceiling.
3. **The estimand-sensitivity demonstration.** Per-repeat vs pooled-OOF contrasts for the
   same fitted models differ by up to ~0.03 AUROC — enough to flip an equivalence reading.
   Documented with both estimands reported, not selected.

## 2. Why should the research community care?

Because "the bottleneck costs nothing" is a load-bearing claim in CBM deployment
arguments, and this project shows — preregistered, on the field's standard clinical
benchmark — that the claim is **folding-scheme- and estimand-sensitive for hard CBMs**
(per-repeat grouped cost ≈0.04 AUROC) while **robust for soft CBMs**. Anyone citing
random-fold Derm7pt/CUB-style equivalence for a hard bottleneck should now have to say
which folding and which estimand they mean. The identifiability record (when a
guideline-conditioning contrast *cannot* be estimated, and why) is separately reusable
by anyone designing LLM-curation studies.

## 3. What is the strongest evidence supporting the contribution?

Session 30 (new this cycle): preregistered before execution; alignment gates on the
534-case pool; both encoders; sanity gate vs Session 24 triggered, investigated to a
specific cause (regularization), amended transparently with the v1 sensitivity retained;
bit-identical rerun. Headline numbers (v2, per-repeat): BB random−grouped folding effect
+0.026 R50 [0.013, 0.040] / +0.013 DermLIP [0.006, 0.020]; grouped hard-CBM cost
−0.044 / −0.039 with pooled-OOF bootstrap inconclusive; oracle encoding diff −0.002.
Behind it, Session 24's powered decomposition (remote artifacts; notebook §19) supplies
the random-fold baseline Session 30 stress-tests.

## 4. What are the most serious weaknesses?

(Detail: Audit §4, Peer Review R1–R3.)
- The headline causal question (guideline conditioning, H2) is **unidentifiable** — arms
  converged to identical banks; prospective C2 is empty. Nothing in this cycle rescues it.
- The showcase notebook execution's agent **did not run** (`invalid_fallback`); agent
  claims rest only on the prospective cached-call record.
- No patient IDs (prefix ≠ patient), single dataset family, PH² is consistency-only.
- Soft-CBM miscalibration hidden by AUROC; DermLIP features licence-restricted;
  displayed-explanation orientation fragility (S25).

## 5. What would a skeptical reviewer challenge?

Exactly the five unresolved items in `INDEPENDENT_PEER_REVIEW.md` §Summary — novelty
scope, H2 identifiability, agent provenance, grouped-fold class-disjointness, and
licence/reproducibility of the DermLIP arm. The defence is not to win those arguments
but to have pre-empted them in writing with evidence (preregistration, both estimands,
fallback disclosure) so the review discusses the measurement contribution rather than
the framing.

## 6. Why is the work still valuable if its results are negative?

Because the negatives are *localised*: the oracle gap is shown not to be head shape
(S28 remedy controls close ≤3.3%), not the concept set (oracle ≈ published rule, §5),
and not encoding choice in AUROC terms (S30 H-B) — it is concept prediction from frozen
features, and even that stops binding at power under random folds (S24). A negative
result that eliminates three wrong explanations and bounds the fourth is infrastructure
for the next study, not a failed project. The same applies to H2: "unidentifiable FSM"
is a design lesson (force bank divergence; log calls; abort-don't-fallback) that
RQ4′ operationalises.

## 7. What would the next meaningful scientific investigation be?

In order (detail: `RECOMMENDED_RESEARCH_DIRECTION.md`):
1. **RQ4′** — a preregistered agent-identifiability experiment with a pulled/pinned model,
   abort-on-failure provenance, forced bank divergence across guideline arms, and grouped-fold
   concept-accuracy endpoints. This is the only experiment that can convert H2 from
   unidentifiable to testable.
2. **Calibration study** on saved S30 OOF predictions (reliability/ECE/slopes by
   condition × folding) — cheap, reviewer-critical.
3. **Manuscript merge** of S27/S30 corrections + R50-primary licence reframing, then
   submission to a specialist venue (see Readiness Assessment).
4. Only then: multi-dataset extension under properly obtained licences.

The one-sentence defence: *this project does not show that guideline-conditioned agents
improve concept bottlenecks — it shows, with preregistered and reproducible evidence,
which parts of the bottleneck story survive powered, grouped, and re-estimanded scrutiny,
and precisely which question must be redesigned before it can be asked.*

---

## Cycle-2 defence addendum (2026-12-09)

1. **What is genuinely original now?** Measurement-level only: first paired
   cross-fitted-vs-legacy mediation-cost estimate on Derm7pt, first preregistered-margin
   equivalence test (established at ±0.03 pooled, not ±0.02), first filtered-vs-unfiltered
   quantification with exact 609 reconstruction, permutation-null folding dissection.
   Explicitly **not** original: CBMs, stacking, TOST/DeLong, rough-set ceilings/filter
   (Nápoles et al. 2026), grouped CV.
2. **Why should the community care?** Because "mediation costs nothing" claims in this
   literature are routinely made under exactly the three protocols shown here to move
   the answer (in-sample training, random folds, filtered pools, unnamed estimands).
3. **Strongest evidence:** E1 paired contrasts on identical folds (legacy reproduces
   frozen S30/36 exactly; correction small and pessimistic — no rescue narrative);
   E2 DeLong+bootstrap concordance; E3 three-gate pool reconstruction.
4. **Most serious weaknesses (say them first):** single small dataset; no patient IDs;
   pooled-equivalence estimand is an ensemble; frozen features/linear heads; no
   clinician validation; DermLIP sensitivity-only licensing.
5. **Skeptical reviewer will say:** "textbook stacking + textbook TOST on one dataset" —
   agree, and pivot to components 2–3: the value is showing the *combined* protocol
   sensitivity and the filtered-pool effect size, with receipts.
6. **Why valuable if negative?** Hard-CBM deficit and ±0.02 non-equivalence are
   informative negatives: they bound what Derm7pt can certify and prevent over-claiming
   from the filtered pool.
7. **Next investigation:** (a) clinician concept-annotation study (protocol written,
   needs collaborators); (b) multi-site data with patient IDs; (c) only then, a new
   method claim. A larger LLM agent study is *not* the priority — E5 shows the
   deterministic route dominates it scientifically here.

**Alignment warning:** the frozen defence HTML/notebook predate Cycle 2. Do not present
from them for Cycle-2 claims until regenerated. The journal manuscript
(`journal-manuscript/`) is the current canonical claim set.
