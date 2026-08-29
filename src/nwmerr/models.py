# Copyright (c) 2026 Martial Systems LLC
"""Skill table A and residual Ridge B. Persistence is the bar."""

from __future__ import annotations

from typing import Any

import numpy as np
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from nwmerr.config import GAGE_IDS, NORA_ID
from nwmerr.errors import SplitError
from nwmerr.pack import GagePack
from nwmerr.split import assert_temporal, temporal_masks


def rmse(y: np.ndarray, yhat: np.ndarray) -> float:
    err = np.asarray(y, dtype=float) - np.asarray(yhat, dtype=float)
    ok = np.isfinite(err)
    if not ok.any():
        return float("nan")
    e = err[ok]
    return float(np.sqrt(np.mean(e * e)))


def mae(y: np.ndarray, yhat: np.ndarray) -> float:
    err = np.abs(np.asarray(y, dtype=float) - np.asarray(yhat, dtype=float))
    ok = np.isfinite(err)
    if not ok.any():
        return float("nan")
    return float(np.mean(err[ok]))


def _skill(y: np.ndarray, yhat: np.ndarray) -> dict[str, float]:
    return {"rmse_cfs": rmse(y, yhat), "mae_cfs": mae(y, yhat)}


def _lag1(arr: np.ndarray) -> np.ndarray:
    out = np.full(arr.shape, np.nan, dtype=float)
    out[1:] = np.asarray(arr, dtype=float)[:-1]
    return out


def fit_pack(pack: GagePack) -> dict[str, Any]:
    train_all, hold_all = temporal_masks(pack.dates)
    assert_temporal(pack.dates, train_all, hold_all)
    usgs = np.asarray(pack.usgs_cfs, dtype=float)
    nwm = np.asarray(pack.nwm_cfs, dtype=float)
    pers = _lag1(usgs)
    ok = np.isfinite(usgs) & np.isfinite(nwm) & np.isfinite(pers)
    train = train_all[:, None] & ok
    hold = hold_all[:, None] & ok
    per_gage: list[dict[str, Any]] = []
    mean_bias = np.full(pack.n_gages, np.nan)
    for g, gid in enumerate(GAGE_IDS):
        tr, ho = train[:, g], hold[:, g]
        if not tr.any() or not ho.any():
            raise SplitError(f"no valid rows for {gid}")
        y_ho, nwm_ho, pers_ho = usgs[ho, g], nwm[ho, g], pers[ho, g]
        clim = float(np.nanmean(usgs[tr, g]))
        per_gage.append(
            {
                "id": gid,
                "n_train": int(tr.sum()),
                "n_holdout": int(ho.sum()),
                "skill": {
                    "persistence": _skill(y_ho, pers_ho),
                    "nwm": _skill(y_ho, nwm_ho),
                    "climatology": _skill(y_ho, np.full_like(y_ho, clim)),
                },
                "bias_cfs": float(np.nanmean(nwm_ho - y_ho)),
            }
        )
        mean_bias[g] = per_gage[-1]["bias_cfs"]

    nora = GAGE_IDS.index(NORA_ID)
    y = usgs[:, nora]
    resid = nwm[:, nora] - y
    q_lag = _lag1(y)
    d = pack.dates.astype("datetime64[D]")
    yy = d.astype("datetime64[Y]")
    doy = (d - yy).astype("timedelta64[D]").astype(int) + 1
    ang = 2.0 * np.pi * doy / 365.25
    x = np.column_stack([nwm[:, nora], q_lag, np.sin(ang), np.cos(ang)])
    row_ok = np.isfinite(x).all(axis=1) & np.isfinite(resid)
    tr = train_all & row_ok
    ho = hold_all & row_ok
    model_b = Pipeline([("scale", StandardScaler()), ("ridge", Ridge(alpha=1.0))])
    model_b.fit(x[tr], resid[tr])
    yhat_b = model_b.predict(x[ho])
    zero = np.zeros_like(resid[ho])
    pers_res = _lag1(resid)[ho]
    b_skill = {
        "residual_zero": _skill(resid[ho], zero),
        "residual_persistence": _skill(resid[ho], pers_res),
        "model_b": {**_skill(resid[ho], yhat_b), "name": "Ridge"},
    }
    return {
        "gages": per_gage,
        "mean_bias_cfs": mean_bias,
        "error_model": b_skill,
        "august_2026_in_train": False,
        "random_split": False,
        "holdout": {
            "dates": pack.dates[hold_all],
            "usgs_cfs": usgs[hold_all, nora],
            "nwm_cfs": nwm[hold_all, nora],
            "persistence_cfs": pers[hold_all, nora],
            "nora_stage_ft": None
            if pack.nora_stage_ft is None
            else np.asarray(pack.nora_stage_ft, dtype=float)[hold_all],
        },
    }
