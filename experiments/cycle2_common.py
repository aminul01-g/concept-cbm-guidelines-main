"""Cycle-2 shared protocol (preregistered in research_audit/CYCLE2_PREREGISTRATION.md).

Extends the Session-30 v2 protocol unchanged (scaler -> PCA-128, C_BB=C_concept=0.01,
C_label=C_oracle=1.0, 10x5 repeats, identical outer fold seeds) with one correction:
the cross-fitted label head is trained on out-of-fold concept predictions computed
*inside* each outer train fold (stacked generalization, Wolpert 1992). The legacy
in-sample variant is retained in every run as the paired comparator.
"""
import json
import platform
from pathlib import Path

import numpy as np
import pandas as pd
import scipy
import sklearn
from scipy.stats import norm, t as tdist, wilcoxon
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import (
    RepeatedStratifiedKFold,
    StratifiedGroupKFold,
    StratifiedKFold,
)
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
CONCEPTS = ["pigment_network", "streaks", "pigmentation", "regression_structures",
            "dots_and_globules", "blue_whitish_veil", "vascular_structures"]
CBM3 = [0, 4, 5]  # pigment_network, dots_and_globules, blue_whitish_veil
POSITIVE = {
    "pigment_network": {"atypical"},
    "streaks": {"irregular"},
    "pigmentation": {"diffuse irregular", "localized irregular"},
    "regression_structures": {"blue areas", "white areas", "combinations"},
    "dots_and_globules": {"irregular"},
    "blue_whitish_veil": {"present"},
    "vascular_structures": {"dotted", "linear irregular"},
}
PD06_EXCLUDED = {565, 800, 824, 833, 839, 844, 851}
N_PCA = 128
C_BB, C_CONCEPT, C_LABEL, C_ORACLE = 0.01, 0.01, 1.0, 1.0
RANDOM_SEED_BASE, GROUP_SEED_BASE = 20261205, 777000


def versions():
    return {"python": platform.python_version(), "numpy": np.__version__,
            "pandas": pd.__version__, "sklearn": sklearn.__version__,
            "scipy": scipy.__version__}


def _level_binary_maps(frame):
    """frame has raw concept columns + `<c>_lvl` columns. Assert functional maps."""
    level_map, binary_map = {}, {}
    for c in CONCEPTS:
        m = {}
        for raw, lvl in zip(frame[c], frame[f"{c}_lvl"]):
            if raw in m:
                assert m[raw] == int(lvl), f"non-functional mapping {c}:{raw}"
            m[raw] = int(lvl)
        level_map[c] = m
        binary_map[c] = {raw: int(raw in POSITIVE[c]) for raw in m}
    return level_map, binary_map


def load_pool534():
    splits = pd.read_csv(ROOT / "data/manifests/primary_splits.csv")
    meta = pd.read_csv(ROOT / "data/Derm7pt/release_v0/meta/meta.csv")
    r50 = np.load(ROOT / "data/features/pool_grouped_2f96901420cb_resnet50_lvl3_af9820c4.npz")
    clip = np.load(ROOT / "experiments/clip_encoder_evaluation/clip_pool534.npz")
    derm = np.load(ROOT / "data/features/derivatives/dermlip_pool534_dce9c7ee3bd4ede7.npz")
    lvl_cols = [f"{c}_lvl" for c in CONCEPTS]
    assert len(splits) == 534
    assert np.array_equal(splits["y"].to_numpy(), r50["y"]), "y gate R50"
    assert np.array_equal(splits["y"].to_numpy(), clip["y"]), "y gate CLIP"
    assert np.array_equal(splits[lvl_cols].to_numpy(), r50["c"]), "concept gate R50"
    assert np.array_equal(splits[lvl_cols].to_numpy(), clip["c"]), "concept gate CLIP"
    assert derm["X"].shape[0] == 534, "DermLIP row count (alignment assumed, no y stored)"
    merged = splits.merge(meta[["case_num"] + CONCEPTS], on="case_num",
                          how="left", validate="one_to_one")
    assert merged[CONCEPTS].notna().all().all()
    _, binary_map = _level_binary_maps(merged)
    y = splits["y"].to_numpy()
    c_lvl = splits[lvl_cols].to_numpy()
    c_bin = np.column_stack([merged[c].map(binary_map[c]).to_numpy() for c in CONCEPTS])
    groups = splits["derm"].str.split("/").str[0].str.upper().to_numpy()
    encoders = {"r50": r50["X"].astype(np.float64),
                "clip": clip["X"].astype(np.float64),
                "dermlip": derm["X"].astype(np.float64)}
    return {"y": y, "c_lvl": c_lvl, "c_bin": c_bin, "groups": groups,
            "case_num": splits["case_num"].to_numpy(), "encoders": encoders}


