# Operator checklist

1. Fixture Stage 0 green: two figures, temporal split, no `p_sfha`.
2. Live: four NWIS gages, NLDI COMID pins, NWM v2.1 zarr.
3. Empty NWM or NWIS stops (`run_live.py` exit 2). 2026 overlay stays off unless operational files exist.
4. Holdout RMSE vs persistence and vs NWM. August 2026 not in train.
5. Residual strip caption: NWM minus USGS, not a wet mask.
6. Push public `martialsystems/white_river_nwm_error`.
