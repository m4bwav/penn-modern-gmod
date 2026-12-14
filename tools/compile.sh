#!/bin/sh
# Full compile of src/gm_penn_modern.vmf, pack src/materials into the BSP, copy into Garry's Mod maps.
set -e
G="${GMOD:-D:/SteamLibrary/steamapps/common/GarrysMod}"
cd "$(dirname "$0")/.."
. tools/gmod_lock.sh; gmod_lock_take   # shared GMod lock, released on exit
python tools/build_vmf.py
python tools/pm_textures.py
[ -f tools/pm_models.py ] && python tools/pm_models.py
# Props must slope the same way as the clip brushes under them (a mirrored escalator is ridden through
# the air). modwright's source-align reads the compiled .vvd files, so it sees what studiomdl did.
MW="${MODWRIGHT:-../modwright/skills/modwright/scripts/mw.py}"
if [ -f "$MW" ]; then
  python "$MW" source-align src/gm_penn_modern.vmf --models src > src/align.json || { echo "prop alignment FAILED: see src/align.json"; exit 1; }
else echo "warning: modwright not found at $MW (set MODWRIGHT): prop alignment unchecked"; fi
mkdir -p "$G/garrysmod/materials/pennmodern"
mkdir -p src/materials/pennmodern; for f in src/materials/pennmodern/*; do [ -e "$f" ] && cp "$f" "$G/garrysmod/materials/pennmodern/"; done
# vbsp's exit code is lost in a pipe and it can fail while an old BSP stays on disk: remove it first
# and stop when vbsp reports a fatal error.
rm -f src/gm_penn_modern.bsp
"$G/bin/vbsp.exe" -game "$G/garrysmod" src/gm_penn_modern > src/vbsp.log 2>&1; tail -15 src/vbsp.log
if [ ! -f src/gm_penn_modern.bsp ] || grep -q -i -E "bad normal|leaked|too many" src/vbsp.log; then echo "vbsp FAILED: see src/vbsp.log"; exit 1; fi
"$G/bin/vvis.exe" -game "$G/garrysmod" ${FAST:+-fast} src/gm_penn_modern 2>&1 | tail -4
"$G/bin/vrad.exe" -game "$G/garrysmod" ${FAST:+-fast} -both -lights src/lights.rad src/gm_penn_modern 2>&1 | tail -4
: > src/packlist.txt
for f in src/materials/pennmodern/*; do [ -e "$f" ] || continue; printf 'materials/pennmodern/%s\n%s\n' "$(basename "$f")" "$(cygpath -w "$PWD/$f" 2>/dev/null || echo "$PWD/$f")" >> src/packlist.txt; done
for f in src/materials/models/pennmodern/* src/models/pennmodern/*; do [ -e "$f" ] || continue; r="${f#src/}"; printf '%s\n%s\n' "$r" "$(cygpath -w "$PWD/$f" 2>/dev/null || echo "$PWD/$f")" >> src/packlist.txt; done
"$G/bin/bspzip.exe" -addlist src/gm_penn_modern.bsp src/packlist.txt src/gm_penn_modern.bsp 2>&1 | tail -2
cp src/gm_penn_modern.bsp "$G/garrysmod/maps/"
mkdir -p "$G/garrysmod/lua/autorun/server" && cp tools/lua/pm_trains_sv.lua "$G/garrysmod/lua/autorun/server/"   # trains run on a local launch too, not only from the Workshop addon
mkdir -p "$G/garrysmod/maps/thumb" && cp src/thumb/gm_penn_modern.png "$G/garrysmod/maps/thumb/"   # spawn-menu icon
ls -la src/gm_penn_modern.bsp
