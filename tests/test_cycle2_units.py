"""Cycle-2 unit/regression tests that need no restricted data.

Complements test_cycle2.py (pool gates + smoke tests, which require the
gitignored feature caches). These tests guard the properties the smoke
tests cannot: DeLong SE known-values (independent brute-force placements),
the cross-fitting leakage property, determinism, fold identity/disjointness,
calibration known-values, Holm/subset helpers, and the se==0 TOST edge.
Added 2026-12-09 after the three-component audit (F3/F9 findings).
"""
import sys
import warnings
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments" / "cycle2_concept_value"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments" / "cycle2_crossfitted_label_head"))
import cycle2_common as C  # noqa: E402


def _bruteforce_delong(y, p1, p2):
    """Independent placements implementation (explicit loops, no C.delong)."""
    y = np.asarray(y)
    pos = np.where(y == 1)[0]
    neg = np.where(y == 0)[0]
    m, n = len(pos), len(neg)

    def placements(p):
        v10 = np.array([np.mean([(p[i] > p[j]) + 0.5 * (p[i] == p[j]) for j in neg])
                        for i in pos])
        v01 = np.array([np.mean([(p[i] > p[j]) + 0.5 * (p[i] == p[j]) for i in pos])
                        for j in neg])
        return v10, v01

    a10, a01 = placements(np.asarray(p1, float))
    b10, b01 = placements(np.asarray(p2, float))
    cov = (np.cov(np.vstack([a10, b10])) / m
           + np.cov(np.vstack([a01, b01])) / n)
    var_diff = cov[0, 0] + cov[1, 1] - 2 * cov[0, 1]
    return float(a10.mean() - b10.mean()), float(np.sqrt(max(var_diff, 0.0)))


def test_delong_known_values_vs_bruteforce():
    rng = np.random.default_rng(20261209)
    for trial in range(3):
        y = rng.integers(0, 2, 60)
        y[:5] = 0
        y[5:10] = 1
        p1 = rng.random(60)
        p2 = rng.random(60)
        out = C.delong(y, p1, p2)
        diff_bf, se_bf = _bruteforce_delong(y, p1, p2)
        assert abs(out["diff"] - diff_bf) < 1e-12
        assert abs(out["se_diff"] - se_bf) < 1e-12
    # hand-checkable anchor: pos=[0.1,0.9], neg=[0.0,0.8] -> AUC 0.75
    out = C.delong([0, 0, 1, 1], [0.5, 0.5, 0.5, 0.5], [0.0, 0.8, 0.1, 0.9])
    assert abs(out["auc_lo"] - 0.75) < 1e-12
    # all-ties: AUC 0.5, zero SE
    out = C.delong([0, 0, 1, 1], [0.5] * 4, [0.5] * 4)
    assert out["auc_hi"] == 0.5 and out["auc_lo"] == 0.5 and out["se_diff"] == 0.0


def test_equivalence_se_zero_semantics():
    y = [0, 0, 1, 1]
    p = [0.1, 0.2, 0.8, 0.9]
    rep = C.equivalence_report(y, p, p, margins=(0.05, 0.03, 0.02), B=10)
    assert rep["se_delong"] == 0.0 and rep["diff"] == 0.0
    for mg in ("0.02", "0.03", "0.05"):
        assert rep["margins"][mg]["tost_p"] == 0.0
        assert rep["margins"][mg]["equivalent_at_margin"] is True
    assert rep["smallest_established_margin"] == 0.02


class _SpyConceptModel:
    """Fake concept head: one-hot memorised level for rows seen in fit,
    uniform 1/3 otherwise. Row identity is encoded in Z[:, 0]."""

    def __init__(self, seen_ids, level_by_id):
        self.classes_ = np.array([0, 1, 2])
        self._seen = seen_ids
        self._level = level_by_id

    def predict_proba(self, X):
        X = np.asarray(X)
        out = np.full((len(X), 3), 1 / 3)
        for i, rid in enumerate(X[:, 0].astype(int)):
            if rid in self._seen:
                out[i] = 0.0
                out[i, self._level[rid]] = 1.0
        return out


def _spy_fit(Z, Cmat, idxs, encoding):
    level_by_id = {int(r[0]): int(Cmat[i, 0]) for i, r in enumerate(Z)}
    # per-concept spy needs its own concept column; store all, pick in closure
    models = []
    for ci in idxs:
        lvl = {int(r[0]): int(Cmat[i, ci]) for i, r in enumerate(Z)}
        models.append(_SpyConceptModel({int(r[0]) for r in Z}, lvl))
    return models


