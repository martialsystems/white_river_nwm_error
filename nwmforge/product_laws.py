# Copyright (c) 2026 Martial Systems LLC
"""Four refuse laws. Verify-before-done is the finish gate."""

from __future__ import annotations

from typing import Any


def laws() -> list[dict[str, Any]]:
    from nwmforge.graphs.claim_bans import build_graph as claim_bans
    from nwmforge.graphs.fetch_nwm import build_graph as fetch_nwm
    from nwmforge.graphs.no_p_sfha import build_graph as no_p_sfha
    from nwmforge.graphs.temporal_split import build_graph as temporal_split

    return [
        {
            "id": "nwm.no_p_sfha",
            "build": no_p_sfha,
            "state": {
                "p_sfha_feature": False,
                "p_sfha_label": False,
                "p_sfha_figure": False,
                "p_sfha_import": False,
            },
            "allow_decisions": ["allow"],
        },
        {
            "id": "nwm.temporal_split",
            "build": temporal_split,
            "state": {"temporal_ok": True, "august_2026_in_train": False, "random_split": False},
            "allow_decisions": ["allow"],
        },
        {
            "id": "nwm.fetch_nwm",
            "build": fetch_nwm,
            "state": {
                "nwm_ok": True,
                "nwis_ok": True,
                "gages_are_nwis": True,
                "claimed_2026": False,
                "nwm_2026_ok": False,
            },
            "allow_decisions": ["allow"],
        },
        {
            "id": "nwm.claim_bans",
            "build": claim_bans,
            "state": {
                "resid_as_wet_mask": False,
                "resid_as_firm": False,
                "flood_warning": False,
                "n_figures": 2,
            },
            "allow_decisions": ["allow"],
        },
    ]
