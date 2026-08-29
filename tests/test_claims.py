# Copyright (c) 2026 Martial Systems LLC

from nwmerr.claims import scan_text
from nwmerr.config import QUESTION


def test_question_and_bans() -> None:
    assert scan_text(QUESTION) == []
    assert "resid_wet" in scan_text("residual strip is a wet mask")
    assert "nwm_covers" in scan_text("NWM covers the library")
    assert "flood_warning" in scan_text("this is a flood warning")
