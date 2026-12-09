"""Cycle 2 E6 — calibration of E1 cross-fitted models (preregistered E6).

Grouped folds, pooled repeat-averaged OOF (same estimand as Session 32).
Intercept/slope via logistic recalibration; ECE over 10 equal-count bins;
case-bootstrap CIs (1000 resamples, seed 999) for slope and ECE.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cycle2_common as C  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib import pyplot as plt  # noqa: E402

OUT = Path(__file__).resolve().parent
CONDS = ["BB", "xfit_CBM3-S-3lvl", "xfit_CBM3-L-3lvl", "legacy_CBM3-S-3lvl"]


def boot_calibration(y, p, B=1000, seed=999):
    rng = np.random.default_rng(seed)
    slopes, eces = [], []
    for _ in range(B):
        idx = rng.integers(0, len(y), len(y))
        if len(set(y[idx])) < 2:
            continue
        m = C.calibration_metrics(y[idx], p[idx])
        slopes.append(m["slope"]); eces.append(m["ece10"])
    return {"slope_ci95": [float(np.percentile(slopes, 2.5)), float(np.percentile(slopes, 97.5))],
            "ece_ci95": [float(np.percentile(eces, 2.5)), float(np.percentile(eces, 97.5))],
            "B": len(slopes)}


def main():
    d = C.load_pool534()
    y = d["y"]
    oof = np.load(OUT / "oof_pooled.npz")
    rows, bins_rows = [], []
    for enc in ("r50", "clip", "dermlip"):
        for cond in CONDS:
            p = oof[f"{enc}__grouped__{cond}"]
            m = C.calibration_metrics(y, p)
            m.update(boot_calibration(y, p))
            m.update({"encoder": enc, "condition": cond})
            rows.append(m)
            order = np.argsort(p)
            for bi, b in enumerate(np.array_split(order, 10)):
                bins_rows.append({"encoder": enc, "condition": cond, "bin": bi,
                                  "n": len(b), "mean_pred": float(p[b].mean()),
                                  "frac_pos": float(y[b].mean())})
            print(enc, cond, {k: round(m[k], 3) for k in ("intercept", "slope", "ece10", "brier")},
                  flush=True)
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "calibration_metrics.csv", index=False)
    pd.DataFrame(bins_rows).to_csv(OUT / "reliability_bins_grouped.csv", index=False)

    results = {
        "experiment": "cycle2 E6 calibration of cross-fitted models (grouped, pooled OOF)",
        "preregistration": "research_audit/CYCLE2_PREREGISTRATION.md (E6)",
        "versions": C.versions(),
        "metrics": {f"{r['encoder']} {r['condition']}": {
            "intercept": float(r["intercept"]), "slope": float(r["slope"]),
            "ece10": float(r["ece10"]), "brier": float(r["brier"]),
            "slope_ci95": [float(x) for x in r["slope_ci95"]],
            "ece_ci95": [float(x) for x in r["ece_ci95"]]} for r in rows},
    }
    C.dump_json(results, OUT / "results_e6.json")

    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2), sharey=True)
    bins = pd.DataFrame(bins_rows)
    for ax, enc in zip(axes, ("r50", "clip")):
        for cond, style in (("BB", "-"), ("xfit_CBM3-S-3lvl", "-"), ("xfit_CBM3-L-3lvl", "--")):
            sub = bins[(bins.encoder == enc) & (bins.condition == cond)]
            ax.plot(sub.mean_pred, sub.frac_pos, style + "o", label=cond, ms=4)
        ax.plot([0, 1], [0, 1], "k:", linewidth=1)
        ax.set_title(f"{enc} (grouped, cross-fitted)")
        ax.set_xlabel("mean predicted probability"); ax.grid(linestyle="--", alpha=0.4)
        ax.legend(fontsize=8)
    axes[0].set_ylabel("observed melanoma fraction")
    fig.suptitle("E6: calibration reliability (10 equal-count bins, pooled OOF)")
    fig.tight_layout(); fig.savefig(OUT / "fig_e6_reliability.png", dpi=150)
    print("DONE")


if __name__ == "__main__":
    main()
