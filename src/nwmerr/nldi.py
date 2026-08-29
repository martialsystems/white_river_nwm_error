# Copyright (c) 2026 Martial Systems LLC
"""NLDI COMID pin. Refuse a HUC-8 stand-in."""

from __future__ import annotations

from typing import Any

from nwmerr.config import GAGES, NLDI_SITE_URL
from nwmerr.errors import FetchError
from nwmerr.http import get_json


def parse_comid(doc: dict[str, Any], *, site: str) -> int:
    feats = doc.get("features") or []
    if not feats:
        raise FetchError(f"NLDI empty for {site}")
    props = feats[0].get("properties") or {}
    raw = props.get("comid")
    if raw is None:
        raise FetchError(f"NLDI has no COMID for {site}")
    return int(raw)


def fetch_comids(*, get_json_fn=None) -> dict[str, int]:
    getter = get_json_fn or get_json
    out: dict[str, int] = {}
    for g in GAGES:
        site = str(g["id"])
        want = int(g["comid"])
        doc = getter(NLDI_SITE_URL.format(site=site))
        got = parse_comid(doc, site=site)
        if got != want:
            raise FetchError(f"NLDI COMID for {site} is {got}, pin is {want}")
        out[site] = got
    return out
