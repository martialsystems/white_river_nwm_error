# Copyright (c) 2026 Martial Systems LLC
"""NWM v2.1 retrospective streamflow at four COMIDs. Fetch-or-stop."""

from __future__ import annotations

from datetime import date, datetime, timedelta, timezone

import numpy as np

from nwmerr.config import CMS_TO_CFS, GAGES, NWM_MISSING, NWM_SCALE, NWM_ZARR
from nwmerr.errors import FetchError

NWM_EPOCH = datetime(1979, 2, 1, 1, 0, tzinfo=timezone.utc)
TIME_CHUNK = 672


def _open_store(url: str = NWM_ZARR):
    import fsspec
    import zarr

    mapper = fsspec.get_mapper(url, anon=True)
    try:
        return zarr.open_consolidated(mapper, mode="r")
    except Exception as exc:  # noqa: BLE001
        raise FetchError(f"NWM zarr open failed: {url}: {exc}") from exc


def feature_indices(root, *, comids: list[int]) -> dict[int, int]:
    feat = np.asarray(root["feature_id"][:], dtype=np.int64)
    out: dict[int, int] = {}
    for c in comids:
        hits = np.where(feat == int(c))[0]
        if hits.size == 0:
            raise FetchError(f"NWM zarr has no feature_id {c}")
        out[int(c)] = int(hits[0])
    return out


def _hours(day: date) -> int:
    t = datetime(day.year, day.month, day.day, 12, 0, tzinfo=timezone.utc)
    return int((t - NWM_EPOCH).total_seconds() // 3600)


def fetch_nwm_daily(
    *,
    start: date,
    end: date,
    comids: list[int] | None = None,
    root=None,
) -> dict[int, dict[np.datetime64, float]]:
    """One noon UTC value per day, converted to cfs. Empty cube stops."""
    ids = comids or [int(g["comid"]) for g in GAGES]
    store = root or _open_store()
    idx = feature_indices(store, comids=ids)
    cols = [idx[c] for c in ids]
    time = np.asarray(store["time"][:], dtype=np.int64)
    flow = store["streamflow"]
    days: list[date] = []
    locs: list[int] = []
    d = start
    while d <= end:
        h = _hours(d)
        loc = int(np.searchsorted(time, h))
        if loc < time.size and abs(int(time[loc]) - h) <= 12:
            days.append(d)
            locs.append(loc)
        d += timedelta(days=1)
    if not locs:
        raise FetchError("NWM retrospective is empty at the four COMIDs")
    locs_arr = np.asarray(locs, dtype=np.int64)
    out: dict[int, dict[np.datetime64, float]] = {c: {} for c in ids}
    n_ok = 0
    chunks = sorted({int(loc // TIME_CHUNK) for loc in locs})
    print(f"NWM days {len(days)} time-chunks {len(chunks)}", flush=True)
    for k, ch in enumerate(chunks, 1):
        t0 = ch * TIME_CHUNK
        t1 = min(t0 + TIME_CHUNK, int(time.size))
        sel = (locs_arr >= t0) & (locs_arr < t1)
        if not sel.any():
            continue
        block = np.asarray(flow[t0:t1, cols], dtype=np.int64)
        for i in np.where(sel)[0]:
            loc = int(locs_arr[i])
            stamp = np.datetime64(days[i].isoformat())
            row = block[loc - t0]
            for c, raw in zip(ids, row):
                if int(raw) == NWM_MISSING:
                    continue
                out[c][stamp] = float(raw) * NWM_SCALE * CMS_TO_CFS
                n_ok += 1
        if k == 1 or k % 5 == 0 or k == len(chunks):
            print(f"NWM chunk {k}/{len(chunks)} kept {n_ok}", flush=True)
    if n_ok == 0:
        raise FetchError("NWM retrospective is empty at the four COMIDs")
    return out