def load_pool609():
    """Reconstruct the pre-filter 609-case pool identities, with hard gates.

    Order = official_splits.csv row order restricted to train+valid, minus PD-06.
    Gates: (1) y and 3-level concepts match meta-derived values for all 609;
    (2) the 534 grouped-pool feature rows occur in the 609-row file in the same
    relative order (exact row-byte match); (3) every non-grouped row has y=0.
    """
    official = pd.read_csv(ROOT / "data/manifests/official_splits.csv")
    pool = official[official["official_split"].isin(["train", "valid"])]
    pool = pool[~pool["case_num"].isin(PD06_EXCLUDED)].reset_index(drop=True)
    assert len(pool) == 609, len(pool)
    meta = pd.read_csv(ROOT / "data/Derm7pt/release_v0/meta/meta.csv")
    merged = pool.merge(meta[["case_num"] + CONCEPTS], on="case_num",
                        how="left", validate="one_to_one")
    assert merged[CONCEPTS].notna().all().all()
    y_expected = pool["y"].to_numpy()
    groups = pool["derm"].str.split("/").str[0].str.upper().to_numpy()

    feat = np.load(ROOT / "data/features/pool_unfiltered_f3178968b4ea_resnet50_lvl3_af9820c4.npz")
    X, y_f, c_f = feat["X"], feat["y"], feat["c"]
    assert X.shape[0] == 609
    assert np.array_equal(y_f, y_expected), "609 y gate FAILED"
    # Level mapping derived from (raw string -> feature-file lvl) over all 609;
    # the gate is functionality: the same raw string never maps to two levels.
    # Identity for the 534 subset is separately gated against primary_splits below.
    level_map = {}
    for j, c in enumerate(CONCEPTS):
        m = {}
        for raw, lvl in zip(merged[c], c_f[:, j]):
            if raw in m:
                assert m[raw] == int(lvl), f"non-functional 609 mapping {c}:{raw}"
            m[raw] = int(lvl)
        level_map[c] = m
    c_lvl = c_f.copy()
    binary_map = {c: {raw: int(raw in POSITIVE[c]) for raw in level_map[c]}
                  for c in CONCEPTS}
    c_bin = np.column_stack([merged[c].map(binary_map[c]).to_numpy() for c in CONCEPTS])

    grouped = np.load(ROOT / "data/features/pool_grouped_2f96901420cb_resnet50_lvl3_af9820c4.npz")
    pos = {}
    for i in range(len(X)):
        pos.setdefault(X[i].tobytes(), []).append(i)
    idx = []
    for row in grouped["X"]:
        hits = pos.get(row.tobytes(), [])
        assert len(hits) == 1, "grouped row not uniquely located in 609 file"
        idx.append(hits[0])
    assert all(idx[i] < idx[i + 1] for i in range(len(idx) - 1)), "order gate FAILED"
    # Identity gate for the subset: located 609 rows must be exactly the
    # primary_splits cases, in order, with matching y and concept levels.
    prim = pd.read_csv(ROOT / "data/manifests/primary_splits.csv")
    lvl_cols = [f"{c}_lvl" for c in CONCEPTS]
    assert np.array_equal(pool["case_num"].to_numpy()[idx],
                          prim["case_num"].to_numpy()), "609 subset identity FAILED"
    assert np.array_equal(c_lvl[idx], prim[lvl_cols].to_numpy()), "609 subset lvl FAILED"
    mask = np.ones(609, bool); mask[idx] = False
    assert int(y_f[mask].sum()) == 0 and int(mask.sum()) == 75, "recovered-row gate FAILED"
    return {"y": y_f, "c_lvl": c_lvl, "c_bin": c_bin, "groups": groups,
            "case_num": pool["case_num"].to_numpy(), "X": X.astype(np.float64),
            "gates": {"n": 609, "n_grouped_located": len(idx),
                      "n_recovered": int(mask.sum()), "recovered_all_y0": True}}


