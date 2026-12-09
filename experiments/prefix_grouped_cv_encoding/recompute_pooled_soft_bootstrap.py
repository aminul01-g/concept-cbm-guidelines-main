"""Audit archive (added 2026-12-09): pooled-OOF soft-CBM bootstrap CIs for Session 30.

The thesis (chapter4) quotes pooled repeat-averaged-OOF soft-minus-BB point
estimates and case-bootstrap 95% CIs for ResNet-50/DermLIP grouped folds.
Those intervals were computed only inside concept_cbm_guidelines.ipynb
(section 2, pooled_boot) and never archived in results_v2.json. This script
replicates that notebook computation exactly (same committed
oof_predictions_v2.npz, same rng stream default_rng(0), same call order
r50-random, r50-grouped, dermlip-random, dermlip-grouped, B=2000) and writes
pooled_soft_bootstrap_audit.json. No model is refit; this is a re-display of
committed predictions. Estimand: AUROC of repeat-averaged OOF predictions
(pooled/ensemble), case-bootstrap CI conditional on those fixed predictions.
"""
import json
from pathlib import Path

import numpy as np
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
oof = np.load(HERE / "oof_predictions_v2.npz")
y = oof["y"]
rng = np.random.default_rng(0)


def pooled_boot(enc, scheme, cond):
    ph, pl = oof[f"{enc}__{scheme}__{cond}"], oof[f"{enc}__{scheme}__BB"]
    pt = float(roc_auc_score(y, ph) - roc_auc_score(y, pl))
    boots = []
    for _ in range(2000):
        idx = rng.integers(0, len(y), len(y))
        if len(set(y[idx])) < 2:
            continue
        boots.append(roc_auc_score(y[idx], ph[idx]) - roc_auc_score(y[idx], pl[idx]))
    return {"point": pt,
            "ci95_low": float(np.percentile(boots, 2.5)),
            "ci95_high": float(np.percentile(boots, 97.5)),
            "B": len(boots)}


out = {"provenance": "audit-added 2026-12-09; replicates notebook section 2 pooled_boot exactly",
       "source_predictions": "experiments/prefix_grouped_cv_encoding/oof_predictions_v2.npz",
       "estimand": "pooled repeat-averaged OOF (ensemble), soft CBM3-S-3lvl minus BB, case bootstrap",
       "results": {}}
for enc in ("r50", "dermlip"):
    for scheme in ("random", "grouped"):
        out["results"][f"{enc} {scheme}"] = pooled_boot(enc, scheme, "CBM3-S-3lvl")
        print(enc, scheme, out["results"][f"{enc} {scheme}"])

(HERE / "pooled_soft_bootstrap_audit.json").write_text(json.dumps(out, indent=2))
print("wrote", HERE / "pooled_soft_bootstrap_audit.json")
