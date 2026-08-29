# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

from typing import Any

from nwmforge.graphs._common import binary_graph


def _evaluate(state: dict[str, Any]) -> dict[str, Any]:
    v: list[str] = []
    if not state.get("nwm_ok"):
        v.append("nwm_empty_or_404")
    if not state.get("nwis_ok"):
        v.append("nwis_empty")
    if not state.get("gages_are_nwis"):
        v.append("not_nwis_gages")
    if state.get("claimed_2026") and not state.get("nwm_2026_ok"):
        v.append("nwm_2026_overlay_without_files")
    return {"violations": v, "events": [{"node": "evaluate", "ok": not v}]}


def build_graph():
    return binary_graph(
        name="nwm.fetch_nwm",
        evaluate=_evaluate,
        extra=["nwm_ok", "nwis_ok", "gages_are_nwis", "claimed_2026", "nwm_2026_ok"],
    )
