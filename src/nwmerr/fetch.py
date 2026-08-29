# Copyright (c) 2026 Martial Systems LLC
"""Live NWIS + NLDI + NWM retrospective. 2026 overlay is a separate stop."""

from __future__ import annotations

from datetime import date
from typing import Any

import numpy as np

from nwmerr.config import GAGE_IDS, GAGES, RETRO_END, RETRO_TRAIN_END
from nwmerr.errors import FetchError
from nwmerr.nldi import fetch_comids
from nwmerr.nwis import fetch_usgs_q
from nwmerr.nwm import fetch_nwm_daily
from nwmerr.pack import GagePack

LIVE_START = date(2016, 10, 1)


def _align(
    dates: np.ndarray,
    usgs: dict[str, dict[np.datetime64, float]],
    nwm: dict[int, dict[np.datetime64, float]],
) -> tuple[np.ndarray, np.ndarray]:
    n = dates.shape[0]
    n_g = len(GAGES)
    u = np.full((n, n_g), np.nan)
    m = np.full((n, n_g), np.nan)
    for g, rec in enumerate(GAGES):
        site = str(rec["id"])
        comid = int(rec["comid"])
        umap = usgs[site]
        nmap = nwm.get(comid) or {}
        for i, d in enumerate(dates):
            u[i, g] = umap.get(d, np.nan)
            m[i, g] = nmap.get(d, np.nan)
    return u, m


def fetch_live(
    *,
    start: date = LIVE_START,
    end: date = RETRO_END,
    get_json_fn=None,
    nwm_fn=None,
) -> tuple[GagePack, dict[str, Any]]:
    comids = fetch_comids(get_json_fn=get_json_fn)
    usgs = fetch_usgs_q(start=start, end=end, get_json_fn=get_json_fn)
    getter = nwm_fn or fetch_nwm_daily
    nwm = getter(start=start, end=end, comids=[int(c) for c in comids.values()])
    dates = np.arange(np.datetime64(start.isoformat()), np.datetime64(end.isoformat()) + np.timedelta64(1, "D"))
    u, m = _align(dates, usgs, nwm)
    if not np.isfinite(u).any():
        raise FetchError("USGS Q has no overlap with the live window")
    if not np.isfinite(m).any():
        raise FetchError("NWM Q has no overlap with the live window")
    pack = GagePack(
        dates=dates,
        usgs_cfs=u,
        nwm_cfs=m,
        gage_ids=GAGE_IDS,
        source="nwm_retrospective_v2.1",
        extra={"comids": comids, "nwm_2026": False},
    )
    meta = {
        "comids": comids,
        "n_days": pack.n_days,
        "nwm_2026": False,
        "retro_train_end": RETRO_TRAIN_END.isoformat(),
        "units": "cfs",
    }
    return pack, meta
