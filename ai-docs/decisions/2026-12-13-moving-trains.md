# Moving trains: brush func_tracktrain + Lua controller

Date: 2026-12-13. Status: built, tested (tools/train.sh).

Choice: each train is one `func_tracktrain` (all three cars' floors, walls, roofs as brushes; inside faces unlit materials, outside nodraw) wearing parented `prop_dynamic` pmcar.mdl skins, with parented `func_door` leaves. A server Lua file (tools/lua/pm_trains_sv.lua, shipped in the addon under lua/autorun/server) drives speeds, doors, dwell and passenger hand-over.

Why: a MOVETYPE_PUSH brush train carries standing, walking and jumping players with no extra code (tested: ride_walk PASS); prop_dynamic moved by SetPos does not carry players. Path S -> P -> H -> S (S has the teleport flag) loops the train out of sight. Two trains per track so the platform is busy and a hidden train is usually there to take riders.

Rejected: Lua-moved props (no player carrying); map I/O only (no randomised dwell, no hand-over); doors as model bodygroups (no collision).

Limits: without the addon's Lua (BSP alone) the trains stand in the tunnels. No train is spawned when none waits on the other track: riders wait in the hidden train (rank: arriving but hidden > waiting > in hold) or, with none, ride round on the same track.
