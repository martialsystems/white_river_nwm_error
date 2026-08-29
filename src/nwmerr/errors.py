# Copyright (c) 2026 Martial Systems LLC


class GateError(RuntimeError):
    """Stage hard gate failed."""


class ClaimBanError(GateError):
    """Report text hit a banned claim."""


class FetchError(GateError):
    """NWM, NLDI, or NWIS 404/empty."""


class SplitError(GateError):
    """Temporal split leaked holdout or a random shuffle."""


class FigureCapError(GateError):
    """This tree stops at two figures."""


class RatingError(GateError):
    """Nora EXSA rating missing or off-curve."""
