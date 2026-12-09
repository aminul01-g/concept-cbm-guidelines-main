"""Generate all journal-manuscript figures from Cycle-2 (and copied E2/E6) artifacts."""
import json
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent / "figures"
OUT.mkdir(parents=True, exist_ok=True)
E1 = ROOT / "experiments/cycle2_crossfitted_label_head"
E3 = ROOT / "experiments/cycle2_unfiltered_pool"
E5 = ROOT / "experiments/cycle2_concept_value"


def save(fig, name):
    fig.savefig(OUT / name, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


# ---- Fig 1: protocol schematic (legacy vs cross-fitted label-head training) ----
fig, ax = plt.subplots(figsize=(10, 3.4))
ax.set_xlim(0, 10); ax.set_ylim(0, 3.4); ax.axis("off")
def box(x, y, w, h, text, fc="#e8eef7", fs=8.5):
    ax.add_patch(mpatches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04",
                                         fc=fc, ec="#33527a", lw=1.1))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs)
def arrow(x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="->", color="#33527a", lw=1.2))
box(0.1, 1.2, 1.7, 1.0, "Frozen features\nResNet-50 / CLIP\n(train fold only)")
box(2.1, 1.2, 1.6, 1.0, "Scaler + PCA-128\n(fit on train fold)")
box(4.0, 1.2, 1.7, 1.0, "Concept heads\n(3 checklist concepts)")
box(6.0, 2.15, 1.9, 0.95, "LEGACY: label head on\nin-sample concept\nprobabilities", "#fdebd0")
box(6.0, 0.35, 1.9, 0.95, "CROSS-FITTED: label head\non inner OOF concept\npredictions", "#dff0d8", fs=8)
box(8.2, 1.2, 1.7, 1.0, "Melanoma\nprobability\nAUROC / calibration")
for (x1, y1, x2, y2) in [(1.8, 1.7, 2.1, 1.7), (3.7, 1.7, 4.0, 1.7),
                        (5.7, 1.8, 6.0, 2.5), (5.7, 1.6, 6.0, 0.95),
                        (7.9, 2.5, 8.2, 1.95), (7.9, 0.95, 8.2, 1.45)]:
    arrow(x1, y1, x2, y2)
ax.text(5.0, 3.25, "Outer test fold is never used to fit scaler, PCA, concept heads, or label head",
        ha="center", fontsize=9, style="italic")
save(fig, "fig1_protocol.png")

# ---- Fig 2: per-repeat xfit-BB gaps, grouped folds (single-model estimand) ----
e1 = json.loads((E1 / "results.json").read_text())["contrasts_repeat_level"]
rows = []
for key in ["r50 grouped xfit CBM3-S-3lvl-BB", "r50 grouped xfit CBM3-L-3lvl-BB",
            "clip grouped xfit CBM3-S-3lvl-BB", "clip grouped xfit CBM3-L-3lvl-BB",
            "dermlip grouped xfit CBM3-S-3lvl-BB", "dermlip grouped xfit CBM3-L-3lvl-BB"]:
    v = e1[key]
    rows.append((key.replace(" grouped xfit ", " ").replace("dermlip", "DermLIP (sens.)"),
                 v["mean_diff"], v["ci95_low"], v["ci95_high"]))
fig, ax = plt.subplots(figsize=(8.5, 3.6))
for i, (label, m, lo, hi) in enumerate(reversed(rows)):
    ax.errorbar(m, i, xerr=[[m - lo], [hi - m]], fmt="o", capsize=3,
                color="#b2182b" if "CBM3-L" in label else "#08519c")
    ax.text(hi + 0.004, i, label, va="center", fontsize=8.5)
ax.axvline(0, color="black", lw=0.9)
for mg in (0.03, 0.05):
    ax.axvline(mg, color="#08519c", linestyle="--", lw=0.8)
    ax.axvline(-mg, color="#08519c", linestyle="--", lw=0.8)
