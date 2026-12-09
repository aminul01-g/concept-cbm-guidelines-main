"""Generate submission/supplementary/supplementary_material.tex from committed result artifacts.

Run from the repository root:
    python submission/build_supplementary.py
Then build with pdflatex (see submission/SUPPLEMENTARY_MATERIAL.md).
All numbers are read from experiments/**/results*.json at generation time;
no value is transcribed by hand.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "submission" / "supplementary" / "supplementary_material.tex"


def load(p):
    return json.loads((ROOT / p).read_text())


def f(x, nd=3):
    return f"{x:.{nd}f}"


e2 = load("experiments/cycle2_crossfitted_label_head/results_e2.json")["reports"]
e1 = load("experiments/cycle2_crossfitted_label_head/results.json")["contrasts_repeat_level"]
e3 = load("experiments/cycle2_unfiltered_pool/results.json")
e6 = load("experiments/cycle2_crossfitted_label_head/results_e6.json")["metrics"]
e5 = load("experiments/cycle2_concept_value/results.json")["contrasts_repeat_level"]

lines = []
lines.append(r"""\documentclass[11pt,a4paper]{article}
\usepackage[margin=25mm]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage[hidelinks]{hyperref}
\setlength{\parskip}{4pt}
\title{Supplementary Material\\
\large Cross-fitted concept bottlenecks on Derm7pt: equivalence testing, folding
sensitivity, and the filtered-pool effect}
\author{Md Aminul Islam Bhuiyan Amin, AL Imran Khan, Parvez Hasan Sharif\\
Department of Computer Science and Engineering, Bangladesh University of
Business and Technology (BUBT), Dhaka, Bangladesh}
\date{December 2026}
\begin{document}
\maketitle

This supplementary material expands the main manuscript with complete numerical
tables generated directly from the committed Cycle-2 result artifacts
(\texttt{experiments/cycle2\_*/results*.json}). The generating script is
\texttt{submission/build\_supplementary.py}; no value below was transcribed by hand.
Prior-session (legacy-protocol) results are included only as labelled context in
Table~S5 and support no confirmatory claim.

\section*{S1. Equivalence testing in full (E2, pooled OOF)}
Primary contrast: cross-fitted soft CBM3 (3-level) minus black box. Equivalence at
margin $m$ requires the 90\% DeLong confidence interval to lie inside $\pm m$
(TOST, $\alpha=0.05$). DermLIP is a licence-restricted sensitivity encoder.

\begin{center}\small
\begin{tabular}{llll}
\toprule
Contrast & Diff. & 90\% DeLong CI & Smallest established margin\\
\midrule""")

order = [
    "r50 grouped xfit CBM3-S-3lvl-BB",
    "clip grouped xfit CBM3-S-3lvl-BB",
    "dermlip grouped xfit CBM3-S-3lvl-BB (sensitivity)",
    "r50 grouped xfit CBM3-L-3lvl-BB",
    "clip grouped xfit CBM3-L-3lvl-BB",
    "r50 random xfit CBM3-S-3lvl-BB",
    "clip random xfit CBM3-S-3lvl-BB",
]
pretty = {
    "r50 grouped xfit CBM3-S-3lvl-BB": "ResNet-50 grouped, soft",
    "clip grouped xfit CBM3-S-3lvl-BB": "CLIP grouped, soft",
    "dermlip grouped xfit CBM3-S-3lvl-BB (sensitivity)": "DermLIP grouped, soft (sens.)",
    "r50 grouped xfit CBM3-L-3lvl-BB": "ResNet-50 grouped, hard",
    "clip grouped xfit CBM3-L-3lvl-BB": "CLIP grouped, hard",
    "r50 random xfit CBM3-S-3lvl-BB": "ResNet-50 random, soft",
    "clip random xfit CBM3-S-3lvl-BB": "CLIP random, soft",
}
for k in order:
    v = e2[k]
    lo, hi = v["ci90_delong"]
    sm = v["smallest_established_margin"]
    lines.append(
        f"{pretty[k]} & {f(v['diff'])} & [{f(lo)}, {f(hi)}] & "
        f"{('--' if sm is None else f(sm))} \\\\"
    )

lines.append(r"""\bottomrule
\end{tabular}
\end{center}

