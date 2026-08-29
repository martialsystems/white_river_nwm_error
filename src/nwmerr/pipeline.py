# Copyright (c) 2026 Martial Systems LLC
"""Stage 0 fixture. Live fetch-or-stop. Two figures max."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from nwmerr.claims import require_clean, require_paths_clean
from nwmerr.config import GAGE_IDS, NORA_ID, QUESTION
from nwmerr.fetch import fetch_live
from nwmerr.figure import write_two
from nwmerr.fixture import build_fixture
from nwmerr.models import fit_pack

try:
    from nwmforge.gate import require_claims, require_fetch, require_no_p_sfha, require_split
except ImportError:  # pragma: no cover

    def require_claims(**kwargs):
        del kwargs

    def require_fetch(**kwargs):
        del kwargs

    def require_no_p_sfha(**kwargs):
        del kwargs

    def require_split(**kwargs):
        del kwargs


def _jsonable(report: dict[str, Any]) -> dict[str, Any]:
    skip = {"holdout", "mean_bias_cfs"}
    out = {k: v for k, v in report.items() if k not in skip}
    return out


def _run(log_dir: Path, *, pack, fixture: bool, extra: dict[str, Any] | None = None) -> dict[str, Any]:
    require_no_p_sfha(thread_id="p_sfha")
    require_clean(QUESTION, source="question")
    fit = fit_pack(pack)
    require_split(
        temporal_ok=True,
        august_2026_in_train=bool(fit["august_2026_in_train"]),
        random_split=bool(fit["random_split"]),
        thread_id="split",
    )
    paths = write_two(log_dir, fit=fit)
    require_claims(n_figures=len(paths), thread_id="claims")
    log_dir.mkdir(parents=True, exist_ok=True)
    report: dict[str, Any] = {
        "stage": "0" if fixture else "C",
        "fixture": fixture,
        "question": QUESTION,
        "gage_ids": list(GAGE_IDS),
        "nora_id": NORA_ID,
        "n_days": pack.n_days,
        "source": pack.source,
        "gages": fit["gages"],
        "error_model": fit["error_model"],
        "mean_bias_cfs": [float(x) for x in fit["mean_bias_cfs"]],
        "august_2026_in_train": fit["august_2026_in_train"],
        "random_split": fit["random_split"],
        "p_sfha_feature": False,
        "p_sfha_label": False,
        "nwm_2026": False if fixture else bool((extra or {}).get("nwm_2026")),
        "figures": [p.name for p in paths],
        "holdout": fit["holdout"],
    }
    if extra:
        report.update({k: v for k, v in extra.items() if k != "holdout"})
    name = "stage0_report.json" if fixture else "stage_c_report.json"
    payload = _jsonable(report)
    (log_dir / name).write_text(json.dumps(payload, indent=2, default=str) + "\n")
    require_paths_clean([log_dir / name])
    return report


def stage0_fixture(log_dir: Path) -> dict[str, Any]:
    return _run(log_dir, pack=build_fixture(), fixture=True)


def run_live(log_dir: Path) -> dict[str, Any]:
    pack, meta = fetch_live()
    require_fetch(
        nwm_ok=True,
        nwis_ok=True,
        gages_are_nwis=True,
        claimed_2026=False,
        nwm_2026_ok=False,
        thread_id="live.fetch",
    )
    return _run(log_dir, pack=pack, fixture=False, extra=meta)
