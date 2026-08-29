# Copyright (c) 2026 Martial Systems LLC

import numpy as np
import pytest

from nwmerr.errors import SplitError
from nwmerr.split import assert_temporal, temporal_masks


def test_retro_split() -> None:
    dates = np.array([np.datetime64("2018-09-30"), np.datetime64("2018-10-01")])
    train, hold = temporal_masks(dates)
    assert train.tolist() == [True, False]
    assert hold.tolist() == [False, True]
    assert_temporal(dates, train, hold)


def test_random_refused() -> None:
    dates = np.array([np.datetime64("2018-01-01"), np.datetime64("2017-01-01")])
    with pytest.raises(SplitError, match="not a temporal"):
        assert_temporal(dates, np.array([True, False]), np.array([False, True]))
