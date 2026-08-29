# Methodology: NWM versus USGS on the White River

Question: When does the National Water Model miss USGS discharge on the White River at Nora and three sister gages?

## Layers

| Layer | Role | Source |
|-------|------|--------|
| Gages | Anderson 03348000, Nora 03351000, Indianapolis 03353000, Centerton 03354000 | NWIS daily 00060. Empty site stops that site. |
| COMID | NWM reach | NLDI pin: 18474953, 18476353, 18476879, 18477453 |
| NWM Q | routed streamflow | Retrospective v2.1 `chrtout.zarr` (m³/s × 0.01, to cfs). Noon UTC as the daily value. Empty cube stops. |
| 2026 overlay | named confirmation | Operational NWM only. Not in v2.1 retrospective (ends 2020). Claimed 2026 without files is refused. |

NWM outputs streamflow, not stage. Residual is cfs. Nora EXSA rating may map Q to feet on a later figure; v1 Figure 1 is discharge.

## Skill

Temporal split on the retrospective: train through 2018-09-30, hold out from 2018-10-01. August 2026 is not in train. At each gage: persistence, NWM, climatology. RMSE and MAE in cfs.

Error model B: Ridge of Nora residual on NWM Q, yesterday USGS Q, day-of-year. Report versus residual = 0 and versus persistence of residual. If B loses, that is the result.

Live v2.1 retrospective (2016-10-01 to 2020-12-31, noon UTC): NWM RMSE beats persistence only at Anderson (488 vs 676 cfs). Nora persistence 1,243 vs NWM 1,316. Bias -10, +70, +319, +483 cfs Anderson to Centerton. Ridge B on the Nora residual loses to residual persistence (1,271 vs 1,038 cfs). 2026 overlay off.

## Figures

1. Nora holdout hydrograph: USGS Q, NWM, persistence.
2. Four-gage residual strip: mean holdout (NWM − USGS). Caption: not a wet mask.

## Claims

Allowed: NWM versus USGS Q; residual at Anderson / Nora / Indianapolis / Centerton; when NWM misses; persistence is the bar.

Banned: 100-year exceedance; P as a forecast; HAND as a FIRM; residual strip as inundation; flood warning; NWM covers the library; training on FEMA; climate; a third figure.
