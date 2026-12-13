![gm_penn_modern](docs/banner.jpg)

# gm_penn_modern

**Play it:** [Steam Workshop: Penn Station today (gm_penn_modern)](https://steamcommunity.com/sharedfiles/filedetails/?id=3846578407)

A Garry's Mod map of today's New York Penn Station, built at true scale (1 ft = 12 units). Release 0.7.2 has five areas, and its trains and escalators move: every escalator carries you up or down on its own lane with moving steps, and a pair of moving walkways runs through the passage under Eighth Avenue. Moynihan Train Hall is the 2021 hall in the old Farley post office across Eighth Avenue: a 31,000 sq ft room under a 92 ft glass skylight on gabled steel trusses, the four-faced clock, shop fronts under balconies on both sides, stairs up to the balconies, and two pairs of escalators down to the West End Concourse. From there a passage under Eighth Avenue leads into the LIRR concourse under Madison Square Garden, rebuilt in 2023: a 57 ft wide, 18 ft high corridor with wood-slat and lit white ceilings, white-and-blue columns carrying departure boards, ticket machines, and the 33rd Street entrance hall with its 40 ft lit ceiling grid and an escalator up toward the street. A stair from the LIRR corridor climbs to the old Amtrak main concourse one level up: a 240 x 150 ft hall under a louvred ceiling with round blue columns ringed by lights, a big departures board, ticket counters, a glazed waiting room with rows of seats, and an escalator down toward the tracks. Through the Amtrak hall's east wall is the NJ Transit concourse: a long hall on the same level with a diamond pink-and-grey granite floor, cream marble walls, white arched trusses under a raised vault down its middle on flared columns, track gates along the north wall and the NJ Transit ticket windows on the south wall. Below them both is a platform level 50 ft under the street: the Amtrak escalator and a stair through the NJ Transit floor land on an island platform between two tracks, with yellow edge strips, tan-and-blue columns, a low beamed concrete ceiling and NJ Transit MultiLevel trains that run on both tracks: each one rolls in out of a dark tunnel, stops at the platform, opens its doors for a minute or two, then closes them and leaves through the far tunnel. Inside, each car has rows of facing seats either side of an aisle, and gangways let you walk the length of the train, and each train ends in a cab car front with a windshield, a lit number board and headlights. Ride one out and you arrive in a train coming back in on the other track. The Eighth Avenue entrances come next (see the [plan](ai-docs/plans/penn-modern-plan.md)).

The map is written as VMF text by a Python script, not drawn in Hammer. The textures (floor, stone, shop fronts, LED boards, skylight glass) and the models (trusses, skylight, clock, escalators, departure boards, ticket machines, Amtrak columns, seats, NJ Transit trusses and columns, the MultiLevel coach) are made by scripts in `tools/`.

Screenshots from release 0.5.0:

| | |
|---|---|
| ![Hall looking east](docs/hall_west.jpg) | ![Hall looking west](docs/hall_east.jpg) |
| ![Escalator wells](docs/wells.jpg) | ![West End Concourse](docs/lower.jpg) |
| ![Side hall](docs/side_south.jpg) | ![Skylight](docs/hall_up.jpg) |
| ![LIRR concourse](docs/lirr_west.jpg) | ![33rd Street pavilion](docs/pavilion.jpg) |
| ![Passage under Eighth Avenue](docs/passage.jpg) | ![LIRR concourse looking west](docs/lirr_east.jpg) |
| ![LIRR ticket machines](docs/tvm.jpg) | ![Amtrak concourse](docs/amtrak_north.jpg) |
| ![Amtrak departures board](docs/amtrak_board.jpg) | ![Amtrak escalator atrium](docs/amtrak_esc.jpg) |
| ![NJ Transit concourse](docs/njt_west.jpg) | ![NJ Transit track gates](docs/njt_gates.jpg) |
| ![NJ Transit vault](docs/njt_vault.jpg) | ![NJ Transit ticket windows](docs/njt_tickets.jpg) |
| ![Platform with the train](docs/plat_train.jpg) | ![Stair up to NJ Transit](docs/plat_stair.jpg) |
| ![Train at the platform](docs/train_doors.jpg) | ![Inside a moving car](docs/train_inside.jpg) |
| ![Platform and the Amtrak escalator](docs/plat_esc.jpg) | ![Stair from the NJ Transit floor](docs/njt_stairtop.jpg) |

### Level map

![Level map](docs/level-map.png)

## Build

Needs Garry's Mod (set `GMOD` if it is not in `D:/SteamLibrary/steamapps/common/GarrysMod`), Python 3 with Pillow, numpy and srctools, and Git Bash.

```sh
sh tools/compile.sh          # VMF, textures, models, vbsp/vvis/vrad, pack, copy to garrysmod/maps
UNCAP=1 sh tools/shots.sh    # screenshots and fps into shots/
sh tools/walk.sh             # walks every stair and escalator, PASS/FAIL per route
sh tools/train.sh            # boards, rides and checks the trains, PASS/FAIL per check
python tools/make_map.py     # docs/level-map.png
```

## Credits and licence

- Reference photos: Wikimedia Commons, CC0, CC BY and CC BY-SA, each with author and licence in [refs/SOURCES.md](refs/SOURCES.md). Used for proportions and colour only; none are in the map.
- Stock Half-Life 2 materials ship with Garry's Mod and are not bundled.
- The banner above was made with the Z-Image Turbo model (Apache-2.0) and is AI art, not a screenshot. No AI images are in the map.
- Tools: MIT ([LICENSE](LICENSE)). Map source, generated textures and screenshots: CC BY-SA 4.0.

Not affiliated with Amtrak, the LIRR, the MTA, NJ Transit or the Empire State Development Corporation.
