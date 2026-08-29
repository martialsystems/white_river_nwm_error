# Agent notes: white_river_nwm_error

Public GitHub. MIT. Question: When does the National Water Model miss USGS discharge on the White River at Nora and three sister gages?

Do not edit rain-stage (`e41fd69` / `f8a7f5e`), Nora HAND, FIM, HWM, or map-completion. Do not restamp rain-stage. Do not paint HAND. Do not read `p_sfha`. Do not start pluvial, CoCoRaHS, tile-drain, or HUC-12 travel time from this tree.

Gages are the four NWIS IDs. 03348000 is Anderson. 03354000 is Centerton. NWM 2026 overlay without files is a stop. Retrospective skill can still run.

`nwmforge/` is the GraphForge pin: no `p_sfha`, temporal split, NWM fetch-or-stop, claim bans.

## Verify

`python3 ~/agent_laws_verify_before_done/vbd_gate.py check --app-root . --claim-done`

`vbd.runtime.json` runs pytest, `scripts/run_fixture.py`, and `nwmforge/scripts/sanity_nwmforge.py`.