def test_crossfit_label_head_never_sees_in_sample_predictions(monkeypatch):
    """Leakage detector: with spy heads, inner-OOF features are constant
    (every train case is unseen by its inner head), so a correctly
    cross-fitted label head can only output a constant. The legacy
    in-sample label head, trained on memorised one-hots, must vary.
    If cross-fitting regressed to in-sample training, xfit would vary too."""
    monkeypatch.setattr(C, "fit_concept_models", _spy_fit)
    rng = np.random.default_rng(4)
    n_tr, n_te, dim = 120, 40, 6
    ids_tr = np.arange(n_tr, dtype=float)
    Ztr = rng.normal(size=(n_tr, dim))
    Ztr[:, 0] = ids_tr
    # test rows reuse train ids, so final (full-train) spy heads have seen them
    te_idx = rng.choice(n_tr, n_te, replace=False)
    Zte = Ztr[te_idx].copy()
    ytr = rng.integers(0, 2, n_tr)
    ytr[:10] = 1
    ytr[-10:] = 0
    Ctr_lvl = rng.integers(0, 3, size=(n_tr, 7))
    Cte_lvl = Ctr_lvl[te_idx]
    Ctr_bin = (Ctr_lvl > 0).astype(int)
    Cte_bin = (Cte_lvl > 0).astype(int)
    gtr = rng.integers(0, 8, n_tr)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        probs = C.fold_predictions(
            Ztr, Zte, ytr, Ctr_lvl, Ctr_bin, Cte_lvl, Cte_bin, gtr,
            "random", inner_seed=910000, encodings=("3lvl",))
    xfit = probs["xfit_CBM3-S-3lvl"]
    legacy = probs["legacy_CBM3-S-3lvl"]
    assert np.allclose(xfit, xfit[0]), "xfit label head saw varying (in-sample?) features"
    assert not np.allclose(legacy, legacy[0]), "spy sanity: legacy should vary"


def test_fold_predictions_deterministic_same_seed():
    rng = np.random.default_rng(11)
    n_tr, n_te, dim = 200, 50, 16
    Ztr, Zte = rng.normal(size=(n_tr, dim)), rng.normal(size=(n_te, dim))
    ytr = rng.integers(0, 2, n_tr)
    ytr[:10] = 1
    ytr[-10:] = 0
    Ctr = rng.integers(0, 3, size=(n_tr, 7))
    Cte = rng.integers(0, 3, size=(n_te, 7))
    Btr, Bte = (Ctr > 0).astype(int), (Cte > 0).astype(int)
    gtr = rng.integers(0, 12, n_tr)
    args = (Ztr, Zte, ytr, Ctr, Btr, Cte, Bte, gtr, "grouped")
    p_a = C.fold_predictions(*args, inner_seed=910000)
    p_b = C.fold_predictions(*args, inner_seed=910000)
    assert set(p_a) == set(p_b)
    for k in p_a:
        assert np.array_equal(p_a[k], p_b[k]), k


def test_folds_identity_and_group_disjointness():
    rng = np.random.default_rng(9)
    n = 200
    y = rng.integers(0, 2, n)
    y[:20] = 1
    y[-20:] = 0
    g = rng.integers(0, 20, n)
    for scheme in ("random", "grouped"):
        f1 = C.folds_for(y, g, scheme, n_repeats=2, n_splits=5)
        f2 = C.folds_for(y, g, scheme, n_repeats=2, n_splits=5)
        assert len(f1) == 2 and len(f1[0]) == 5
        for (tr1, te1), (tr2, te2) in zip(f1[0] + f1[1], f2[0] + f2[1]):
            assert np.array_equal(te1, te2)
        if scheme == "grouped":
            for tr, te in f1[0]:
                assert len(set(g[tr]) & set(g[te])) == 0
        else:
            base = y.mean()
            for tr, te in f1[0]:
                assert abs(y[te].mean() - base) < 0.12  # stratified, roughly


def test_calibration_known_values():
    # 10 equal-count groups of 100; each group has exactly round(10p)
    # positives, so a perfectly calibrated score is recovered.
    rng = np.random.default_rng(2)
    ps, ys = [], []
    for gi, p in enumerate(np.round(np.linspace(0.05, 0.95, 10), 2)):
        k = int(round(p * 100))  # positives per 100 at exactly this p
        y = np.array([1] * k + [0] * (100 - k))
        rng.shuffle(y)
        ps.extend([p] * 100)
        ys.extend(y.tolist())
    ps, ys = np.array(ps), np.array(ys, float)
    m = C.calibration_metrics(ys, ps)
    assert abs(m["slope"] - 1.0) < 0.15
    assert abs(m["intercept"]) < 0.15
    assert m["ece10"] < 0.02
    assert m["brier"] == float(np.mean((ps - ys) ** 2))


def test_summarise_diffs_and_helpers():
    from scipy import stats  # local import: helper formula mirrors summarise_diffs
    d = np.array([0.01, -0.02, 0.03, 0.0, 0.005, -0.005, 0.02, -0.01, 0.0, 0.015])
    out = C.summarise_diffs(d)
    mean = float(d.mean())
    sd = float(d.std(ddof=1))
    half = float(stats.t.ppf(0.975, len(d) - 1) * sd / np.sqrt(len(d)))
    assert abs(out["mean_diff"] - mean) < 1e-12
    assert abs(out["sd"] - sd) < 1e-12
    assert abs(out["ci95_low"] - (mean - half)) < 1e-12
    assert abs(out["ci95_high"] - (mean + half)) < 1e-12

    import run_e2 as E2  # noqa: WPS433 (sys.path set at module top)
    adj = E2.holm({"a": 0.01, "b": 0.04, "c": 0.03})
    assert adj == {"a": 0.03, "c": 0.06, "b": 0.06}

    import run_e5 as E5
    assert E5.subset_cols([0, 4, 5]) == [0, 1, 2, 12, 13, 14, 15, 16, 17]
    assert E5.subset_cols([]) == []