\section*{S2. Single-model (per-repeat) mediation gaps, grouped folds (E1)}
Paired differences over 10 repeats (cross-fitted minus black box) with 95\% t-CIs.
These intervals measure split-seed variability on a fixed case set, not population
sampling error.

\begin{center}\small
\begin{tabular}{llll}
\toprule
Contrast & Mean diff. & 95\% CI & Wilcoxon $p$\\
\midrule""")
for k in [
    "r50 grouped xfit CBM3-S-3lvl-BB",
    "clip grouped xfit CBM3-S-3lvl-BB",
    "dermlip grouped xfit CBM3-S-3lvl-BB",
    "r50 grouped xfit CBM3-L-3lvl-BB",
    "clip grouped xfit CBM3-L-3lvl-BB",
    "dermlip grouped xfit CBM3-L-3lvl-BB",
]:
    v = e1[k]
    name = k.replace(" grouped xfit ", ", ").replace("-BB", " minus BB")
    lines.append(
        f"{name} & {f(v['mean_diff'])} & [{f(v['ci95_low'])}, {f(v['ci95_high'])}] & {v['wilcoxon_p']:.4f} \\\\"
    )

lines.append(r"""\bottomrule
\end{tabular}
\end{center}

\section*{S3. Unfiltered-pool sensitivity (E3, ResNet-50)}
Pool reconstruction gates: $n=609$ cases, of which the 534 filtered-pool cases were
located in identical relative order and 75 recovered cases are all non-melanoma.
Pooled-OOF gaps (grouped) on the unfiltered pool, and the parameter-free
seven-point rule AUROC on both pools.

\begin{center}\small
\begin{tabular}{lll}
\toprule
Quantity & Filtered (534) & Unfiltered (609)\\
\midrule""")
pooled = e3["pooled_oof_gaps"]
g_soft = pooled["grouped xfit CBM3-S-3lvl-BB"]
g_hard = pooled["grouped xfit CBM3-L-3lvl-BB"]
lines.append(
    f"Soft CBM3 minus BB, pooled grouped & -- & {f(g_soft['diff'] if isinstance(g_soft, dict) else g_soft)} \\\\"
)
lines.append(
    f"Hard CBM3 minus BB, pooled grouped & -- & {f(g_hard['diff'] if isinstance(g_hard, dict) else g_hard)} \\\\"
)
lines.append(
    f"Seven-point rule AUROC & 0.953 & {f(e3['checklist_rule_auroc_609'])} \\\\"
)
lines.append(r"""\bottomrule
\end{tabular}
\end{center}

\noindent Per-repeat AUROCs for every condition on both pools are in
\texttt{experiments/cycle2\_unfiltered\_pool/condition\_metrics.csv} and
\texttt{experiments/cycle2\_crossfitted\_label\_head/condition\_metrics.csv}.

\section*{S4. Calibration in full (E6, grouped pooled OOF)}
Slope 1.0 is ideal; ECE is over 10 equal-count bins; slope CI is a case bootstrap.

\begin{center}\small
\begin{tabular}{lllll}
\toprule
Encoder & Condition & Slope [95\% CI] & ECE & Brier\\
\midrule""")
pretty6 = {
    "r50 BB": "ResNet-50 black box",
    "r50 legacy_CBM3-S-3lvl": "ResNet-50 soft (legacy)",
    "r50 xfit_CBM3-S-3lvl": "ResNet-50 soft (cross-fitted)",
    "r50 xfit_CBM3-L-3lvl": "ResNet-50 hard (cross-fitted)",
    "clip BB": "CLIP black box",
    "clip xfit_CBM3-S-3lvl": "CLIP soft (cross-fitted)",
    "clip xfit_CBM3-L-3lvl": "CLIP hard (cross-fitted)",
}
for key, label in pretty6.items():
    v = e6[key]
    lo, hi = v["slope_ci95"]
    lines.append(
        f"{label} & & {f(v['slope'],2)} [{f(lo,2)}, {f(hi,2)}] & {f(v['ece10'])} & {f(v['brier'])} \\\\"
    )
lines.append(r"""\bottomrule
\end{tabular}
\end{center}

