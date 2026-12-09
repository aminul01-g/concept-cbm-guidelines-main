"""Cycle 2 E1 — cross-fitted vs legacy (in-sample) label-head training.

Preregistered in research_audit/CYCLE2_PREREGISTRATION.md (E1) before execution.
Protocol otherwise identical to Session 30 v2 (same outer folds, PCA, C values).

Usage:
  python run_e1.py                     # all blocks sequentially, then merge
  python run_e1.py --block ENC SCHEME  # one block, checkpointed to partial files
  python run_e1.py --merge-only        # merge existing partial files
The committed partial_* files are per-block checkpoints from the original
execution (verified content-identical to the merged outputs, 2026-12-09
audit). merge() performs no hash/freshness check: never merge partials left
by an interrupted or superseded run without verifying them first.
Thread limits should be set by the caller (e.g. OMP_NUM_THREADS=6) — the small
logistic fits thrash under full BLAS oversubscription.
"""
import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cycle2_common as C  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

OUT = Path(__file__).resolve().parent
BLOCKS = [("r50", "random"), ("r50", "grouped"),
          ("clip", "random"), ("clip", "grouped"),
          ("dermlip", "grouped")]  # DermLIP: sensitivity only, grouped per preregistration


def run_block(block):
    enc, scheme = block
    d = C.load_pool534()
    y, groups = d["y"], d["groups"]
    folds = C.folds_for(y, groups, scheme, n_repeats=10, n_splits=5)
    inner = "grouped" if scheme == "grouped" else "random"
    rows, pooled = C.run_cv(d["encoders"][enc], y, d["c_lvl"], d["c_bin"], groups,
                            scheme, folds, inner,
                            assert_group_disjoint=(scheme == "grouped"))
    for row in rows:
        row.update({"encoder": enc, "scheme": scheme})
    return rows, pooled


def partial_paths(enc, scheme):
    return (OUT / f"partial_{enc}_{scheme}.csv", OUT / f"partial_{enc}_{scheme}.npz")


def run_and_checkpoint(block):
    enc, scheme = block
    t0 = time.time()
    rows, pooled = run_block(block)
    csv_path, npz_path = partial_paths(enc, scheme)
    pd.DataFrame(rows)[["encoder", "scheme", "repeat", "condition", "auroc"]] \
        .to_csv(csv_path, index=False)
    np.savez(npz_path, **pooled)
    print(f"{enc} {scheme}: {time.time()-t0:.1f}s -> {csv_path.name}", flush=True)


def merge():
    t0 = time.time()
    all_rows, pooled_all = [], {}
    for enc, scheme in BLOCKS:
        csv_path, npz_path = partial_paths(enc, scheme)
        all_rows.extend(pd.read_csv(csv_path).to_dict("records"))
        with np.load(npz_path) as z:
            for cond in z.files:
                pooled_all[f"{enc}__{scheme}__{cond}"] = z[cond]
    metrics = pd.DataFrame(all_rows)[
        ["encoder", "scheme", "repeat", "condition", "auroc"]]
    metrics.to_csv(OUT / "per_repeat_metrics.csv", index=False)
    cell = (metrics.groupby(["encoder", "scheme", "condition"])
            .agg(auroc_mean=("auroc", "mean"), auroc_sd=("auroc", "std"))
            .reset_index())
    cell.to_csv(OUT / "condition_metrics.csv", index=False)
    print(cell.round(4).to_string(index=False))

    def diffs(enc, scheme, a, b):
        ma = metrics[(metrics.encoder == enc) & (metrics.scheme == scheme)
                     & (metrics.condition == a)].sort_values("repeat")["auroc"].to_numpy()
        mb = metrics[(metrics.encoder == enc) & (metrics.scheme == scheme)
                     & (metrics.condition == b)].sort_values("repeat")["auroc"].to_numpy()
        return ma - mb

    contrasts = {}
    for enc, schemes in (("r50", ("random", "grouped")), ("clip", ("random", "grouped")),
                         ("dermlip", ("grouped",))):
        for scheme in schemes:
            for cond in ("CBM3-S-3lvl", "CBM3-L-3lvl", "CBM3-S-bin", "CBM3-L-bin"):
                contrasts[f"{enc} {scheme} xfit-legacy {cond}"] = \
                    C.summarise_diffs(diffs(enc, scheme, f"xfit_{cond}", f"legacy_{cond}"))
            for variant in ("xfit", "legacy"):
                for cond in ("CBM3-S-3lvl", "CBM3-L-3lvl"):
                    contrasts[f"{enc} {scheme} {variant} {cond}-BB"] = \
                        C.summarise_diffs(diffs(enc, scheme, f"{variant}_{cond}", "BB"))

    results = {
        "experiment": "cycle2 E1 cross-fitted vs legacy label head",
        "preregistration": "research_audit/CYCLE2_PREREGISTRATION.md (E1)",
        "config": {"C_BB": C.C_BB, "C_concept": C.C_CONCEPT, "C_label": C.C_LABEL,
                   "C_oracle": C.C_ORACLE, "n_pca": C.N_PCA, "n_repeats": 10,
                   "n_splits": 5, "inner_splits": 5,
                   "inner_seed": "910000 + 100*repeat + fold",
                   "blocks": [list(b) for b in BLOCKS],
                   "dermlip_role": "sensitivity only (research-use-only licence)"},
        "versions": C.versions(),
        "contrasts_repeat_level": contrasts,
        "runtime_seconds_note": "sum of block runtimes; see per-block logs",
    }
    C.dump_json(results, OUT / "results.json")
    np.savez(OUT / "oof_pooled.npz", **pooled_all)
    print(f"MERGED -> {OUT} ({time.time()-t0:.1f}s merge)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--block", nargs=2, metavar=("ENC", "SCHEME"))
    ap.add_argument("--merge-only", action="store_true")
    args = ap.parse_args()
    if args.block:
        run_and_checkpoint((args.block[0], args.block[1]))
    elif args.merge_only:
        merge()
    else:
        for block in BLOCKS:
            run_and_checkpoint(block)
        merge()


if __name__ == "__main__":
    main()
