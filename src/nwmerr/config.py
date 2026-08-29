# Copyright (c) 2026 Martial Systems LLC
"""Locked White River NWM residual contract. Does not read p_sfha."""

from __future__ import annotations

from datetime import date

QUESTION = (
    "When does the National Water Model miss USGS discharge on the White River "
    "at Nora and three sister gages?"
)
# Official NWIS names. 03348000 is Anderson, not Muncie. 03354000 is Centerton, not Waverly.
GAGES: tuple[dict[str, str | int], ...] = (
    {"id": "03348000", "name": "Anderson", "comid": 18474953, "nws": ""},
    {"id": "03351000", "name": "Nora", "comid": 18476353, "nws": "NORI3"},
    {"id": "03353000", "name": "Indianapolis", "comid": 18476879, "nws": "INDI3"},
    {"id": "03354000", "name": "Centerton", "comid": 18477453, "nws": ""},
)
NORA_ID = "03351000"
GAGE_IDS = tuple(str(g["id"]) for g in GAGES)
LOCKED_LIVE_COMMIT = "fa2e315"
# Do not invert Nora Q to feet to rhyme with 11.00 / 21.18. Residual is cfs.
WY2024_END = date(2024, 9, 30)
HOLDOUT_START = date(2024, 10, 1)
# Retrospective v2.1 ends Dec 2020. Skill split on that archive.
RETRO_TRAIN_END = date(2018, 9, 30)
RETRO_HOLDOUT_START = date(2018, 10, 1)
RETRO_END = date(2020, 12, 31)
MAX_FIGURES = 2
CMS_TO_CFS = 35.314666212661
USER_AGENT = "MartialSystemsResearch/white_river_nwm_error"
NLDI_SITE_URL = "https://api.water.usgs.gov/nldi/linked-data/nwissite/USGS-{site}?f=json"
NWIS_DV_URL = (
    "https://waterservices.usgs.gov/nwis/dv/?format=json&sites={site}"
    "&startDT={start}&endDT={end}&parameterCd={code}&siteStatus=all"
)
NWIS_IV_URL = (
    "https://waterservices.usgs.gov/nwis/iv/?format=json&sites={site}"
    "&startDT={start}&endDT={end}&parameterCd={code}&siteStatus=all"
)
NWIS_RATING_URL = "https://waterdata.usgs.gov/nwisweb/get_ratings?file_type=exsa&site_no={site}"
NWM_ZARR = "s3://noaa-nwm-retrospective-2-1-zarr-pds/chrtout.zarr"
NWM_MISSING = -999900
NWM_SCALE = 0.009999999776482582
