# Prompt: moving trains in the three station maps

Run this in a session started in `D:/m4bwa/Claude/Projects/Ai`. It is repeatable: each run does the next unfinished map, then updates the state section at the bottom of this file and prints the start command again.

## Goal

Trains that behave like real trains in all three Garry's Mod station maps:

1. A train rolls in from the tunnel, slows and stops at the platform.
2. Its doors open (visibly: door panels slide, a chime is optional) and it sits for a while (60-120 s, randomised per train).
3. The doors close, it pulls out and leaves through the far tunnel.
4. A player still aboard when it leaves is moved to a train coming back into the station on another track. Keep the player's offset inside the car and their view angle, so they arrive standing in a car as it pulls in. Do this out of sight (inside the black tunnel), never in view.
5. Trains on different tracks run on staggered timers, so something is usually arriving, waiting or leaving.

## The maps (read each repo's AGENTS.md and ai-docs/HANDOFF.md first)

| Map | Repo (local) | Track level now |
|---|---|---|
| gm_penn_modern | Ai/penn-modern-gmod, m4bwav/penn-modern-gmod | Island platform, two tracks at z -600, four static `pmcar.mdl` MultiLevel coaches on the north track, black tunnel ends (build_vmf.py `platforms()`) |
| gm_penn_station (1910) | Ai/penn-gmod, m4bwav/penn-gmod | Island platforms under the concourse stairs, one track per gap, brush rails, dark portals 40 ft deep at the west wall; "the train comes in a later session" (build_vmf.py area 4) |
| Grand Central | Ai/gcs-gmod, m4bwav/gcs-gmod | Check first. If it has no track level, say so in the state section and either build a minimal platform and track slice (ask on an askwright page only if the scope is unclear) or skip it |

Order: gm_penn_modern first (it has a train model and the newest tooling), then penn-gmod, then gcs-gmod. One map per PR.

## Approach (verify before building; record the choice in ai-docs/decisions/)

- Research how GMod maps do scripted trains before writing code: `func_tracktrain` on `path_track` with parented `func_door` or animated door props, versus a small server Lua controller (a scripted entity or a map Lua file, as pm_walk_sv.lua does) that moves `prop_dynamic` cars with `SetPos`/`SetAngles` or uses a `func_movelinear`. Prefer what keeps players riding smoothly (physics parenting and player carrying are the usual failure) and what ships inside the BSP or the addon on the Workshop. Write the finding to ai-docs/solutions/.
- Players inside the car must move with it: test that standing, walking and jumping in a moving car work, and that the doors block when closed.
- Doors: the car model needs door openings and separate door parts. Extend the model generator (pm_models.py / penn_models.py) with doors as separate models or bodygroups; keep the car's outside look.
- The teleport: when a departing train reaches the hidden tunnel point, find every player inside its car volumes, pick a train that is about to arrive on another track (spawn one if none), and move each player to the same local offset in that train before it comes into view. Keep their velocity relative to the car.
- Sound: a rumble or approach sound, a door chime. Only redistributable sounds (stock HL2/GMod sounds or CC0/CC BY logged in refs/SOURCES.md).
- Performance: the platforms must stay well above 60 fps in shots.sh.

## Tests (no claim of "works" without them)

- Extend the walk test (tools/walk.sh + the walk Lua) or add a train test that logs: train arrives, stops within a few units of its mark, doors open, dwell time, doors close, departs; a bot or forced player boards, rides out and is logged arriving on another track inside a car; a player on the platform is never hit or pushed onto the track by a closing door.
- shots.sh: add cameras for a train arriving, doors open, and the inside of a car.
- All existing walk routes still PASS.

## Rules

- One worktree per map session; merge through PRs and merge your own PR once checks pass.
- Shared Garry's Mod install: everything that launches gmod.exe or writes into garrysmod/ goes through the repo's compile/shots/walk/package scripts, which hold `C:/Users/m4bwa/.chainwright/gmod.lock`. Kill only the gmod.exe you started. Never touch the other map's names.
- Never edit a VMF by hand; generate it from Python.
- Release each map: README, Workshop description and update through tools/package.sh (updates pre-approved), licence audit note if new assets, tag and GitHub release.
- Lessons about Source trains, door props and player carrying go into modwright (Source/GMod section) and polywright (train car models with doors) through PRs, and level-design points (dwell times, where trains stop, platform safety) into ludowright.
- Log every dead end as you find it in the repo's ai-docs/log/.

## State (update at the end of each run)

