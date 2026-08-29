# Copyright (c) 2026 Martial Systems LLC

from datetime import date

import numpy as np
import pytest

from nwmerr.config import GAGE_IDS
from nwmerr.errors import FetchError, FigureCapError
from nwmerr.fetch import fetch_live
from nwmerr.figure import _cap
from nwmerr.nldi import parse_comid
from nwmerr.nwis import parse_dv_q


def test_parse_dv_and_comid() -> None:
    doc = {
        "value": {
            "timeSeries": [
                {
                    "variable": {"variableCode": [{"value": "00060"}]},
                    "values": [{"value": [{"dateTime": "2019-07-01T00:00:00.000", "value": "900"}]}],
                }
            ]
        }
    }
    series = parse_dv_q(doc)
    assert series[np.datetime64("2019-07-01")] == 900.0
    nldi = {
        "features": [{"properties": {"comid": 18476353, "identifier": "USGS-03351000"}}]
    }
    assert parse_comid(nldi, site="03351000") == 18476353
    with pytest.raises(FetchError):
        parse_comid({"features": []}, site="03351000")


def test_figure_cap() -> None:
    _cap(2)
    with pytest.raises(FigureCapError):
        _cap(3)


def test_live_nwm_empty_stops(monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_comids(get_json_fn=None):
        del get_json_fn
        return {s: 1 for s in GAGE_IDS}

    def fake_usgs(*, start, end, get_json_fn=None):
        del start, end, get_json_fn
        d = np.datetime64("2019-07-01")
        return {s: {d: 100.0} for s in GAGE_IDS}

    def boom(*, start, end, comids=None):
        del start, end, comids
        raise FetchError("NWM retrospective is empty at the four COMIDs")

    monkeypatch.setattr("nwmerr.fetch.fetch_comids", fake_comids)
    monkeypatch.setattr("nwmerr.fetch.fetch_usgs_q", fake_usgs)
    with pytest.raises(FetchError, match="empty"):
        fetch_live(start=date(2019, 7, 1), end=date(2019, 7, 2), nwm_fn=boom)
