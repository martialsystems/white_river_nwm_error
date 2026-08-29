# White River NWM error

When does the National Water Model miss USGS discharge on the White River at Nora and three sister gages?

This tree evaluates NOAA NWM v2.1 retrospective streamflow against USGS 00060 at four White River sites, upstream to downstream: **03348000 Anderson**, **03351000 Nora**, **03353000 Indianapolis**, **03354000 Centerton**. Residual is NWM minus USGS, in cfs. The strip is that residual, not a wet mask. This tree does not read `p_sfha` and does not paint HAND.

NWM beats persistence at Anderson (RMSE 488 vs 676 cfs). At Nora and downstream, persistence wins. Mean bias grows down the river: Anderson -10 cfs, Nora +70, Indianapolis +319, Centerton +483. August 2026 is not in this retrospective (ends December 2020), so that overlay is a stop.

Sibling rain-stage (negative live result): https://github.com/martialsystems/white_river_rain_stage  
Sibling Nora HAND: https://github.com/martialsystems/white_river_stage_inundation

Official names: 03348000 is Anderson, not Muncie. 03354000 is Centerton, not Waverly.

![Figure 1. Nora holdout hydrograph](logs/nora_live/hydrograph.png)

Figure 1. Live holdout at Nora: USGS Q, NWM, persistence. Persistence RMSE 1,243 cfs; NWM 1,316 cfs. NWM tracks events and under-peaks.

![Figure 2. Residual strip](logs/nora_live/residual_strip.png)

Figure 2. NWM minus USGS, not a wet mask. Anderson to Centerton. Bias increases downstream.

## Live skill (holdout WY2019 to 2020)

Train n=729 through 2018-09-30. Holdout n=823. Daily noon UTC NWM vs USGS daily 00060. Units cfs.

| Gage | Persistence RMSE | NWM RMSE | Bias (NWM minus USGS) |
|------|-----------------:|---------:|----------------------:|
| Anderson 03348000 | 676 | 488 | -10 |
| Nora 03351000 | 1,243 | 1,316 | +70 |
| Indianapolis 03353000 | 1,450 | 1,994 | +319 |
| Centerton 03354000 | 1,795 | 2,414 | +483 |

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

Do not use stock `/usr/bin/python3 -m pytest`. Live `run_live.py` exits 2 on empty NWM or NWIS. Two figures max, then this tree stops.

| File | Role |
|------|------|
| [METHODOLOGY.md](METHODOLOGY.md) | Locked contract |
| [AGENTS.md](AGENTS.md) | Agent rules |
| [CHECKLIST.md](CHECKLIST.md) | Operator list |
| `src/nwmerr/` | NWIS, NLDI COMID, NWM zarr, skill, figures |
| `nwmforge/` | GraphForge pin |
