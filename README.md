# White River NWM error

Does the National Water Model beat yesterday's flow on the White River?

Most days at Nora, no. Yesterday RMSE is 1,243 cfs; NWM is 1,316. Only Anderson is a yes (488 vs 676). From Nora down, yesterday wins and the high bias grows (+70 to +319 to +483 cfs). That is routing and laterals on this stretch, not a global NWM failure.

So this is not "NWM is broken everywhere." It is "the model has the pulse at Anderson and then misses water that enters below."

Science lock: `fa2e315`. This is a real result, not a failed NWM download. Ridge on the Nora residual losing to residual persistence is the same honesty as rain-stage: there is not a skillful error model on this split.

Gages, upstream to downstream: **03348000 Anderson**, **03351000 Nora**, **03353000 Indianapolis**, **03354000 Centerton**. Those names are locked. Residual is NWM minus USGS, in cfs. The strip is that residual, not water. This tree does not read `p_sfha` and does not paint HAND. Do not invert Nora Q to feet to rhyme with 11.00.

August 2026 stays a stop until an operational NWM archive exists. Retrospective v2.1 ends December 2020.

Sibling rain-stage: [![white_river_rain_stage](https://img.shields.io/badge/white__river__rain__stage-2e7d32?style=for-the-badge)](https://github.com/martialsystems/white_river_rain_stage) (`e41fd69` science, `f8a7f5e` caption). Do not restamp it.

![Figure 1. Nora holdout hydrograph](logs/nora_live/hydrograph.png)

Figure 1. Live holdout at Nora: USGS Q, NWM, persistence. Persistence RMSE 1,243 cfs; NWM 1,316 cfs.

![Figure 2. Residual strip](logs/nora_live/residual_strip.png)

Figure 2. NWM minus USGS, not water. Anderson to Centerton. Bias growing downstream is routing / lateral inflow, not a wet mask.

## Live skill (holdout WY2019 to 2020)

Train n=729 through 2018-09-30. Holdout n=823.

| Gage | Persistence RMSE | NWM RMSE | Bias (NWM minus USGS) |
|------|-----------------:|---------:|----------------------:|
| Anderson 03348000 | 676 | 488 | -10 |
| Nora 03351000 | 1,243 | 1,316 | +70 |
| Indianapolis 03353000 | 1,450 | 1,994 | +319 |
| Centerton 03354000 | 1,795 | 2,414 | +483 |

Caveats (none reverse the ranking): retrospective through 2020, noon UTC vs daily mean 00060, cfs not feet.

## Next

Why bias grows below Anderson (Fall Creek, reservoirs, rating) is a new tree, or stop. Do not start it from this commit. This tree is finished at `fa2e315`.

## Stage 0

Synthetic four-gage series so CI runs without S3. Fixture figures stay under `logs/stage0_fixture/`.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src:. python3 scripts/run_fixture.py logs/stage0_fixture
.venv/bin/python -m pytest tests -q
PYTHONPATH=src:. python3 scripts/run_live.py logs/nora_live
```

Do not use stock `/usr/bin/python3 -m pytest`. Live `run_live.py` exits 2 on empty NWM or NWIS. Two figures max.

| File | Role |
|------|------|
| [METHODOLOGY.md](METHODOLOGY.md) | Locked contract |
| [AGENTS.md](AGENTS.md) | Agent rules |
| [CHECKLIST.md](CHECKLIST.md) | Operator list |
| `src/nwmerr/` | NWIS, NLDI COMID, NWM zarr, skill, figures |
| `nwmforge/` | GraphForge pin |

Next reach: 
- [![white_river_anderson_nora](https://img.shields.io/badge/white__river__anderson__nora-2e7d32?style=for-the-badge)](https://github.com/martialsystems/white_river_anderson_nora)
  
Write-up: 
- [![White River Q](https://img.shields.io/badge/White_River_Q-2e7d32?style=for-the-badge)](https://gist.github.com/martialsystems/1104e5e47b8a04006ec694d289d43639)

This tree does not read `p_sfha` and is not a flood map.

[![Open the research console](https://img.shields.io/badge/Open_the_research_console-2e7d32?style=for-the-badge)](https://martialsystems.github.io/indiana_wx_pages/)
