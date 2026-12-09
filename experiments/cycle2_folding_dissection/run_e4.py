"""Cycle 2 E4 — folding-scheme dissection (preregistered E4).

(a) Per-fold prevalence ranges (random vs grouped). (b) Leave-one-prefix-out.
(c) Prefix-label permutation null (ResNet-50). (d) Class-disjointness census.
Cross-fitted label heads throughout (legacy variant also computed in LOPO repeats
where affordable: LOPO is a single 33-fold pass).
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


def pooled_aucs(y, pooled):
    return {c: float(roc_auc_score(y, p)) for c, p in pooled.items()}


def main():
    t0 = time.time()
    d = C.load_pool534()
    y, groups = d["y"], d["groups"]
    uniq = sorted(set(groups))

    # (a) + (d): fold census from the preregistered generators
    census = {}
    for scheme in ("random", "grouped"):
        prevs, sizes, single_class_te = [], [], 0
        total_folds = 0
        for fold_list in C.folds_for(y, groups, scheme, n_repeats=10, n_splits=5):
            for tr, te in fold_list:
                prevs.append(float(y[te].mean())); sizes.append(len(te))
                total_folds += 1
                if scheme == "grouped" and len(set(y[te])) < 2:
                    single_class_te += 1
        census[scheme] = {"fold_prevalence_min": float(min(prevs)),
                          "fold_prevalence_max": float(max(prevs)),
                          "fold_prevalence_mean": float(np.mean(prevs)),
                          "fold_size_min": int(min(sizes)), "fold_size_max": int(max(sizes)),
                          "n_folds": total_folds,
                          "single_class_test_folds": int(single_class_te)}
    # prefix class census
    prefix_rows = []
    for gname in uniq:
        m = groups == gname
        prefix_rows.append({"prefix": gname, "n": int(m.sum()),
                            "n_melanoma": int(y[m].sum()),
                            "single_class": bool(len(set(y[m])) < 2)})
    pd.DataFrame(prefix_rows).to_csv(OUT / "prefix_census.csv", index=False)
    print("census:", json.dumps(census), flush=True)

    # (b) leave-one-prefix-out, cross-fitted (+legacy for the paired contrast)
    lopo_folds = []
    for gname in uniq:
        te = np.where(groups == gname)[0]
        tr = np.where(groups != gname)[0]
        lopo_folds.append((tr, te))
    lopo = {}
    for enc in ("r50", "clip"):
        rows, pooled = C.run_cv(d["encoders"][enc], y, d["c_lvl"], d["c_bin"], groups,
                                "grouped", [lopo_folds], "grouped",
                                assert_group_disjoint=True)
        lopo[enc] = {"per_repeat_rows": rows, "pooled_auroc": pooled_aucs(y, pooled)}
        np.savez(OUT / f"lopo_oof_{enc}.npz",
                 **{c: p for c, p in pooled.items()})
        print(f"LOPO {enc} done {time.time()-t0:.1f}s", flush=True)

    # (c) permutation null: shuffled group labels, same group sizes, ResNet-50.
    perm_results = {}
    for pidx, seed in enumerate((555001, 555002, 555003)):
        rng = np.random.default_rng(seed)
        gperm = rng.permutation(groups)
        folds = C.folds_for(y, gperm, "grouped", n_repeats=5, n_splits=5)
        rows, pooled = C.run_cv(d["encoders"]["r50"], y, d["c_lvl"], d["c_bin"],
                                gperm, "grouped", folds, "grouped",
                                assert_group_disjoint=True,
                                do_legacy=False, do_crossfit=True)
        perm_results[f"perm{pidx}_seed{seed}"] = {
            "pooled_auroc": pooled_aucs(y, pooled),
            "mean_repeat_auroc": {c: float(np.mean(
                [r["auroc"] for r in rows if r["condition"] == c]))
                for c in pooled}}
        print(f"perm {pidx} done {time.time()-t0:.1f}s", flush=True)

    results = {
        "experiment": "cycle2 E4 folding dissection",
        "preregistration": "research_audit/CYCLE2_PREREGISTRATION.md (E4)",
        "fold_census": census,
        "prefix_census_summary": {
            "n_prefixes": len(uniq),
            "n_single_class_prefixes": int(sum(r["single_class"] for r in prefix_rows)),
            "single_class_prefixes": [r["prefix"] for r in prefix_rows if r["single_class"]]},
        "lopo": {enc: {"pooled_auroc": v["pooled_auroc"]} for enc, v in lopo.items()},
        "permutation_null_r50_xfit": perm_results,
        "versions": C.versions(),
        "runtime_seconds_total": round(time.time() - t0, 1),
    }
    C.dump_json(results, OUT / "results.json")
    pd.DataFrame([{"encoder": enc, **{f"cond_{c}": a for c, a in v["pooled_auroc"].items()}}
                  for enc, v in lopo.items()]).to_csv(OUT / "lopo_pooled_auroc.csv", index=False)
    print(f"DONE {time.time()-t0:.1f}s -> {OUT}")


if __name__ == "__main__":
    main()
