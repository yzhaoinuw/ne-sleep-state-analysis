import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import ne_by_state as nbs  # noqa: E402


def test_per_second_ne_bins_and_trims():
    fs = 10.0
    ne = np.repeat([1.0, 2.0, 3.0], 10)  # 3 s of NE
    scores = np.array([0, 1, 2, 2])  # one score more than NE covers
    sec, sc = nbs.per_second_ne(ne, fs, scores)
    assert np.allclose(sec, [1, 2, 3])
    assert list(sc) == [0, 1, 2]


def test_state_means_skip_and_guard():
    scores = np.array([0] * 10 + [1] * 10 + [2] * 10, float)
    sec = np.arange(30, dtype=float)
    m = nbs.state_means(sec, scores, skip_s=2)
    assert m["Wake"] == np.mean(range(2, 10)) and m["n_Wake_s"] == 8
    g = nbs.state_means(sec, scores, skip_s=0, guard_s=5)  # drops first 5 s of each state
    assert g["NREM"] == np.mean(range(15, 20)) and g["n_REM_s"] == 5


def test_stats_invariant_to_nrem_subtraction():
    rng = np.random.default_rng(0)
    df = pd.DataFrame({"mouse": range(6), "Wake": rng.normal(2, 1, 6), "NREM": rng.normal(0, 1, 6)})
    df["REM"] = rng.normal(-4, 1, 6)
    rel = df.copy()
    rel[["Wake", "NREM", "REM"]] = df[["Wake", "NREM", "REM"]].sub(df["NREM"], axis=0)
    _, _, pw = nbs.run_stats(df)
    _, _, pw_rel = nbs.run_stats(rel)
    assert np.allclose(pw.p_t, pw_rel.p_t)
