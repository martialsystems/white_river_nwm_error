# Copyright (c) 2026 Martial Systems LLC

from pathlib import Path

from nwmerr.config import QUESTION
from nwmerr.pipeline import stage0_fixture


def test_fixture_two_figures(tmp_path: Path) -> None:
    report = stage0_fixture(tmp_path)
    assert report["question"] == QUESTION
    assert report["p_sfha_feature"] is False
    assert (tmp_path / "hydrograph.png").is_file()
    assert (tmp_path / "residual_strip.png").is_file()
    assert report["figures"] == ["hydrograph.png", "residual_strip.png"]
