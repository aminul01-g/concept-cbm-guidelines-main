"""Cycle-2 correctness tests: identity gates, DeLong, cross-fitting structure.

The two pool-gate tests need the gitignored local data caches
(data/Derm7pt/, data/features/) and are skipped with a clear reason on a
clean clone; the synthetic tests always run. See
tests/test_cycle2_units.py for the data-free unit/regression tests.
"""
import sys
from pathlib import Path

import numpy as np
import pytest
from sklearn.metrics import roc_auc_score

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
import cycle2_common as C  # noqa: E402

_ROOT = Path(__file__).resolve().parents[1]
_POOL534_DATA = [_ROOT / "data/Derm7pt/release_v0/meta/meta.csv",
                 _ROOT / "data/features/pool_grouped_2f96901420cb_resnet50_lvl3_af9820c4.npz",
                 _ROOT / "data/features/derivatives/dermlip_pool534_dce9c7ee3bd4ede7.npz"]
_POOL609_DATA = [_p for _p in _POOL534_DATA] + [
    _ROOT / "data/manifests/official_splits.csv"]
requires_pool534_data = pytest.mark.skipif(
    not all(p.exists() for p in _POOL534_DATA),
    reason="gitignored Derm7pt/feature caches absent (clean clone); see docs/reproducibility.md tier A")
requires_pool609_data = pytest.mark.skipif(
    not all(p.exists() for p in _POOL609_DATA),
    reason="gitignored Derm7pt/feature caches absent (clean clone); see docs/reproducibility.md tier A")


@requires_pool534_data
def test_pool534_gates():
    d = C.load_pool534()
    assert len(d["y"]) == 534 and int(d["y"].sum()) == 149
    assert d["encoders"]["r50"].shape == (534, 2048)
    assert d["encoders"]["clip"].shape == (534, 512)


@requires_pool609_data
def test_pool609_reconstruction_gates():
    d = C.load_pool609()
    assert d["gates"]["n"] == 609
    assert d["gates"]["n_grouped_located"] == 534
    assert d["gates"]["n_recovered"] == 75
    assert d["gates"]["recovered_all_y0"] is True
    assert int(d["y"].sum()) == 149


def test_delong_matches_sklearn():
    rng = np.random.default_rng(7)
    y = rng.integers(0, 2, 300)
    p1 = 0.3 * y + rng.random(300) * 0.7
    p2 = 0.2 * y + rng.random(300) * 0.8
    out = C.delong(y, p1, p2)
    assert abs(out["auc_hi"] - roc_auc_score(y, p1)) < 1e-9
    assert abs(out["auc_lo"] - roc_auc_score(y, p2)) < 1e-9
    assert out["se_diff"] > 0
    same = C.delong(y, p1, p1)
    assert same["diff"] == 0.0 and same["se_diff"] == 0.0


def test_inner_positions_disjoint_and_covering():
    rng = np.random.default_rng(3)
    y = rng.integers(0, 2, 120)
    g = rng.integers(0, 9, 120)
    for scheme in ("random", "grouped"):
        splits = C.inner_positions(y, g, scheme, seed=42)
        covered = np.zeros(120, int)
        for itr, ite in splits:
            assert len(set(itr) & set(ite)) == 0
            covered[ite] += 1
            if scheme == "grouped":
                assert len(set(g[itr]) & set(g[ite])) == 0
        assert (covered == 1).all()


def test_fold_predictions_shapes_and_finiteness():
    rng = np.random.default_rng(11)
    n_tr, n_te, dim = 200, 50, 16
    Ztr, Zte = rng.normal(size=(n_tr, dim)), rng.normal(size=(n_te, dim))
    ytr = rng.integers(0, 2, n_tr)
    ytr[:10] = 1; ytr[-10:] = 0  # guarantee both classes
    Ctr_lvl = rng.integers(0, 3, size=(n_tr, 7)); Cte_lvl = rng.integers(0, 3, size=(n_te, 7))
    Ctr_bin = (Ctr_lvl > 0).astype(int); Cte_bin = (Cte_lvl > 0).astype(int)
    gtr = rng.integers(0, 12, n_tr)
    probs = C.fold_predictions(Ztr, Zte, ytr, Ctr_lvl, Ctr_bin, Cte_lvl, Cte_bin,
                               gtr, "grouped", inner_seed=910000)
    assert "xfit_CBM3-S-3lvl" in probs and "legacy_CBM3-S-3lvl" in probs
    for p in probs.values():
        assert p.shape == (n_te,) and np.isfinite(p).all()
        assert ((p >= 0) & (p <= 1)).all()


def test_equivalence_detects_near_identical_models():
    rng = np.random.default_rng(5)
    y = (rng.random(534) < 0.28).astype(int)
    p1 = np.clip(0.75 * y + rng.normal(0, 0.18, 534), 0.001, 0.999)
    p2 = np.clip(p1 + rng.normal(0, 0.01, 534), 0.001, 0.999)
    rep = C.equivalence_report(y, p1, p2, margins=(0.05,), B=50)
    assert rep["margins"]["0.05"]["equivalent_at_margin"] is True
    # a clearly worse comparator must not be declared equivalent
    p_bad = np.clip(0.5 * y + rng.normal(0, 0.35, 534), 0.001, 0.999)
    rep2 = C.equivalence_report(y, p_bad, p1, margins=(0.02,), B=50)
    assert rep2["margins"]["0.02"]["equivalent_at_margin"] is False
