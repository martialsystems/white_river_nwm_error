# Methodology: NWM versus USGS on the White River

Question: When does the National Water Model miss USGS discharge on the White River at Nora and three sister gages?

Live science is `fa2e315`. This is a real result, not a failed download. NWM beats persistence only at Anderson. From Nora down, yesterday's Q wins and high bias grows (+70 to +319 to +483 cfs): routing / lateral inflow on this stretch, not a global NWM failure. Ridge B on the Nora residual loses to residual persistence. Do not invert Nora Q to feet.

## Layers

| Layer | Role | Source |
|-------|------|--------|
| Gages | Anderson 03348000, Nora 03351000, Indianapolis 03353000, Centerton 03354000 | NWIS daily 00060. Empty site stops that site. Names are locked. |
| COMID | NWM reach | NLDI pin: 18474953, 18476353, 18476879, 18477453 |
| NWM Q | routed streamflow | Retrospective v2.1 `chrtout.zarr` (m³/s × 0.01, to cfs). Noon UTC as the daily value. Empty cube stops. |
| 2026 overlay | named confirmation | Operational NWM only. Not in v2.1 retrospective (ends 2020). Claimed 2026 without files is refused. Keep as a stop until that archive exists. |

NWM outputs streamflow, not stage. Residual is cfs. Figure 1 stays discharge.

Caveats (none reverse the ranking): retrospective through 2020, noon UTC vs daily mean 00060, cfs not feet.

## Skill

Temporal split on the retrospective: train through 2018-09-30, hold out from 2018-10-01. August 2026 is not in train. At each gage: persistence, NWM, climatology. RMSE and MAE in cfs.

Error model B: Ridge of Nora residual on NWM Q, yesterday USGS Q, day-of-year. Report versus residual = 0 and versus persistence of residual. B loses to residual persistence (1,271 vs 1,038 cfs). That is the result.

Live holdout: Anderson NWM 488 vs persistence 676. Nora 1,316 vs 1,243. Indianapolis 1,994 vs 1,450. Centerton 2,414 vs 1,795. Bias -10, +70, +319, +483 cfs.

## Figures

1. Nora holdout hydrograph: USGS Q, NWM, persistence. Not feet.
2. Four-gage RMSE bars: yesterday vs NWM. Caption: who wins vs yesterday. Bias stays in the table.

## Claims

Allowed: NWM versus USGS Q; residual at Anderson / Nora / Indianapolis / Centerton; when NWM misses; persistence is the bar; routing / lateral-inflow pattern below Anderson.

Banned: 100-year exceedance; P as a forecast; HAND as a FIRM; residual strip as inundation or water; flood warning; NWM covers the library; training on FEMA; climate; a third figure; inverting Nora Q to feet.

## Next

Why bias grows below Anderson (Fall Creek, reservoirs, rating) is a new tree, or stop. Do not start it from `fa2e315`.
