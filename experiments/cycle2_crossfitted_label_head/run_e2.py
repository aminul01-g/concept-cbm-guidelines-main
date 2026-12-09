"""Cycle 2 E2 — equivalence testing on E1 cross-fitted pooled OOF (preregistered E2).

Primary: CBM3-S-3lvl (xfit) - BB, grouped folds, ResNet-50 and CLIP.
Criterion: equivalent at margin m iff the 90% DeLong CI lies inside +/-m (TOST).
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


def holm(pvals):
    ordered = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(ordered); out = {}; running = 0.0
    for i, (name, p) in enumerate(ordered):
        adj = min(1.0, max(running, (m - i) * p)); out[name] = adj; running = adj
    return out


def main():
    d = C.load_pool534()
    y = d["y"]
    oof = np.load(OUT / "oof_pooled.npz")
    metrics = pd.read_csv(OUT / "per_repeat_metrics.csv")

    def rep_diffs(enc, scheme, a, b):
        ma = metrics[(metrics.encoder == enc) & (metrics.scheme == scheme)
                     & (metrics.condition == a)].sort_values("repeat")["auroc"].to_numpy()
        mb = metrics[(metrics.encoder == enc) & (metrics.scheme == scheme)
                     & (metrics.condition == b)].sort_values("repeat")["auroc"].to_numpy()
        return C.summarise_diffs(ma - mb)

    report = {}
    primary_p = {}
    for enc in ("r50", "clip"):
        for scheme in ("grouped", "random"):
            for cond in ("CBM3-S-3lvl", "CBM3-L-3lvl"):
                key = f"{enc} {scheme} xfit {cond}-BB"
                rep = C.equivalence_report(
                    y, oof[f"{enc}__{scheme}__xfit_{cond}"],
                    oof[f"{enc}__{scheme}__BB"])
                rep["repeat_level"] = rep_diffs(enc, scheme, f"xfit_{cond}", "BB")
                report[key] = rep
        primary_p[f"{enc} grouped xfit CBM3-S-3lvl-BB"] = \
            report[f"{enc} grouped xfit CBM3-S-3lvl-BB"]["margins"]["0.05"]["tost_p"]
    # DermLIP grouped sensitivity (not in any primary claim)
    rep = C.equivalence_report(y, oof["dermlip__grouped__xfit_CBM3-S-3lvl"],
                               oof["dermlip__grouped__BB"])
    rep["repeat_level"] = rep_diffs("dermlip", "grouped", "xfit_CBM3-S-3lvl", "BB")
    report["dermlip grouped xfit CBM3-S-3lvl-BB (sensitivity)"] = rep

    holm_primary = holm(primary_p)
    for name, adj in holm_primary.items():
        report[name]["tost_p_margin0.05_holm2"] = adj

    results = {
        "experiment": "cycle2 E2 equivalence (DeLong/TOST) on E1 cross-fitted OOF",
        "preregistration": "research_audit/CYCLE2_PREREGISTRATION.md (E2)",
        "criterion": "equivalent at margin m iff 90% DeLong CI inside +/-m (TOST alpha=0.05)",
        "margins": [0.05, 0.03, 0.02],
        "versions": C.versions(),
        "reports": report,
    }
    C.dump_json(results, OUT / "results_e2.json")

    # Figure: pooled diff + 90/95% DeLong CIs vs margins, primary contrasts
    keys = [k for k in report if "grouped xfit" in k and "sensitivity" not in k]
    fig, ax = plt.subplots(figsize=(8.5, 1.1 * len(keys) + 1.6))
    for i, k in enumerate(reversed(keys)):
        r = report[k]
        lo90, hi90 = r["ci90_delong"]; lo95, hi95 = r["ci95_delong"]
        ax.errorbar(r["diff"], i, xerr=[[r["diff"] - lo95], [hi95 - r["diff"]]],
                    fmt="o", color="#333333", capsize=3, label="95% DeLong CI" if i == 0 else None)
        ax.errorbar(r["diff"], i, xerr=[[r["diff"] - lo90], [hi90 - r["diff"]]],
                    fmt="o", color="#b2182b", capsize=5, label="90% DeLong CI (TOST)" if i == 0 else None)
        ax.annotate(k, (0, i), xytext=(4, 6), textcoords="offset points", fontsize=8)
    for mg, style in ((0.02, ":"), (0.03, "--"), (0.05, "-")):
        ax.axvline(mg, color="#08519c", linestyle=style, linewidth=1)
        ax.axvline(-mg, color="#08519c", linestyle=style, linewidth=1)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.set_yticks([])
    ax.set_xlabel("AUROC difference: cross-fitted soft/hard CBM3-3lvl minus black box (grouped folds, pooled OOF)")
    ax.set_title("E2: equivalence margins ±0.02 / ±0.03 / ±0.05 AUROC")
    ax.legend(fontsize=8, loc="lower right"); ax.grid(axis="x", linestyle="--", alpha=0.4)
    fig.tight_layout(); fig.savefig(OUT / "fig_e2_equivalence.png", dpi=150)
    print(json.dumps({k: {"diff": round(v["diff"], 4),
                          "ci90": [round(x, 4) for x in v["ci90_delong"]],
                          "smallest_margin": v["smallest_established_margin"]}
                      for k, v in report.items()}, indent=1))


if __name__ == "__main__":
    main()
