# Copyright (c) 2026 Martial Systems LLC

import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from nwmforge._bootstrap import ensure_paths

ensure_paths()

from graphforge.product_law import LawBlockedError

from nwmforge.gate import require_claims, require_fetch, require_no_p_sfha, require_split
from nwmforge.product_laws import laws


def test_laws() -> None:
    require_no_p_sfha(thread_id="t.p.ok")
    with pytest.raises(LawBlockedError):
        require_no_p_sfha(p_sfha_feature=True, thread_id="t.p.bad")
    require_split(thread_id="t.s.ok")
    with pytest.raises(LawBlockedError):
        require_split(random_split=True, thread_id="t.s.rand")
    require_fetch(nwm_ok=True, nwis_ok=True, gages_are_nwis=True, thread_id="t.f.ok")
    with pytest.raises(LawBlockedError):
        require_fetch(nwm_ok=False, nwis_ok=True, gages_are_nwis=True, thread_id="t.f.nwm")
    with pytest.raises(LawBlockedError):
        require_fetch(
            nwm_ok=True,
            nwis_ok=True,
            gages_are_nwis=True,
            claimed_2026=True,
            nwm_2026_ok=False,
            thread_id="t.f.2026",
        )
    require_claims(n_figures=2, thread_id="t.c.ok")
    with pytest.raises(LawBlockedError):
        require_claims(n_figures=3, thread_id="t.c.fig")
    with pytest.raises(LawBlockedError):
        require_claims(resid_as_wet_mask=True, thread_id="t.c.wet")
    assert {row["id"] for row in laws()} == {
        "nwm.no_p_sfha",
        "nwm.temporal_split",
        "nwm.fetch_nwm",
        "nwm.claim_bans",
    }