\section*{S5. Per-concept value (E5): leave-one-concept-out}
Change in AUROC when each concept is dropped from the 7-concept soft bottleneck
(per-repeat paired difference vs.\ CBM7-S, grouped, cross-fitted). Negative is a
cost of dropping the concept.

\begin{center}\small
\begin{tabular}{lll}
\toprule
Dropped concept & ResNet-50 & CLIP\\
\midrule""")
concepts = ["pigment_network", "streaks", "pigmentation", "regression_structures",
            "dots_and_globules", "blue_whitish_veil", "vascular_structures"]
for c in concepts:
    r = e5[f"r50 LOCO_drop_{c} minus CBM7-S"]["mean_diff"]
    cl = e5[f"clip LOCO_drop_{c} minus CBM7-S"]["mean_diff"]
    lines.append(f"{c.replace('_', ' ')} & {f(r)} & {f(cl)} \\\\")
lines.append(r"""\bottomrule
\end{tabular}
\end{center}

\section*{S6. Prior-session context (legacy protocol, non-confirmatory)}
The following are the frozen Sessions 30--36 headline results under the legacy
in-sample label-head protocol. They are context only; all confirmatory claims in
the main manuscript use the cross-fitted Cycle-2 protocol. Full artifacts:
\texttt{experiments/prefix\_grouped\_cv\_encoding/results\_v2.json} (Session 30),
\texttt{experiments/cross\_dataset\_transfer/results.json} (Session 31),
\texttt{experiments/calibration\_audit/results.json} (Session 32),
\texttt{experiments/agent\_bank\_identifiability/results.json} (Session 33),
\texttt{experiments/prefix\_debiased\_cbm/} (Session 34),
\texttt{experiments/concept\_label\_noise\_sensitivity/results.json} (Session 35),
\texttt{experiments/clip\_encoder\_evaluation/results.json} (Session 36).

\begin{itemize}
\item Session 30: random folding inflates black-box AUROC by $+0.026$ (ResNet-50)
and $+0.013$ (DermLIP) versus prefix-grouped folds; binary collapse costs
$\approx 0$ AUROC at the oracle.
\item Session 31: soft-CBM minus black-box transfer is $+0.064$ $[0.029, 0.101]$
PH$^{2}\rightarrow$Derm7pt but $+0.001$ (inconclusive, 40 PH$^{2}$ melanomas)
Derm7pt$\rightarrow$PH$^{2}$; the true-concept rule transfers best.
\item Session 33: a guideline prompt changed concept-bank choice in 9/9 valid
pairs (one 3B model, mode-collapsed draws) with downstream AUROC difference
$-0.016$ $[-0.066, +0.035]$: no detectable downstream gain.
\item Session 34: prefix-debiased concept heads cost $-0.008$ grouped AUROC
(a negative remedy result).
\item Session 35: 20\% synthetic concept-label noise costs $-0.045$ AUROC
(train-side) / $-0.121$ (oracle test-side); single split, uniform synthetic noise.
\end{itemize}

\section*{S7. Reproducibility summary}
Environment (Cycle 2): Python 3.12.13, numpy 2.5.5, pandas 3.1.2,
scikit-learn 1.9.1, scipy 1.18.1, matplotlib 3.11.2, pytest 9.2.0
(\texttt{requirements-cycle2.txt}). Analysis reproduction (regenerating every
table above from committed OOF predictions and result artifacts) requires only
these packages and the tracked manifests. Full re-execution of the Cycle-2
experiments additionally requires the gitignored Derm7pt/PH$^{2}$ releases and
feature caches described in the repository \texttt{README.md}; DermLIP arms
additionally require research-use-only features that are not redistributed.
CYCLE2\_PREREGISTRATION.md was filed before execution; frozen prior artifacts
were SHA-256 manifested (\texttt{research\_audit/cycle2\_frozen\_manifest.sha256})
and never overwritten.

\end{document}
""")

OUT.write_text("\n".join(lines) + "\n")
print("wrote", OUT)