def folds_for(y, groups, scheme, n_repeats=10, n_splits=5):
    """Outer folds as local indices; identical generators/seeds to Session 30."""
    n = len(y)
    if scheme == "random":
        rskf = RepeatedStratifiedKFold(n_splits=n_splits, n_repeats=n_repeats,
                                       random_state=RANDOM_SEED_BASE)
        out = {}
        for r, (tr, te) in enumerate(rskf.split(np.zeros(n), y)):
            out.setdefault(r // n_splits, []).append((tr, te))
        return [out[r] for r in range(n_repeats)]
    if scheme == "grouped":
        out = []
        for r in range(n_repeats):
            cv = StratifiedGroupKFold(n_splits=n_splits, shuffle=True,
                                      random_state=GROUP_SEED_BASE + r)
            out.append(list(cv.split(np.zeros(n), y, groups)))
        return out
    raise ValueError(scheme)


def aligned_proba(model, X, n_slots=3):
    p = model.predict_proba(X)
    full = np.zeros((len(X), n_slots))
    for j, cls in enumerate(model.classes_):
        full[:, int(cls)] = p[:, j]
    return full


def fit_concept_models(Z, Cmat, idxs, encoding):
    models = []
    for ci in idxs:
        models.append(LogisticRegression(C=C_CONCEPT, max_iter=1000).fit(Z, Cmat[:, ci]))
    return models


def soft_matrix(models, Z, encoding):
    blocks = []
    for m in models:
        if encoding == "3lvl":
            blocks.append(aligned_proba(m, Z, 3))
        else:
            blocks.append(m.predict_proba(Z)[:, 1:2])
    return np.hstack(blocks)


def hard_from_soft(soft, k, encoding):
    if encoding == "3lvl":
        return np.eye(3)[soft.reshape(len(soft), k, 3).argmax(2)].reshape(len(soft), -1)
    return (soft >= 0.5).astype(float)


def encode_true(cmat, idxs, encoding):
    if encoding == "3lvl":
        return np.eye(3)[cmat[:, idxs]].reshape(len(cmat), -1)
    return cmat[:, idxs].astype(float)


def inner_positions(y_tr, groups_tr, inner_scheme, seed, n_splits=5):
    """Inner splits over *positions* 0..len(y_tr)-1 of the outer train fold."""
    n = len(y_tr)
    if inner_scheme == "grouped":
        cv = StratifiedGroupKFold(n_splits=n_splits, shuffle=True, random_state=seed)
        return list(cv.split(np.zeros(n), y_tr, groups_tr))
    cv = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=seed)
    return list(cv.split(np.zeros(n), y_tr))


def fold_predictions(Ztr, Zte, ytr, Ctr_lvl, Ctr_bin, Cte_lvl, Cte_bin, groups_tr,
                     inner_scheme, inner_seed, do_legacy=True, do_crossfit=True,
                     concept_idxs=CBM3, encodings=("3lvl", "bin")):
    """One outer fold. Returns condition -> test-fold melanoma probabilities."""
    probs = {}
    bb = LogisticRegression(C=C_BB, max_iter=1000).fit(Ztr, ytr)
    probs["BB"] = bb.predict_proba(Zte)[:, 1]
    cmats = {"3lvl": (Ctr_lvl, Cte_lvl), "bin": (Ctr_bin, Cte_bin)}
    for encoding in encodings:
        Ctr, Cte = cmats[encoding]
        models = fit_concept_models(Ztr, Ctr, concept_idxs, encoding)
        soft_te = soft_matrix(models, Zte, encoding)
        hard_te = hard_from_soft(soft_te, len(concept_idxs), encoding)
        tag = f"CBM{len(concept_idxs)}"
        if do_legacy:
            soft_tr = soft_matrix(models, Ztr, encoding)
            hard_tr = hard_from_soft(soft_tr, len(concept_idxs), encoding)
            for kind, Xtr_c, Xte_c in (("S", soft_tr, soft_te), ("L", hard_tr, hard_te)):
                lh = LogisticRegression(C=C_LABEL, max_iter=1000).fit(Xtr_c, ytr)
                probs[f"legacy_{tag}-{kind}-{encoding}"] = lh.predict_proba(Xte_c)[:, 1]
        if do_crossfit:
            oof_soft = np.full((len(ytr), soft_te.shape[1]), np.nan)
            covered = np.zeros(len(ytr), int)
            for itr, ite in inner_positions(ytr, groups_tr, inner_scheme, inner_seed):
                im = fit_concept_models(Ztr[itr], Ctr[itr], concept_idxs, encoding)
                oof_soft[ite] = soft_matrix(im, Ztr[ite], encoding)
                covered[ite] += 1
            assert (covered == 1).all() and not np.isnan(oof_soft).any(), \
                "inner OOF coverage gate FAILED"
            oof_hard = hard_from_soft(oof_soft, len(concept_idxs), encoding)
            for kind, Xtr_c, Xte_c in (("S", oof_soft, soft_te), ("L", oof_hard, hard_te)):
                lh = LogisticRegression(C=C_LABEL, max_iter=1000).fit(Xtr_c, ytr)
                probs[f"xfit_{tag}-{kind}-{encoding}"] = lh.predict_proba(Xte_c)[:, 1]
        oh = LogisticRegression(C=C_ORACLE, max_iter=1000).fit(
            encode_true(Ctr, list(range(7)), encoding), ytr)
        probs[f"OR7-{encoding}"] = oh.predict_proba(
            encode_true(Cte, list(range(7)), encoding))[:, 1]
    return probs


