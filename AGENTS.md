# Agent notes: white_river_nwm_error

Public GitHub. MIT. Question: When does the National Water Model miss USGS discharge on the White River at Nora and three sister gages?

Science lock: `fa2e315`. Real result, not a failed download. Anderson is the only gage where NWM beats persistence. Nora down: yesterday's Q wins; bias +70 to +319 to +483 cfs is routing / lateral inflow. Names: Anderson, Centerton. 2026 overlay stays a stop. Residual is NWM minus USGS, not water. Do not invert Nora to feet. Do not restamp rain-stage.

Do not edit rain-stage (`e41fd69` / `f8a7f5e`), Nora HAND, FIM, HWM, or map-completion. Do not paint HAND. Do not read `p_sfha`. Do not start Fall Creek / reservoir / rating tree from this snapshot unless the operator asks for a new repo.

`nwmforge/` is the GraphForge pin: no `p_sfha`, temporal split, NWM fetch-or-stop, claim bans.

## Verify

`python3 ~/agent_laws_verify_before_done/vbd_gate.py check --app-root . --claim-done`

`vbd.runtime.json` runs pytest, `scripts/run_fixture.py`, and `nwmforge/scripts/sanity_nwmforge.py`.
