# Copyright (c) 2026 Martial Systems LLC
from __future__ import annotations

from typing import Any

from nwmforge._bootstrap import ensure_paths

ensure_paths()

from graphforge.product_law import require_law

from nwmforge.graphs.claim_bans import build_graph as build_claims
from nwmforge.graphs.fetch_nwm import build_graph as build_fetch
from nwmforge.graphs.no_p_sfha import build_graph as build_p
from nwmforge.graphs.temporal_split import build_graph as build_split


def require_no_p_sfha(**flags: Any) -> None:
    thread_id = str(flags.pop("thread_id", "nwm_p"))
    state = {
        "p_sfha_feature": False,
        "p_sfha_label": False,
        "p_sfha_figure": False,
        "p_sfha_import": False,
    }
    state.update(flags)
    require_law(
        build_p(),
        state,
        allow_decisions=["allow"],
        law_id="nwm.no_p_sfha",
        thread_id=thread_id,
        raise_error=True,
    )


def require_split(**flags: Any) -> None:
    thread_id = str(flags.pop("thread_id", "nwm_split"))
    state = {"temporal_ok": True, "august_2026_in_train": False, "random_split": False}
    state.update(flags)
    require_law(
        build_split(),
        state,
        allow_decisions=["allow"],
        law_id="nwm.temporal_split",
        thread_id=thread_id,
        raise_error=True,
    )


def require_fetch(**flags: Any) -> None:
    thread_id = str(flags.pop("thread_id", "nwm_fetch"))
    state = {
        "nwm_ok": False,
        "nwis_ok": False,
        "gages_are_nwis": False,
        "claimed_2026": False,
        "nwm_2026_ok": False,
    }
    state.update(flags)
    require_law(
        build_fetch(),
        state,
        allow_decisions=["allow"],
        law_id="nwm.fetch_nwm",
        thread_id=thread_id,
        raise_error=True,
    )


def require_claims(**flags: Any) -> None:
    thread_id = str(flags.pop("thread_id", "nwm_claims"))
    state = {
        "resid_as_wet_mask": False,
        "resid_as_firm": False,
        "flood_warning": False,
        "n_figures": 2,
    }
    state.update(flags)
    require_law(
        build_claims(),
        state,
        allow_decisions=["allow"],
        law_id="nwm.claim_bans",
        thread_id=thread_id,
        raise_error=True,
    )
