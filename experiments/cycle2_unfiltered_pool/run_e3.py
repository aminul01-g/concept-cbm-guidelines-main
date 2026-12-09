"""Cycle 2 E3 — unfiltered (609-case) pool sensitivity, ResNet-50 only.

Preregistered in research_audit/CYCLE2_PREREGISTRATION.md (E3). Pool identities are
reconstructed and gated in cycle2_common.load_pool609(); any gate failure aborts.
CLIP features exist only for the 534 pool, hence ResNet-50 only (declared).
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cycle2_common as C  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.metrics import roc_auc_score  # noqa: E402

OUT = Path(__file__).resolve().parent


def checklist_rule(c_bin_row):
    # Notebook §1 scoring convention (frozen record): majors PN/BWV/vascular x2,
    # streaks/pigmentation/regression/dots x1, on the POSITIVE raw-string sets.
    # Weights [2,1,1,1,1,2,2] reproduce the frozen 0.9443 (n=80) / 0.9533 (534).
    w = np.array([2, 1, 1, 1, 1, 2, 2], float)
    return float(w @ c_bin_row)


def main():
    t0 = time.time()
    d = C.load_pool609()
    y, groups = d["y"], d["groups"]
    print("609 gates:", d["gates"], "positives:", int(y.sum()), flush=True)
    rule = np.array([checklist_rule(r) for r in d["c_bin"]])
    rule_auc = float(roc_auc_score(y, rule))

    all_rows, pooled_all = [], {}
    for scheme in ("random", "grouped"):
        folds = C.folds_for(y, groups, scheme, n_repeats=10, n_splits=5)
        inner = "grouped" if scheme == "grouped" else "random"
        rows, pooled = C.run_cv(d["X"], y, d["c_lvl"], d["c_bin"], groups, scheme,
                                folds, inner,
                                assert_group_disjoint=(scheme == "grouped"))
        for row in rows:
            row.update({"encoder": "r50", "scheme": scheme, "pool": "unfiltered609"})
        all_rows.extend(rows)
        for cond, p in pooled.items():
            pooled_all[f"r50__{scheme}__{cond}"] = p
        print(f"{scheme} done {time.time()-t0:.1f}s", flush=True)

    metrics = pd.DataFrame(all_rows)[["encoder", "scheme", "pool", "repeat",
                                      "condition", "auroc"]]
    metrics.to_csv(OUT / "per_repeat_metrics.csv", index=False)
    cell = (metrics.groupby(["encoder", "scheme", "condition"])
            .agg(auroc_mean=("auroc", "mean"), auroc_sd=("auroc", "std"))
            .reset_index())
    cell.to_csv(OUT / "condition_metrics.csv", index=False)
    print(cell.round(4).to_string(index=False))

    def diffs(scheme, a, b):
        ma = metrics[(metrics.scheme == scheme) & (metrics.condition == a)] \
            .sort_values("repeat")["auroc"].to_numpy()
        mb = metrics[(metrics.scheme == scheme) & (metrics.condition == b)] \
            .sort_values("repeat")["auroc"].to_numpy()
        return ma - mb

    contrasts = {}
    for scheme in ("random", "grouped"):
        for cond in ("CBM3-S-3lvl", "CBM3-L-3lvl", "CBM3-S-bin", "CBM3-L-bin"):
            contrasts[f"{scheme} xfit-legacy {cond}"] = C.summarise_diffs(
                diffs(scheme, f"xfit_{cond}", f"legacy_{cond}"))
        for variant in ("xfit", "legacy"):
            for cond in ("CBM3-S-3lvl", "CBM3-L-3lvl"):
                contrasts[f"{scheme} {variant} {cond}-BB"] = C.summarise_diffs(
                    diffs(scheme, f"{variant}_{cond}", "BB"))

    # Pooled-OOF equivalence-style CIs for the key gaps on this pool (descriptive;
    # primary equivalence testing is E2 on the 534 pool).
    pooled_gaps = {}
    for scheme in ("random", "grouped"):
        for variant in ("xfit", "legacy"):
            for cond in ("CBM3-S-3lvl", "CBM3-L-3lvl"):
                pooled_gaps[f"{scheme} {variant} {cond}-BB"] = C.equivalence_report(
                    y, pooled_all[f"r50__{scheme}__{variant}_{cond}"],
                    pooled_all[f"r50__{scheme}__BB"], margins=(0.05,))

    results = {
        "experiment": "cycle2 E3 unfiltered 609 pool (ResNet-50)",
        "preregistration": "research_audit/CYCLE2_PREREGISTRATION.md (E3)",
        "pool_gates": d["gates"],
        "n_cases": int(len(y)), "n_melanoma": int(y.sum()),
        "checklist_rule_auroc_609": rule_auc,
        "config": {"C_BB": C.C_BB, "C_concept": C.C_CONCEPT, "C_label": C.C_LABEL,
                   "n_pca": C.N_PCA, "n_repeats": 10, "n_splits": 5,
                   "inner_seed": "910000 + 100*repeat + fold"},
        "versions": C.versions(),
        "contrasts_repeat_level": contrasts,
        "pooled_oof_gaps": pooled_gaps,
        "runtime_seconds_total": round(time.time() - t0, 1),
    }
    C.dump_json(results, OUT / "results.json")
    np.savez(OUT / "oof_pooled.npz", **pooled_all)
    print(f"DONE {time.time()-t0:.1f}s -> {OUT}")


if __name__ == "__main__":
    main()
