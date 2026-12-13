#!/bin/sh
# Train test: launch GMod on gm_penn_modern with the train controller (pm_trains_sv.lua) and
# tools/lua/pm_train_test_sv.lua, which boards, rides and checks the trains and writes PASS/FAIL lines. Run after compile.sh.
G="${GMOD:-D:/SteamLibrary/steamapps/common/GarrysMod}"
cd "$(dirname "$0")/.."
. tools/gmod_lock.sh; gmod_lock_take   # shared GMod lock, released on exit
D="$G/garrysmod/data"
echo 4000 > "$G/steam_appid.txt"
mkdir -p "$G/garrysmod/lua/autorun/server" "$D"
cp tools/lua/pm_train_test_sv.lua "$G/garrysmod/lua/autorun/server/pm_train_test_sv.lua"
cp tools/lua/pm_trains_sv.lua "$G/garrysmod/lua/autorun/server/pm_trains_sv.lua"
cp tools/lua/a_pm_nofnaf.lua "$G/garrysmod/lua/autorun/a_pm_nofnaf.lua"
rm -rf "$D/pm_train"; echo go > "$D/pm_train_go.txt"
gmod_snapshot
"$G/gmod.exe" -windowed -w 1280 -h 720 -novid -nojoy -condebug +sv_cheats 1 +vj_fnaf_cache 0 +map gm_penn_modern &
for n in $(seq 1 ${WAIT:-110}); do [ -f "$D/pm_train/done.txt" ] && break; sleep 5; done
sleep 2
gmod_kill_own
rm -f "$G/garrysmod/lua/autorun/server/pm_trains_sv.lua" "$G/garrysmod/lua/autorun/server/pm_train_test_sv.lua" "$G/garrysmod/lua/autorun/a_pm_nofnaf.lua" "$D/pm_train_go.txt"
cat "$D/pm_train/result.txt" 2>/dev/null || { echo "no train result: see $G/garrysmod/console.log"; exit 1; }
! grep -q FAIL "$D/pm_train/result.txt"