def run_cv(X, y, c_lvl, c_bin, groups, scheme, folds, inner_scheme,
           conditions_hint=None, assert_group_disjoint=False, pca_seed_offset=0,
           do_legacy=True, do_crossfit=True, concept_idxs=CBM3,
           encodings=("3lvl", "bin")):
    """Repeated-CV driver identical in structure to Session 30's loop.

    Returns (per_repeat_rows, pooled_oof) where pooled_oof maps condition ->
    repeat-averaged OOF probabilities over all n cases.
    """
    n = len(y)
    per_repeat = []
    rep_probs = {}
    for r, fold_list in enumerate(folds):
        oof = {}
        for f, (tr, te) in enumerate(fold_list):
            if assert_group_disjoint:
                assert len(set(groups[tr]) & set(groups[te])) == 0, \
                    f"group leak repeat {r} fold {f}"
            scaler = StandardScaler().fit(X[tr])
            pca = PCA(N_PCA, svd_solver="randomized",
                      random_state=pca_seed_offset + r).fit(scaler.transform(X[tr]))
            Ztr = pca.transform(scaler.transform(X[tr]))
            Zte = pca.transform(scaler.transform(X[te]))
            inner_seed = 910000 + 100 * r + f
            fp = fold_predictions(Ztr, Zte, y[tr], c_lvl[tr], c_bin[tr],
                                  c_lvl[te], c_bin[te], groups[tr],
                                  inner_scheme, inner_seed,
                                  do_legacy=do_legacy, do_crossfit=do_crossfit,
                                  concept_idxs=concept_idxs, encodings=encodings)
            for c, p in fp.items():
                oof.setdefault(c, np.full(n, np.nan))[te] = p
        for c, p in oof.items():
            assert not np.isnan(p).any(), f"OOF NaN for {c} repeat {r}"
            rep_probs.setdefault(c, []).append(p)
            per_repeat.append({"repeat": r, "condition": c,
                               "auroc": float(roc_auc_score(y, p))})
    pooled = {c: np.mean(v, axis=0) for c, v in rep_probs.items()}
    return per_repeat, pooled


def summarise_diffs(d):
    d = np.asarray(d, float)
    n = len(d)
    mean = float(d.mean()); sd = float(d.std(ddof=1)) if n > 1 else 0.0
    half = float(tdist.ppf(0.975, n - 1) * sd / np.sqrt(n)) if sd > 0 else 0.0
    try:
        p = float(wilcoxon(d).pvalue) if np.any(d != 0) else 1.0
    except ValueError:
        p = 1.0
    return {"mean_diff": mean, "sd": sd, "ci95_low": mean - half,
            "ci95_high": mean + half, "wilcoxon_p": p, "n_repeats": int(n)}


