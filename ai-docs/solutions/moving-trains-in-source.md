# Moving trains in Source / GMod (found 2026-12-13)

- func_tracktrain (spawnflags 1|2|16|512, orientationtype 0) on path_track; drive with `Fire("SetSpeedReal", v)` from a Tick hook every 0.05 s and `Fire("Stop")`. Braking v = sqrt(2*60*d), clamped 12..450 u/s: stops 1.6-1.8 u from the mark.
- Use a tools/toolsorigin brush at the train centre on the rail; path_track at rail height, height 0.
- A train whose initial target IS the node before a teleport node drives the whole path back to it instead of teleporting. Start it on a node just short of that one (pmt_*_H0).
- The teleport flag (path_track spawnflag 16) on S makes H -> S a jump. Detect it from the position change and move riders by the same delta.
- Parented func_door leaves move with the train and block players when closed, but they pass through a player while closing (they are never Blocked). Use a Lua doorway sensor: reopen if a player is in a doorway, retry in 4 s.
- Brush lightmaps stay where vrad baked them, so the inside of the cars uses UnlitGeneric materials. The skin is a parented prop_dynamic (a model without $staticprop), lit wherever it is: dark in the unlit tunnels.
- Hand-over: car frame = rotate(pos - train origin, -train yaw); keep velocity minus the train's velocity, add the view yaw difference.
- Sounds (stock, in GMod): ambient/machines/train_wheels_loop1.wav, buttons/bell1.wav.