ax.set_yticks([])
ax.set_xlim(-0.105, 0.075)
ax.set_xlabel("AUROC difference vs black box (per-repeat mean, 95% t CI over 10 repeats; grouped folds)")
ax.set_title("E1: cross-fitted CBM minus black box — soft (blue) ≈ 0, hard (red) trails")
ax.grid(axis="x", linestyle="--", alpha=0.4)
save(fig, "fig2_e1_gaps.png")

# ---- Fig 3: filtered 534 vs unfiltered 609 (ResNet-50, grouped, xfit) ----
c534 = pd.read_csv(E1 / "condition_metrics.csv")
c609 = pd.read_csv(E3 / "condition_metrics.csv")
def get(df, cond, scheme="grouped", enc="r50", pool534=True):
    sub = df[(df.condition == cond) & (df.scheme == scheme)]
    if "encoder" in sub:
        sub = sub[sub.encoder == enc]
    return float(sub.auroc_mean.iloc[0])
conds = [("BB", "BB"), ("xfit_CBM3-S-3lvl", "Soft CBM3"), ("xfit_CBM3-L-3lvl", "Hard CBM3"),
         ("OR7-3lvl", "Oracle OR7")]
fig, ax = plt.subplots(figsize=(8.5, 4.0))
x = np.arange(len(conds)); wdt = 0.36
v534 = [get(c534, c) for c, _ in conds]
v609 = [get(c609, c) for c, _ in conds]
ax.bar(x - wdt / 2, v534, wdt, label="Filtered pool (n=534)")
ax.bar(x + wdt / 2, v609, wdt, label="Unfiltered pool (n=609)")
for xi, (a, b) in enumerate(zip(v534, v609)):
    ax.annotate(f"{a:.3f}", (xi - wdt / 2, a), ha="center", va="bottom", fontsize=8)
    ax.annotate(f"{b:.3f}", (xi + wdt / 2, b), ha="center", va="bottom", fontsize=8)
ax.set_xticks(x); ax.set_xticklabels([l for _, l in conds])
ax.set_ylim(0.6, 1.0); ax.set_ylabel("AUROC (per-repeat mean, grouped folds)")
ax.set_title("E3: the label-dependent filter flatters every condition (ResNet-50, cross-fitted)")
ax.legend(); ax.grid(axis="y", linestyle="--", alpha=0.4)
save(fig, "fig3_e3_pools.png")

# ---- Fig 4: E5 leave-one-concept-out (vs CBM7-S) ----
e5 = json.loads((E5 / "results.json").read_text())["contrasts_repeat_level"]
concepts = ["pigment_network", "streaks", "pigmentation", "regression_structures",
            "dots_and_globules", "blue_whitish_veil", "vascular_structures"]
fig, ax = plt.subplots(figsize=(8.5, 4.2))
ypos = np.arange(len(concepts))[::-1]
for j, enc in enumerate(("r50", "clip")):
    off = 0.18 if j == 0 else -0.18
    for i, cname in enumerate(concepts):
        v = e5[f"{enc} LOCO_drop_{cname} minus CBM7-S"]
        ax.errorbar(v["mean_diff"], ypos[i] + off,
                    xerr=[[v["mean_diff"] - v["ci95_low"]], [v["ci95_high"] - v["mean_diff"]]],
                    fmt="o", ms=4, capsize=2, label=enc.upper() if i == 0 else None,
                    color="#08519c" if enc == "r50" else "#dd6600")
ax.set_yticks(ypos); ax.set_yticklabels([c.replace("_", " ") for c in concepts], fontsize=9)
ax.axvline(0, color="black", lw=0.9)
ax.set_xlabel("AUROC change when concept is dropped from 7-concept soft CBM (per-repeat, grouped)")
ax.set_title("E5: concept value — dropping blue-whitish veil hurts most (R50); vascular is redundant")
ax.legend(); ax.grid(axis="x", linestyle="--", alpha=0.4)
save(fig, "fig4_e5_loco.png")

# ---- Fig 5/6: reuse E2/E6 figures ----
shutil.copy(E1 / "fig_e2_equivalence.png", OUT / "fig5_e2_equivalence.png")
shutil.copy(E1 / "fig_e6_reliability.png", OUT / "fig6_e6_reliability.png")
print("copied fig5_e2_equivalence.png, fig6_e6_reliability.png")
