"""Cycle 2 E5 — deterministic concept-value decomposition (preregistered E5).

Grouped folds (Session-30 seeds), cross-fitted label heads, 3-level soft concepts.
One set of 7 concept heads per fold; label heads for BB, CBM7-S, CBM3-S, seven
leave-one-concept-out CBM6-S and seven single-concept CBM1-S conditions.
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cycle2_common as C  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.decomposition import PCA  # noqa: E402
from sklearn.linear_model import LogisticRegression  # noqa: E402
from sklearn.metrics import roc_auc_score  # noqa: E402
from sklearn.preprocessing import StandardScaler  # noqa: E402

OUT = Path(__file__).resolve().parent
ALL7 = list(range(7))


def subset_cols(idxs):
    cols = []
    for ci in idxs:
        cols.extend([3 * ci, 3 * ci + 1, 3 * ci + 2])
    return cols


def main():
    t0 = time.time()
    d = C.load_pool534()
    y, groups, c_lvl = d["y"], d["groups"], d["c_lvl"]
    conditions = ["BB", "CBM7-S", "CBM3-S"] \
        + [f"LOCO_drop_{C.CONCEPTS[i]}" for i in ALL7] \
        + [f"SINGLE_{C.CONCEPTS[i]}" for i in ALL7]
    rows_all, pooled_all = [], {}
    for enc in ("r50", "clip"):
        X = d["encoders"][enc]
        rep_probs = {c: [] for c in conditions}
        for r, fold_list in enumerate(C.folds_for(y, groups, "grouped")):
            oof = {c: np.full(len(y), np.nan) for c in conditions}
            for f, (tr, te) in enumerate(fold_list):
                scaler = StandardScaler().fit(X[tr])
                pca = PCA(C.N_PCA, svd_solver="randomized", random_state=r) \
                    .fit(scaler.transform(X[tr]))
                Ztr = pca.transform(scaler.transform(X[tr]))
                Zte = pca.transform(scaler.transform(X[te]))
                # inner OOF soft concept matrix (all 7), cross-fitted
                oof_soft = np.full((len(tr), 21), np.nan)
                for itr, ite in C.inner_positions(y[tr], groups[tr], "grouped",
                                                  910000 + 100 * r + f):
                    im = C.fit_concept_models(Ztr[itr], c_lvl[tr][itr], ALL7, "3lvl")
                    oof_soft[ite] = C.soft_matrix(im, Ztr[ite], "3lvl")
                assert not np.isnan(oof_soft).any()
                models = C.fit_concept_models(Ztr, c_lvl[tr], ALL7, "3lvl")
                soft_te = C.soft_matrix(models, Zte, "3lvl")
                bb = LogisticRegression(C=C.C_BB, max_iter=1000).fit(Ztr, y[tr])
                oof["BB"][te] = bb.predict_proba(Zte)[:, 1]
                subsets = {"CBM7-S": ALL7, "CBM3-S": C.CBM3}
                for i in range(7):
                    subsets[f"LOCO_drop_{C.CONCEPTS[i]}"] = [j for j in ALL7 if j != i]
                    subsets[f"SINGLE_{C.CONCEPTS[i]}"] = [i]
                for name, idxs in subsets.items():
                    cols = subset_cols(idxs)
                    lh = LogisticRegression(C=C.C_LABEL, max_iter=1000) \
                        .fit(oof_soft[:, cols], y[tr])
                    oof[name][te] = lh.predict_proba(soft_te[:, cols])[:, 1]
            for c in conditions:
                assert not np.isnan(oof[c]).any()
                rep_probs[c].append(oof[c])
                rows_all.append({"encoder": enc, "repeat": r, "condition": c,
                                 "auroc": float(roc_auc_score(y, oof[c]))})
        for c in conditions:
            pooled_all[f"{enc}__{c}"] = np.mean(rep_probs[c], axis=0)
        print(f"{enc} done {time.time()-t0:.1f}s", flush=True)

    metrics = pd.DataFrame(rows_all)
    metrics.to_csv(OUT / "per_repeat_metrics.csv", index=False)
    cell = (metrics.groupby(["encoder", "condition"]).agg(
        auroc_mean=("auroc", "mean"), auroc_sd=("auroc", "std")).reset_index())
    cell.to_csv(OUT / "condition_metrics.csv", index=False)
    print(cell.round(4).to_string(index=False))

    contrasts = {}
    for enc in ("r50", "clip"):
        def arr(cond):
            return metrics[(metrics.encoder == enc) & (metrics.condition == cond)] \
                .sort_values("repeat")["auroc"].to_numpy()
        base = arr("CBM7-S")
        for cond in conditions:
            if cond != "CBM7-S":
                contrasts[f"{enc} {cond} minus CBM7-S"] = C.summarise_diffs(arr(cond) - base)
        contrasts[f"{enc} CBM7-S minus BB"] = C.summarise_diffs(base - arr("BB"))
        contrasts[f"{enc} CBM3-S minus BB"] = C.summarise_diffs(arr("CBM3-S") - arr("BB"))

    results = {
        "experiment": "cycle2 E5 concept value decomposition (grouped, cross-fitted)",
        "preregistration": "research_audit/CYCLE2_PREREGISTRATION.md (E5)",
        "concepts": C.CONCEPTS, "cbm3_indices": C.CBM3,
        "config": {"n_pca": C.N_PCA, "C_concept": C.C_CONCEPT, "C_label": C.C_LABEL,
                   "C_BB": C.C_BB, "n_repeats": 10, "n_splits": 5},
        "versions": C.versions(),
        "contrasts_repeat_level": contrasts,
        "runtime_seconds_total": round(time.time() - t0, 1),
    }
    C.dump_json(results, OUT / "results.json")
    np.savez(OUT / "oof_pooled.npz", **pooled_all)
    print(f"DONE {time.time()-t0:.1f}s -> {OUT}")


if __name__ == "__main__":
    main()
