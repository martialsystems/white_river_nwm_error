# Copyright (c) 2026 Martial Systems LLC

from nwmerr.config import GAGE_IDS
from nwmerr.fixture import build_fixture
from nwmerr.models import fit_pack
from nwmerr.split import august_2026_mask, temporal_masks


def test_fixture_skill() -> None:
    pack = build_fixture()
    train, _hold = temporal_masks(pack.dates)
    assert not (train & august_2026_mask(pack.dates)).any()
    fit = fit_pack(pack)
    assert len(fit["gages"]) == 4
    assert [g["id"] for g in fit["gages"]] == list(GAGE_IDS)
    nora = next(g for g in fit["gages"] if g["id"] == "03351000")
    assert nora["skill"]["persistence"]["rmse_cfs"] > 0
    assert nora["skill"]["nwm"]["rmse_cfs"] > 0
    assert fit["august_2026_in_train"] is False
    assert fit["error_model"]["model_b"]["name"] == "Ridge"