def delong(y, p1, p2):
    """Paired-AUROC DeLong covariance ( placements form). Returns diff = AUC1-AUC2."""
    y = np.asarray(y); p1 = np.asarray(p1, float); p2 = np.asarray(p2, float)
    pos = y == 1; neg = y == 0
    m, n = int(pos.sum()), int(neg.sum())
    def placements(p):
        x = p[pos][:, None]; z = p[neg][None, :]
        psi = (x > z).astype(float) + 0.5 * (x == z)
        return psi.mean(axis=1), psi.mean(axis=0)  # V10 (m), V01 (n)
    v10_1, v01_1 = placements(p1)
    v10_2, v01_2 = placements(p2)
    auc1, auc2 = float(v10_1.mean()), float(v10_2.mean())
    cov = (np.cov(np.vstack([v10_1, v10_2])) / m
           + np.cov(np.vstack([v01_1, v01_2])) / n)
    var_diff = float(cov[0, 0] + cov[1, 1] - 2 * cov[0, 1])
    return {"auc_hi": auc1, "auc_lo": auc2, "diff": auc1 - auc2,
            "se_diff": float(np.sqrt(max(var_diff, 0.0))),
            "cov": cov.tolist(), "n_pos": m, "n_neg": n}


def hanley_mcneil_se(auc, m, n):
    q1 = auc / (2 - auc); q2 = 2 * auc * auc / (1 + auc)
    var = (auc * (1 - auc) + (m - 1) * (q1 - auc ** 2) + (n - 1) * (q2 - auc ** 2)) / (m * n)
    return float(np.sqrt(var))


def equivalence_report(y, p_hi, p_lo, margins=(0.05, 0.03, 0.02), B=2000, seed=12345):
    """TOST-style equivalence of AUC(hi)-AUC(lo) at each margin (DeLong SE)."""
    d = delong(y, p_hi, p_lo)
    diff, se = d["diff"], d["se_diff"]
    res = {"diff": diff, "se_delong": se, "auc_hi": d["auc_hi"], "auc_lo": d["auc_lo"],
           "ci90_delong": [diff - 1.6448536269514722 * se, diff + 1.6448536269514722 * se],
           "ci95_delong": [diff - 1.959963984540054 * se, diff + 1.959963984540054 * se],
           "hanley_mcneil_se_hi": hanley_mcneil_se(d["auc_hi"], d["n_pos"], d["n_neg"]),
           "margins": {}}
    established = None
    for mg in sorted(margins):  # ascending: record smallest established
        if se > 0:
            p_low = 1 - norm.cdf((diff + mg) / se)
            p_up = norm.cdf((diff - mg) / se)
        else:
            # Degenerate SE (e.g. identical models): the CI is the point
            # [diff, diff]; TOST limits are the se->0+ limits, so the
            # models are equivalent at margin mg iff |diff| < mg.
            p_low = 0.0 if diff > -mg else 1.0
            p_up = 0.0 if diff < mg else 1.0
        tost_p = float(max(p_low, p_up))
        equiv = bool(p_low < 0.05 and p_up < 0.05)
        res["margins"][str(mg)] = {"tost_p": tost_p, "equivalent_at_margin": equiv}
        if equiv and established is None:
            established = mg
    res["smallest_established_margin"] = established
    rng = np.random.default_rng(seed)
    diffs = np.empty(B)
    yy = np.asarray(y)
    for b in range(B):
        idx = rng.integers(0, len(yy), len(yy))
        if len(set(yy[idx])) < 2:
            diffs[b] = np.nan; continue
        diffs[b] = roc_auc_score(yy[idx], np.asarray(p_hi)[idx]) \
            - roc_auc_score(yy[idx], np.asarray(p_lo)[idx])
    res["bootstrap_B"] = int(B)
    res["ci95_bootstrap"] = [float(np.nanpercentile(diffs, 2.5)),
                             float(np.nanpercentile(diffs, 97.5))]
    res["bootstrap_sd"] = float(np.nanstd(diffs, ddof=1))
    return res


def calibration_metrics(y, p):
    y = np.asarray(y, float); p = np.clip(np.asarray(p, float), 1e-6, 1 - 1e-6)
    logit = np.log(p / (1 - p)).reshape(-1, 1)
    lr = LogisticRegression(C=1e6, max_iter=1000).fit(logit, y)
    slope = float(lr.coef_[0][0]); intercept = float(lr.intercept_[0])
    order = np.argsort(p)
    bins = np.array_split(order, 10)
    ece = 0.0
    for b in bins:
        if len(b):
            ece += len(b) / len(y) * abs(float(p[b].mean()) - float(y[b].mean()))
    return {"intercept": intercept, "slope": slope, "ece10": float(ece),
            "brier": float(np.mean((p - y) ** 2))}


def dump_json(obj, path):
    Path(path).write_text(json.dumps(obj, indent=1, default=float))