- gm_penn_modern: done 2026-12-13, 0.7.0 (brush func_tracktrain + pm_trains_sv.lua; see that repo's decisions/2026-12-13-moving-trains.md and solutions/moving-trains-in-source.md, reuse them for the next maps). Lessons merged 2026-12-13: modwright#29 (references/source-trains.md), polywright#121 (vehicles with doors), ludowright#114 (principle 59).
- gm_penn_station (penn-gmod): done 2026-12-13, 0.8.0 (PR #75, Workshop updated, tag v0.8.0). Tracks 1/3/5, two trains each, tracks along y; Lua reads each track's axis from its path_track nodes, so penn_trains_sv.lua is the more general base for gcs-gmod. Doors on both sides plus trap plates over the platform gap. Run penn_textures.py by hand after adding textures. train.sh 11 PASS.
- Grand Central (gcs-gmod): done 2026-12-13, 0.21.0 (PR #97, Workshop updated, tag v0.21.0). Upper shed tracks -474/-186/186/474, one 3-car brush train each, built at the platform; Grand Central is a terminal, so the path is S <-> P and trains back out (orientationtype 0). Hand-over retried every tick while hidden, 60 s no-hand-back guard. train.sh all PASS, walk 10/10. See gcs-gmod decisions/2026-12-13-moving-trains.md.
- All three maps done. Terminal lessons merged into modwright 2026-12-13 (#30). A further run only polishes (seats, gangways, cab fronts), one map per PR, penn_modern first.
- Polish 1, gm_penn_modern: done 2026-12-13, 0.7.1 (PR #25, Workshop updated, tag v0.7.1): brush seats in each car, gangways between cars (end walls and pmcar.mdl ends opened), train test step 6 walks through a gangway, train_doors camera fixed. Next polish run: penn-gmod seats and gangways (copy build_vmf.py SEATX / GANGW pattern), then gcs-gmod, then cab fronts on penn_modern.
- Polish 2, penn-gmod: done 2026-12-13, 0.8.1 (PR #76, Workshop updated, tag v0.8.1): green plush brush seats (new unlit penn/car_seat), gangways between coaches, coach diaphragm model opened to a frame; train.sh 12 PASS incl. gangway step. Next polish run: gcs-gmod seats and gangways (same SEATX / GANGW pattern; its cars are brush trains), then cab fronts on penn_modern.
- Polish 3, gcs-gmod: done 2026-12-13, 0.21.1 (PR #98, Workshop updated, tag v0.21.1): blue 2 + 2 seats, gangways between cars, inCar 522 covers gangways; train.sh all PASS incl. gangway step, walk 10/10. Next polish run: cab fronts on penn_modern (plan item 2), then penn-gmod and gcs-gmod.
- Polish 4, gm_penn_modern cab fronts: done 2026-12-13, 0.7.2 (PR #29, Workshop updated, tag v0.7.2): pmcab_a / pmcab_b.mdl (pmcar(cab) with a closed front, generated mlcab texture: windshield, number board, stripes, headlights; anticlimber), on both end cars of every train; train_cab shot; train.sh 13 PASS, walk 27/27. Mirror for the far end needs a second model, not a 180-degree turn, because the doors are on one SMD side. Next polish run: cab fronts on penn-gmod (its 1910 coaches: a steam locomotive front is out of scope, so a closed observation or baggage end), then gcs-gmod (brush trains: brush cab ends).
- Polish 5, penn-gmod rear ends: done 2026-12-13, 0.8.2 (PR #77, Workshop updated, tag v0.8.2): the front is the DD1 electric, so only the rear needed closing; pcoach_end.mdl (coach(closed=True): Tuscan end panel, end door and window, closed diaphragm, buffer beam, steps, grab irons, red marker lamps) at the rear coach; train_rear shot; train.sh 12 PASS. Next polish run: gcs-gmod brush cab ends on both ends of its brush trains (terminal: they back out, so both ends show), then the chain of polish is finished.
- Polish 6, gcs-gmod cab ends: done 2026-12-13, 0.21.2 (PR #99, Workshop updated, tag v0.21.2): build_vmf.py cab_end() brush cab fronts on both ends of every train (windshields, route board, headlights, new unlit gcs/cab_red markers, anticlimber, within 6 u of the end wall); train_cab shot 147 fps; train.sh all PASS, walk 10/10. The polish chain is finished: a further run has nothing queued; stop and report unless Mark adds items here.

## End of run

Update the state section above and the map's HANDOFF.md, run the wrap-up, then print:

`Execute D:/m4bwa/Claude/Projects/Ai/penn-modern-gmod/ai-docs/plans/2026-12-13-moving-trains-prompt.md`
