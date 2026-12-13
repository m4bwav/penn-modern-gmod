"""Build src/gm_penn_modern.vmf: today's New York Penn Station and Moynihan Train Hall at 1 ft = 12 u.

Blockout stage (session 2): Moynihan Train Hall with escalator wells down to a stub of the West End
Concourse, two-storey side halls with the 20 ft balcony, the wall band up to the truss springing,
and the skylight as a sky ceiling. The transverse trusses, secondary steel and clock are MDL
(tools/pm_models.py) placed as prop_static. Sizes: ai-docs/notes/moynihan-dimensions.md.
Patterns for vaults, bays, arches, lights and the tonemap: tools/penn1910_build_vmf.py.
Run: python tools/build_vmf.py
"""
from pathlib import Path

import vmf_lib
from vmf_lib import box, ent, nid, yprism, _id

FT = 12
OUT = Path(__file__).resolve().parent.parent / "src" / "gm_penn_modern.vmf"

# Moynihan Train Hall, inside the Farley Building's former mail-sorting room. Long axis = x
# (east-west, +x toward Eighth Avenue and Penn Station across it).
HX, HY = 200 * FT // 2, 155 * FT // 2     # 200 x 155 ft = 31,000 sq ft (cited area, derived aspect)
H = 92 * FT                               # skylight 92 ft (cited)
SPRING = 50 * FT                          # truss springing (derived)
BALC = 20 * FT                            # balcony level (cited)
SIDE = 25 * FT                            # depth of each side hall under the balcony (derived)
T = 64                                    # shell thickness
SLAB = 24                                 # hall floor slab over the lower concourse
# West End Concourse stub under the hall: the escalators land here (derived, ~30 ft down).
LZ = -30 * FT
LX, LY = 70 * FT, 40 * FT
WX = 28 * FT                              # escalator wells run x = -WX..WX
WELLS = ((-26 * FT, -14 * FT), (14 * FT, 26 * FT))   # y ranges of the two wells
TRUSS_X = (-50 * FT, 0, 50 * FT)          # 3 transverse trusses, 4 bays (counted in the CC0 wide shots)
TEX_FLOOR = "pennmodern/floor_marble"     # tools/pm_textures.py
TEX_WALL = "pennmodern/wall_stone"
TEX_TRIM = "pennmodern/trim_dark"
TEX_SHOP = "pennmodern/storefront"
TEX_PYLON = "pennmodern/pylon_screen"     # 256 x 256 mapped once onto the pylon's 36 u screen
BOARDS = ("pennmodern/board_name", "pennmodern/board_info")
# Board textures are 1024 x 512 mapped once onto a 30 x 15 ft face (360 x 180 u): faces start on
# multiples of 360 in x and 180 in z so the texture origin lines up.
vmf_lib.SCALE.update({TEX_FLOOR: 0.375, TEX_WALL: 0.5, TEX_TRIM: 0.25, TEX_SHOP: 0.375,
                      BOARDS[0]: 0.3515625, BOARDS[1]: 0.3515625, TEX_PYLON: 0.140625})
TEX_GLASS = "pennmodern/glass_clean"      # pm_textures.py; the stock glasswindow007a looked dirty up close
TEX_RAILCAP = "pennmodern/trim_dark"      # handrail on top of every glass balustrade
STW, STL = 6 * FT, 22 * 16                # balcony stair: 6 ft wide, 22 risers of 12 u on 16 u treads
LAND = 6 * FT                             # top landing at the west end; the stair foot faces east into the hall
TEX_SKY = "tools/toolsskybox"
# Area 2, the LIRR concourse (2023 rebuild) east of Eighth Avenue at the West End Concourse level.
# Sizes: ai-docs/notes/lirr-dimensions.md. Long axis x, +x east toward Seventh Avenue.
CW, CH = 15 * FT, 12 * FT                 # passage under Eighth Avenue: 30 ft wide, 12 ft high (derived)
CX0 = 2040                                # concourse west wall (passage ~90 ft long, derived)
CX1 = CX0 + 400 * FT                      # 400 ft modelled (derived slice of the corridor)
CY = 342                                  # 57 ft wide (doubled in 2023, derived from 'doubled')
CC = LZ + 18 * FT                         # 18 ft ceiling (cited: 'at least 18 feet')
PX0, PX1 = 4200, 5400                     # 33rd Street entry pavilion, lit coffered ceiling (derived)
PZ = 10 * FT                              # pavilion ceiling, 40 ft over the concourse floor (derived)
MX = 5072                                 # street-level mezzanine x = MX..PX1 at z 0, escalator up to it
EY0, EY1 = -272, -128                     # escalator band (escalator.mdl, 12 ft wide)
COLY = 60                                 # column row, where the wood and white ceilings meet
TEX_GRANITE = "pennmodern/floor_granite"
TEX_WOOD = "pennmodern/ceil_wood"
TEX_CWHITE = "pennmodern/ceil_white"
TEX_LIGHTBOX = "pennmodern/lightbox"
TEX_COL = "pennmodern/column_blue"        # 512 tall, mapped once onto the 216 u column (col_uv)
TEX_WWHITE = "pennmodern/wall_white"
TEX_SIGN = "pennmodern/sign_band"         # 1024 x 128 overhead wayfinding band, 40 x 5 ft
vmf_lib.SCALE.update({TEX_GRANITE: 0.1875, TEX_LIGHTBOX: 0.46875, TEX_CWHITE: 0.375, TEX_WWHITE: 0.375})
# Area 3, the Amtrak (main) concourse: one level below the street and one above the LIRR concourse
# (cited), south of the LIRR corridor under Madison Square Garden. Sizes: ai-docs/notes/amtrak-dimensions.md.
AZ = -20 * FT                             # floor 20 ft below the street, 10 ft above the LIRR floor (derived)
AC = AZ + 14 * FT                         # 14 ft louvred ceiling (derived)
RZ = AZ + 18 * FT                         # raised centre ceiling over the escalator atrium (derived)
AX0, AX1 = 2000, 2000 + 240 * FT          # 240 x 150 ft hall (derived)
AY1 = -CY - T - 256                       # north wall: a 21 ft stair passage up from the LIRR corridor
AY0 = AY1 - 150 * FT
SX0, SX1 = 2928, 3120                     # 16 ft stair opening in the LIRR south wall (clear of the TVM banks)
RX0, RX1, RY0, RY1 = 2720, 4160, -1920, -1200   # raised ceiling
EX0, EX1 = 3700, 3700 + 56 * FT           # escalator well (escalator.mdl run), down 30 ft toward the tracks
EYC = -1560
WRX, WRY = 2720, -2000                    # glazed ticketed waiting room in the south-west corner
TEX_TERRAZZO = "pennmodern/floor_terrazzo"
TEX_CAM = "pennmodern/ceil_amtrak"
TEX_AMBOARD = "pennmodern/amboard"        # 1024 x 256, mapped once onto a 40 x 10 ft face
vmf_lib.SCALE.update({TEX_TERRAZZO: 0.5, TEX_CAM: 0.75})
# Area 4, the NJ Transit concourse: same level as the Amtrak hall (cited), east of it toward Seventh
# Avenue. Sizes: ai-docs/notes/njt-dimensions.md. Long axis x, the track gates on its north wall.
NX0, NX1 = AX1 + T, AX1 + T + 200 * FT    # 200 ft modelled (derived)
NY0, NY1 = -1800, -1080                   # 60 ft wide (derived)
OY0, OY1 = -1560, -1320                   # 20 ft opening in the Amtrak hall's east wall, 12 ft high
NC = AZ + 12 * FT                         # 12 ft side ceilings (derived)
VY0, VY1 = -1580, -1300                   # trussed white vault down the middle (njtruss.mdl)
VZ = AZ + 20 * FT                         # vault crown 20 ft (derived; reaches street level, z 0)
TEX_NJFLOOR = "pennmodern/floor_njt"
TEX_NJWALL = "pennmodern/wall_njt"
TEX_GATES = "pennmodern/trackgates"       # 2048 x 128, mapped once onto the north wall, 200 x 12.5 ft
TEX_NJTIX = "pennmodern/njt_tickets"      # 1024 x 128, mapped once onto an 80 x 10 ft counter front
vmf_lib.SCALE.update({TEX_NJFLOOR: 0.25, TEX_NJWALL: 0.375})
# Area 5, the platforms: one island platform between two tracks under the Amtrak and NJ Transit halls,
# 30 ft below them (the Amtrak escalator lands on it). Sizes: ai-docs/notes/platform-dimensions.md.
QZ = AZ - 30 * FT                         # platform top
RAIL = QZ - 48                            # top of rail, 48 in below a high-level platform (cited)
QX0, QX1 = 2400, NX1                      # 412 ft modelled; the tracks run on into black tunnel mouths
QY0, QY1 = -1776, -1392                   # 32 ft island platform (derived)
TW = 144                                  # 12 ft trackway each side
QC = AZ - T                               # ceiling = underside of the concourse floors
JX0, JX1, JY0, JY1 = 6560, 7040, -1760, -1640   # 10 ft stair from the NJ Transit floor, 30 risers
TEX_QFLOOR = "pennmodern/plat_floor"
TEX_QEDGE = "pennmodern/plat_edge"
TEX_BALLAST = "pennmodern/ballast"
TEX_TUNNEL = "pennmodern/tunnel_wall"
TEX_QCEIL = "pennmodern/plat_ceil"
TEX_QCOL = "pennmodern/plat_col"
vmf_lib.SCALE.update({TEX_QFLOOR: 0.375, TEX_QEDGE: 0.125, TEX_BALLAST: 0.25, TEX_TUNNEL: 0.5, TEX_QCEIL: 0.5,
                      TEX_QCOL: 0.25})


def hall(W):
    # Shell: walls from the lower concourse floor up, sky ceiling (the skylight for now).
    W(box(-HX - T, -HY - T, H, HX + T, HY + T, H + T, TEX_SKY))
    W(box(-HX - T, -HY - T, -SLAB, -HX, HY + T, H, TEX_WALL))
    W(box(HX, -HY - T, -SLAB, HX + T, HY + T, H, TEX_WALL))
    W(box(-HX, -HY - T, -SLAB, HX, -HY, H, TEX_WALL))
    W(box(-HX, HY, -SLAB, HX, HY + T, H, TEX_WALL))
    # Floor slab with the two escalator wells cut out of the middle strip.
    W(box(-HX, -HY, -SLAB, -WX, HY, 0, TEX_FLOOR))
    W(box(WX, -HY, -SLAB, HX, HY, 0, TEX_FLOOR))
    ys = [-HY] + [v for w in WELLS for v in w] + [HY]
    for y0, y1 in zip(ys[::2], ys[1::2]):
        W(box(-WX, y0, -SLAB, WX, y1, 0, TEX_FLOOR))
    # Glass balustrades round the wells, 42 in.
    # No balustrade across the top end of each escalator (south well tops out east, north west).
    for (y0, y1), top_east in zip(WELLS, (True, False)):
        ends = [(-WX - 2, -WX)] if top_east else [(WX, WX + 2)]
        for x0, x1, ya, yb in [(-WX, WX, y0 - 2, y0), (-WX, WX, y1, y1 + 2)] + [(a, b, y0 - 2, y1 + 2) for a, b in ends]:
            [W(b) for b in glass_rail(x0, ya, 0, x1, yb, 42)]


def glass_rail(x0, y0, z0, x1, y1, z1):
    # A glass balustrade with a 3 u dark handrail cap, 1 u proud each side: bare glass reads as no rail.
    thin_y = (y1 - y0) <= (x1 - x0)
    dx, dy = (0, 1) if thin_y else (1, 0)
    return [box(x0, y0, z0, x1, y1, z1 - 3, TEX_GLASS),
            box(x0 - dx, y0 - dy, z1 - 3, x1 + dx, y1 + dy, z1, TEX_RAILCAP)]


def lower(W):
    # West End Concourse stub, sealed on its own; open to the hall only through the wells.
    W(box(-LX - T, -LY - T, LZ - T, LX + T, LY + T, LZ, TEX_FLOOR))
    W(box(-LX - T, -LY - T, LZ, -LX, LY + T, -SLAB, TEX_WALL))
    # East wall with the opening to the passage under Eighth Avenue (lirr()).
    W(box(LX, -LY - T, LZ, LX + T, -CW, -SLAB, TEX_WALL))
    W(box(LX, CW, LZ, LX + T, LY + T, -SLAB, TEX_WALL))
    W(box(LX, -CW, LZ + CH, LX + T, CW, -SLAB, TEX_WALL))
    W(box(-LX, -LY - T, LZ, LX, -LY, -SLAB, TEX_WALL))
    W(box(-LX, LY, LZ, LX, LY + T, -SLAB, TEX_WALL))
    # Escalators blocked out as ramps (about 27 degrees): the south well climbs west to east,
    # the north well east to west, so both ends of the hall reach the concourse.
    for (y0, y1), up_east in zip(WELLS, (True, False)):
        poly = [(-WX, LZ), (WX, LZ), (WX, 0)] if up_east else [(-WX, LZ), (WX, LZ), (-WX, 0)]
        W(yprism(poly, y0, y1, "tools/toolsplayerclip"))   # walkable clip under escalator.mdl


def col_uv(n, s=216 / 512):
    if abs(n[2]) > 0.5:
        return vmf_lib.axes_for(n, s)
    u = "[%d %d 0 0] %g" % (((0, 1) if abs(n[0]) > 0.5 else (1, 0)) + (s,))
    return u, "[0 0 -1 %g] %g" % (CC / s, s)


def sign_uv(n, s=480 / 1024):
    # Band spans y = -CY..-CY + 480; read left to right from the west (normal -x) and the east (+x).
    if abs(n[0]) < 0.5:
        return vmf_lib.axes_for(n, 0.25)
    if n[0] < 0:
        u = "[0 -1 0 %g] %g" % ((-CY + 480) / s, s)
    else:
        u = "[0 1 0 %g] %g" % (CY / s, s)
    return u, "[0 0 -1 %g] %g" % ((PZ - 60) / s, s)


def lirr(W, E):
    # Passage under Eighth Avenue from the West End Concourse stub to the LIRR concourse.
    W(box(LX + T, -CW - T, LZ - T, CX0, CW + T, LZ, TEX_GRANITE))
    W(box(LX + T, -CW - T, LZ, CX0 - T, -CW, LZ + CH, TEX_WWHITE))
    W(box(LX + T, CW, LZ, CX0 - T, CW + T, LZ + CH, TEX_WWHITE))
    W(box(LX + T, -CW - T, LZ + CH, CX0 - T, CW + T, LZ + CH + T, TEX_CWHITE))
    # Concourse shell: floor, side walls and roof over the full height of the pavilion.
    top = PZ + T
    W(box(CX0 - T, -CY - T, LZ - T, CX1 + T, CY + T, LZ, TEX_GRANITE))
    # South wall with the stair opening up to the Amtrak concourse (amtrak()).
    W(box(CX0 - T, -CY - T, LZ, SX0, -CY, top, TEX_WWHITE))
    W(box(SX1, -CY - T, LZ, CX1 + T, -CY, top, TEX_WWHITE))
    W(box(SX0, -CY - T, CC, SX1, -CY, top, TEX_WWHITE))
    W(box(CX0 - T, CY, LZ, CX1 + T, CY + T, top, TEX_WWHITE))
    W(box(CX0 - T, -CY, PZ, CX1 + T, CY, top, TEX_LIGHTBOX))
    W(box(CX1, -CY, LZ, CX1 + T, CY, PZ, TEX_WWHITE))
    W(box(CX0 - T, -CY, LZ, CX0, -CW, PZ, TEX_WWHITE))
    W(box(CX0 - T, CW, LZ, CX0, CY, PZ, TEX_WWHITE))
    W(box(CX0 - T, -CW, LZ + CH, CX0, CW, PZ, TEX_WWHITE))
    # 18 ft ceilings either side of the pavilion: wood slats south of the column row, white north.
    for x0, x1 in ((CX0, PX0 - T), (PX1 + T, CX1)):
        W(box(x0, -CY, CC, x1, COLY, CC + T, TEX_WOOD))
        W(box(x0, COLY, CC, x1, CY, CC + T, TEX_CWHITE))
    # Bulkheads where the ceiling steps up into the pavilion.
    W(box(PX0 - T, -CY, CC, PX0, CY, PZ, TEX_WWHITE))
    W(box(PX1, -CY, CC, PX1 + T, CY, PZ, TEX_WWHITE))
    # Column row: white-and-blue columns every 30 ft; in the pavilion they run white to the ceiling.
    vmf_lib.FACEUV[TEX_COL] = col_uv
    for x in range(CX0 + 360, CX1, 360):
        if MX - 24 < x < PX1 + 24:
            continue
        W(box(x - 15, COLY - 15, LZ, x + 15, COLY + 15, CC, TEX_COL))
        if not PX0 < x < PX1:
            E(ent("prop_static", (x, COLY, LZ), model="models/pennmodern/colboard.mdl", angles="0 90 0",
                  disableshadows="1"))
        if PX0 < x < PX1:
            W(box(x - 15, COLY - 15, CC, x + 15, COLY + 15, PZ, TEX_WWHITE))
    # Street-level mezzanine at the east end of the pavilion (33rd Street entrance, sealed until area 6),
    # reached by the escalator; glass rail on its open edge except over the escalator.
    W(box(MX, -CY, -18, PX1, CY, 0, TEX_GRANITE))
    for ya, yb in ((-CY, EY0), (EY1, CY)):
        [W(b) for b in glass_rail(MX, ya, 0, MX + 2, yb, 42)]
    W(yprism([(MX - 672, LZ), (MX, LZ), (MX, 0)], EY0, EY1, "tools/toolsplayerclip"))
    E(ent("prop_static", (MX - 336, (EY0 + EY1) // 2, 0), model="models/pennmodern/escalator.mdl",
          angles="0 %d 0" % esc_yaw(1), solid="0", disableshadows="1"))
    # Shops along the north wall of the pavilion and a wayfinding band hung across it.
    W(box(PX0, CY - 4, LZ, MX, CY, LZ + 14 * FT, TEX_SHOP))
    vmf_lib.FACEUV[TEX_SIGN] = sign_uv
    W(box(PX0 + 300, -CY, PZ - 120, PX0 + 304, -CY + 480, PZ - 60, TEX_SIGN))
    # Ticket machines in banks of four on the south wall, screens facing into the concourse.
    for xb in (CX0 + 600, CX0 + 2400, PX0 + 120):
        for k in range(4):
            E(ent("prop_static", (xb + k * 40, -CY + 20, LZ), model="models/pennmodern/tvm.mdl", angles="0 270 0",
                  disableshadows="1"))
    # Lights: a row down each ceiling, cool fill under the light box.
    for x in range(CX0 + 180, CX1, 360):
        if PX0 < x < PX1:
            continue
        for y in (-170, 200):
            E(ent("light", (x, y, CC - 24), _light="235 240 250 40"))
    for x in (PX0 + 300, PX0 + 700, MX - 100):
        for y in (-180, 180):
            E(ent("light", (x, y, PZ - 80), _light="200 225 255 120"))
    for x in (1200, 1700):
        E(ent("light", (x, 0, LZ + CH - 20), _light="235 240 250 50"))
    E(ent("light", ((MX + PX1) // 2, 0, 100), _light="235 240 250 50"))
    E(ent("env_cubemap", (3000, 0, LZ + 100)))
    E(ent("env_cubemap", (4700, 0, LZ + 100)))


def amboard_uv(x0, top, s=480 / 1024):
    # Board face looks -y (seen from the hall looking north, its right is +x).
    def uv(n):
        if n[1] > -0.5:
            return vmf_lib.axes_for(n, 0.25)
        return "[1 0 0 %g] %g" % (-x0 / s, s), "[0 0 -1 %g] %g" % (top / s, s)
    return uv


def amtrak(W, E):
    top = RZ + T
    py0 = -CY - T                          # passage from the LIRR south wall to the hall's north wall
    # Stair passage: 10 risers of 12 u on 16 u treads from the LIRR floor up to AZ, then a landing.
    W(box(SX0 - T, AY1, LZ - T, SX0, py0, -56, TEX_WWHITE))
    W(box(SX1, AY1, LZ - T, SX1 + T, py0, -56, TEX_WWHITE))
    W(box(SX0, AY1, -120, SX1, py0, -56, TEX_CWHITE))
    for i in range(10):
        W(box(SX0, py0 - 16 * (i + 1), LZ - T, SX1, py0 - 16 * i, LZ + 12 * (i + 1), TEX_GRANITE))
    W(box(SX0, AY1 - T, LZ - T, SX1, py0 - 160, AZ, TEX_TERRAZZO))
    # Hall shell: walls to the raised roof; the north wall is open over the stair landing.
    W(box(AX0 - T, AY0 - T, AZ - T, AX0, AY1 + T, top, TEX_WWHITE))
    W(box(AX1, AY0 - T, AZ - T, AX1 + T, OY0, top, TEX_WWHITE))     # east wall, open into NJ Transit (njt())
    W(box(AX1, OY1, AZ - T, AX1 + T, AY1 + T, top, TEX_WWHITE))
    W(box(AX0, AY0 - T, AZ - T, AX1, AY0, top, TEX_WWHITE))
    W(box(AX0, AY1, AZ - T, SX0, AY1 + T, top, TEX_WWHITE))
    W(box(SX1, AY1, AZ - T, AX1, AY1 + T, top, TEX_WWHITE))
    W(box(SX0, AY1, -120, SX1, AY1 + T, top, TEX_WWHITE))
    # Floor with the escalator well cut out.
    wy0, wy1 = EYC - 72, EYC + 72
    W(box(AX0, AY0, AZ - T, EX0, AY1, AZ, TEX_TERRAZZO))
    W(box(EX1, AY0, AZ - T, AX1, AY1, AZ, TEX_TERRAZZO))
    W(box(EX0, AY0, AZ - T, EX1, wy0, AZ, TEX_TERRAZZO))
    W(box(EX0, wy1, AZ - T, EX1, AY1, AZ, TEX_TERRAZZO))
    # Louvred 14 ft ceiling round the raised centre, which steps up 4 ft over the atrium.
    for x0, y0, x1, y1 in ((AX0, AY0, RX0, AY1), (RX1, AY0, AX1, AY1), (RX0, AY0, RX1, RY0), (RX0, RY1, RX1, AY1)):
        W(box(x0, y0, AC, x1, y1, top, TEX_CAM))
    W(box(RX0, RY0, RZ, RX1, RY1, top, TEX_CWHITE))
    # Escalator down to the island platform 30 ft below (platforms()).
    lz = AZ - 30 * FT
    W(yprism([(EX0, lz), (EX1, lz), (EX1, AZ)], EYC - 63, EYC + 63, "tools/toolsplayerclip"))
    E(ent("prop_static", ((EX0 + EX1) // 2, EYC, AZ), model="models/pennmodern/escalator.mdl",
          angles="0 %d 0" % esc_yaw(1), solid="0", disableshadows="1"))
    # Glass rail round the well, open at the top (east) end of the escalator.
    for x0, x1, ya, yb in ((EX0, EX1, wy0 - 2, wy0), (EX0, EX1, wy1, wy1 + 2), (EX0 - 2, EX0, wy0 - 2, wy1 + 2)):
        [W(b) for b in glass_rail(x0, ya, AZ, x1, yb, AZ + 42)]
    # Blue columns with light halos (amcol.mdl) on a 30 ft grid north and south of the atrium.
    for x in range(AX0 + 360, AX1, 360):
        for y in (AY1 - 360, AY0 + 360):
            if not (x < WRX + 40 and y < WRY):
                E(ent("prop_static", (x, y, AZ), model="models/pennmodern/amcol.mdl", angles="0 0 0"))
    # Departures board on the north wall, east of the stair.
    bx = 3360
    vmf_lib.FACEUV[TEX_AMBOARD] = amboard_uv(bx, AZ + 160)
    W(box(bx, AY1 - 8, AZ + 40, bx + 480, AY1, AZ + 160, TEX_AMBOARD))
    # Ticket counters along the west wall: lit back office, counter, glass screen above it.
    W(box(AX0, -1900, AZ, AX0 + 4, -1100, AC, TEX_SHOP))
    W(box(AX0 + 60, -1900, AZ, AX0 + 96, -1100, AZ + 42, TEX_TRIM))
    W(box(AX0 + 60, -1900, AZ + 42, AX0 + 62, -1100, AZ + 96, TEX_GLASS))
    # Shops along the south wall east of the waiting room.
    W(box(WRX + 120, AY0, AZ, AX1, AY0 + 4, AZ + 12 * FT, TEX_SHOP))
    # Ticketed waiting room: glazed walls to the ceiling with a 10 ft door, rows of black seats.
    W(box(WRX, AY0, AZ, WRX + 4, WRY, AC, TEX_GLASS))
    W(box(AX0, WRY, AZ, 2400, WRY + 4, AC, TEX_GLASS))
    W(box(2520, WRY, AZ, WRX + 4, WRY + 4, AC, TEX_GLASS))
    for y in (-2120, -2260, -2400):
        for x in (2150, 2350, 2560):
            E(ent("prop_static", (x, y, AZ), model="models/pennmodern/seats.mdl", angles="0 90 0"))
    # Lights: a grid under the ceiling, brighter in the atrium.
    for x in range(AX0 + 180, AX1, 360):
        for y in range(AY1 - 180, AY0, -360):
            atrium = RX0 < x < RX1 and RY0 < y < RY1
            E(ent("light", (x, y, (RZ if atrium else AC) - 20), _light="250 245 235 %d" % (70 if atrium else 45)))
    E(ent("light", ((SX0 + SX1) // 2, py0 - 100, -150), _light="240 240 235 30"))
    E(ent("env_cubemap", (3000, -1300, AZ + 100)))
    E(ent("env_cubemap", (4200, -1800, AZ + 100)))


def platforms(W, E):
    ty0, ty1 = QY0 - TW, QY1 + TW          # trackway edges
    bed = RAIL - 12                         # ballast top, rails 12 u tall on it
    # Shell: side walls and tunnel-black end walls from below the ballast to the concourse floors.
    W(box(QX0 - T, ty0 - T, bed - T, QX1 + T, ty0, QC, TEX_TUNNEL))
    W(box(QX0 - T, ty1, bed - T, QX1 + T, ty1 + T, QC, TEX_TUNNEL))
    # Tunnels (moving trains, 2026-12-13): each trackway runs TUN on past the platform ends into an
    # unlit tunnel, low ceiling, a solid wall between the two tracks, black far ends.
    for xa, xb, far in ((QX0 - TUN, QX0, QX0 - TUN - T), (QX1, QX1 + TUN, QX1 + TUN)):
        W(box(xa, ty0 - T, bed - T, xb, ty1 + T, bed, TEX_BALLAST))
        W(box(xa, ty0 - T, TZ, xb, ty1 + T, TZ + T, TEX_TUNNEL))
        W(box(xa, ty0 - T, bed, xb, ty0, TZ, TEX_TUNNEL))
        W(box(xa, ty1, bed, xb, ty1 + T, TZ, TEX_TUNNEL))
        W(box(xa, QY0, bed, xb, QY1, TZ, TEX_TUNNEL))
        W(box(far, ty0 - T, bed - T, far + T, ty1 + T, TZ + T, "tools/toolsblack"))
    W(box(QX0 - T, ty0, TZ, QX0, ty1, QC, TEX_TUNNEL))
    W(box(QX1, ty0, TZ, QX1 + T, ty1, QC, TEX_TUNNEL))
    W(box(QX0, ty0, bed - T, QX1, ty1, bed, TEX_BALLAST))
    # Ceiling slab under the Amtrak and NJ Transit floors, open over the escalator well and the stair.
    cz = QC - 16
    wy0, wy1 = EYC - 72, EYC + 72
    holes = ((EX0, EX1, wy0, wy1), (JX0, JX1, JY0, JY1))
    xs = [QX0, EX0, EX1, JX0, JX1, QX1]
    for xa, xb in zip(xs, xs[1:]):
        hole = next((h for h in holes if h[0] == xa), None)
        if not hole:
            W(box(xa, ty0, cz, xb, ty1, QC, TEX_QCEIL))
        else:
            W(box(xa, ty0, cz, xb, hole[2], QC, TEX_QCEIL))
            W(box(xa, hole[3], cz, xb, ty1, QC, TEX_QCEIL))
    # Island platform: concrete deck with a yellow tactile strip along both edges.
    W(box(QX0, QY0 + 24, bed, QX1, QY1 - 24, QZ, TEX_QFLOOR))
    W(box(QX0, QY0, bed, QX1, QY0 + 24, QZ, TEX_QEDGE))
    W(box(QX0, QY1 - 24, bed, QX1, QY1, QZ, TEX_QEDGE))
    # Rails: two per track, 56.5 in gauge (cited), on the ballast.
    for yc in ((ty0 + QY0) // 2, (QY1 + ty1) // 2):
        for d in (-29, 26):
            W(box(QX0 - TUN, yc + d, bed, QX1 + TUN, yc + d + 3, RAIL, TEX_TRIM))
    # NJ Transit stair: 30 risers of 12 u on 16 u treads, climbing east to the concourse floor.
    for i in range(30):
        W(box(JX0 + 16 * i, JY0, QZ, JX0 + 16 * (i + 1), JY1, QZ + 12 * (i + 1), TEX_GRANITE))
    W(box(JX0 - 2, JY0 - 4, QZ, JX1, JY0, AZ, TEX_GLASS))
    W(box(JX0 - 2, JY1, QZ, JX1, JY1 + 4, AZ, TEX_GLASS))
    # Square columns down the middle of the platform every 30 ft, clear of the escalator and stair.
    for x in range(QX0 + 180, QX1, 360):
        if not (EX0 - 120 < x < EX1 + 60 or JX0 - 120 < x < JX1 + 60):
            W(box(x - 16, EYC - 16, QZ, x + 16, EYC + 16, cz, TEX_QCOL))
    # Trains: trains() (they move; the four static coaches of session 12 are gone).
    # Lights: a dim fluorescent row over the platform, a few over each track.
    for x in range(QX0 + 120, QX1, 240):
        E(ent("light", (x, EYC + 100, cz - 24), _light="245 240 220 28"))
    for x in range(QX0 + 480, QX1, 960):
        for y in ((ty0 + QY0) // 2, (QY1 + ty1) // 2):
            E(ent("light", (x, y, cz - 24), _light="240 225 190 20"))
    E(ent("env_cubemap", (3000, EYC, QZ + 80)))
    E(ent("env_cubemap", (6000, EYC, QZ + 80)))


def band_uv(x0, x1, top, su, sv, north):
    # A band mapped once: on the north wall (normal -y) its left edge is x0, on the south wall
    # (normal +y, seen looking -y) its left edge is x1. Other faces get the default axes.
    def uv(n):
        if north and n[1] < -0.5:
            return "[1 0 0 %g] %g" % (-x0 / su, su), "[0 0 -1 %g] %g" % (top / sv, sv)
        if not north and n[1] > 0.5:
            return "[-1 0 0 %g] %g" % (x1 / su, su), "[0 0 -1 %g] %g" % (top / sv, sv)
        return vmf_lib.axes_for(n, 0.25)
    return uv


def njt(W, E):
    top = VZ + T
    # Lintel over the 20 ft opening in the Amtrak hall's east wall (the wall itself is split in amtrak()).
    W(box(AX1, OY0, AZ + 12 * FT, AX1 + T, OY1, RZ + T, TEX_NJWALL))
    W(box(AX1, OY0, AZ - T, AX1 + T, OY1, AZ, TEX_NJFLOOR))
    # Shell: floor, end and side walls to the vault crown, side ceilings, vault ceiling.
    W(box(NX0, NY0, AZ - T, JX0, NY1, AZ, TEX_NJFLOOR))
    W(box(JX1, NY0, AZ - T, NX1, NY1, AZ, TEX_NJFLOOR))
    W(box(JX0, NY0, AZ - T, JX1, JY0, AZ, TEX_NJFLOOR))
    W(box(JX0, JY1, AZ - T, JX1, NY1, AZ, TEX_NJFLOOR))
    # Glass rail round the stair down to the platform, open at its top (east) end.
    for x0, x1, ya, yb in ((JX0, JX1, JY0 - 2, JY0), (JX0, JX1, JY1, JY1 + 2), (JX0 - 2, JX0, JY0 - 2, JY1 + 2)):
        [W(b) for b in glass_rail(x0, ya, AZ, x1, yb, AZ + 42)]
    W(box(AX1, NY0 - T, AZ - T, NX1 + T, NY0, top, TEX_NJWALL))
    W(box(AX1, NY1, AZ - T, NX1 + T, NY1 + T, top, TEX_NJWALL))
    W(box(NX1, NY0, AZ - T, NX1 + T, NY1, top, TEX_NJWALL))
    W(box(NX0, NY0, NC, NX1, VY0, top, TEX_CWHITE))
    W(box(NX0, VY1, NC, NX1, NY1, top, TEX_CWHITE))
    W(box(NX0, VY0, VZ, NX1, VY1, top, TEX_CWHITE))
    # North wall: track gates (gold-framed doors, TRACK signs, screens) as one band.
    vmf_lib.FACEUV[TEX_GATES] = band_uv(NX0, NX1, AZ + 150, 2400 / 2048, 150 / 128, True)
    W(box(NX0, NY1 - 4, AZ, NX1, NY1, AZ + 150, TEX_GATES))
    # South wall: NJ Transit ticket windows, a counter and glass.
    tx0, tx1 = NX0 + 240, NX0 + 1200
    vmf_lib.FACEUV[TEX_NJTIX] = band_uv(tx0, tx1, AZ + 120, 960 / 1024, 120 / 128, False)
    W(box(tx0, NY0, AZ, tx1, NY0 + 4, AZ + 120, TEX_NJTIX))
    W(box(tx0, NY0 + 4, AZ, tx1, NY0 + 30, AZ + 40, TEX_NJWALL))
    W(box(tx0, NY0 + 28, AZ + 40, tx1, NY0 + 30, AZ + 90, TEX_GLASS))
    W(box(tx1 + 120, NY0, AZ, NX1, NY0 + 4, AZ + 12 * FT, TEX_SHOP))
    # White arched trusses every 10 ft under the vault, flared columns at its edges every 40 ft.
    for x in range(NX0 + 60, NX1, 120):
        E(ent("prop_static", (x, (VY0 + VY1) // 2, NC), model="models/pennmodern/njtruss.mdl", angles="0 90 0",
              solid="0", disableshadows="1"))
    for x in range(NX0 + 480, NX1, 480):
        for y in (VY0, VY1):
            E(ent("prop_static", (x, y, AZ), model="models/pennmodern/njcol.mdl", angles="0 0 0"))
    # Lights: a row under each side ceiling, brighter under the vault.
    for x in range(NX0 + 180, NX1, 360):
        for y in (NY0 + 120, NY1 - 120):
            E(ent("light", (x, y, NC - 20), _light="250 245 235 40"))
        E(ent("light", (x, (VY0 + VY1) // 2, VZ - 40), _light="245 248 255 70"))
    E(ent("env_cubemap", (NX0 + 600, -1440, AZ + 100)))
    E(ent("env_cubemap", (NX1 - 600, -1440, AZ + 100)))


def board_uv(x0, s=0.3515625):
    # Read left to right from the hall: a face with normal +y is seen looking -y, so its right is -x.
    # Shift puts the board's left edge on the texture's left edge. Built per face, so the end faces
    # (x normals) just get a sliver of it.
    def uv(n):
        sx = -1 if n[1] > 0 else 1
        left = x0 if sx > 0 else -(x0 + 360)
        return "[%d 0 0 %g] %g" % (sx, -left / s, s), "[0 0 -1 0] %g" % s
    return uv


def side_halls(W, E):
    # Under each balcony: piers every 25 ft along the edge, the balcony slab, a glass rail,
    # storefront back wall; above it the wall band runs up to the truss springing.
    for sgn in (-1, 1):
        edge = sgn * (HY - SIDE)
        y0, y1 = sorted((edge, sgn * HY))
        for k in range(-3, 4):
            x = k * 25 * FT
            W(box(x - 18, edge - 18, 0, x + 18, edge + 18, BALC, TEX_TRIM))
        # Balcony slab with an opening at the west end for the stair (band in front of the upper wall).
        sa_, sb_ = sorted((sgn * (HY - 8 * FT - STW), sgn * (HY - 8 * FT)))
        n = (BALC + 18) // 12
        ox = -HX + LAND + STL                # east end of the opening, over the stair foot
        lx = ox - (n - 1) * 16               # east edge of the top landing
        W(box(ox, y0, BALC, HX, y1, BALC + 18, TEX_TRIM))
        for ya, yb in ((y0, sa_), (sb_, y1)):
            if yb > ya:
                W(box(-HX, ya, BALC, ox, yb, BALC + 18, TEX_TRIM))
        W(box(-HX, sa_, BALC, lx, sb_, BALC + 18, TEX_TRIM))   # top landing against the west wall
        ra, rb = sorted((edge, edge - sgn * 2))
        [W(b) for b in glass_rail(-HX, ra, BALC + 18, HX, rb, BALC + 18 + 42)]
        # Stair up to the balcony: the foot faces east into the open hall and it climbs west to a landing
        # at the west wall, where you step sideways onto the balcony. A stair foot never lands in a wall.
        # Glass rail on the hall side of the flight (open at the landing) and across the east end.
        for i in range(n - 1):
            W(box(ox - (i + 1) * 16, sa_, 0, ox - i * 16, sb_, (i + 1) * 12, TEX_TRIM))
        ga, gb = (sa_ - 2, sa_) if sgn > 0 else (sb_, sb_ + 2)
        rails = glass_rail(lx, ga, BALC + 18, ox, gb, BALC + 18 + 42)
        rails += glass_rail(ox, sa_, BALC + 18, ox + 2, sb_, BALC + 18 + 42)
        [W(b) for b in rails]
        # Over the balcony: a lit, glazed upper floor (shop and office fronts), then the wall band
        # up to the truss springing, both set back 8 ft.
        wa, wb = sorted((sgn * (HY - 8 * FT), sgn * HY))
        up = BALC + 18 + 14 * FT
        W(box(-HX, wa, BALC + 18, HX, wb, up, TEX_SHOP))
        W(box(-HX, wa, up, HX, wb, SPRING, TEX_WALL))
        # Lit shop fronts on the back wall under the balcony, between the end walls.
        sa, sb = sorted((sgn * (HY - 4), sgn * HY))
        W(box(-HX, sa, 0, HX, sb, BALC, TEX_SHOP))
        # LED boards hung in front of the wall band, 30 x 15 ft.
        ba, bb = sorted((sgn * (HY - 8 * FT - 8), sgn * (HY - 8 * FT)))
        for x0, tex in ((-720, BOARDS[0]), (360, BOARDS[1])):
            vmf_lib.FACEUV[tex] = board_uv(x0)
            W(box(x0, ba, 360, x0 + 360, bb, 540, tex))
        # Warm downlights under the balcony, one per bay between the piers.
        for k in range(-3, 3):
            E(ent("light", (k * 25 * FT + 150, sgn * (HY - SIDE // 2), BALC - 16), _light="255 214 160 45"))
        E(ent("light", (0, sgn * (HY - 4 * FT), BALC + 8 * FT), _light="255 240 215 80"))


def pylon_uv(n, s=0.140625):
    # One 256 texel screen per 36 u face, read left to right, top edge at 8 ft + 36 u.
    if abs(n[1]) > 0.5:
        u = "[%d 0 0 0] %g" % (-1 if n[1] > 0 else 1, s)
    else:
        u = "[0 %d 0 0] %g" % (1 if n[0] > 0 else -1, s)
    return u, "[0 0 -1 %g] %g" % ((8 * FT + 36) / s, s)


def pylons(W):
    # Freestanding black departure pylons at the well ends (the 11/12 track signs), lit screen band on top.
    # x - 18 on a multiple of 36 so pylon_uv starts the screen texture on the face's left edge.
    vmf_lib.FACEUV[TEX_PYLON] = pylon_uv
    for x in (-450, 450):
        for y in (-20 * FT, 20 * FT):
            W(box(x - 18, y - 9, 0, x + 18, y + 9, 8 * FT, TEX_TRIM))
            W(box(x - 18, y - 10, 8 * FT, x + 18, y + 10, 8 * FT + 36, TEX_PYLON))
            W(box(x - 18, y - 9, 8 * FT + 36, x + 18, y + 9, 8 * FT + 42, TEX_TRIM))


def esc_yaw(climb):
    """Yaw for escalator.mdl climbing toward +x (climb 1) or -x (climb -1). studiomdl turns SMD +x
    (the climb) into model +y, and yaw t sends model +y to world (-sin t, cos t): so yaw 270 climbs +x
    with SMD axes = world axes, yaw 90 climbs -x mirrored. Checked on the compiled VVD by
    `mw.py source-align` (modwright), which tools/compile.sh runs before vbsp."""
    return 270 if climb > 0 else 90


def props(E):
    # Escalators: the south well climbs +x, the north -x (matching lower()'s clip ramps).
    for (y0, y1), climb in zip(WELLS, (1, -1)):
        E(ent("prop_static", (0, (y0 + y1) // 2, 0), model="models/pennmodern/escalator.mdl",
              angles="0 %d 0" % esc_yaw(climb), solid="0", disableshadows="1"))
    # studiomdl turns SMD +x to the prop's +y: yaw 90 puts the trusses across the hall (N-S).
    for x in TRUSS_X:
        E(ent("prop_static", (x, 0, SPRING), model="models/pennmodern/truss.mdl", angles="0 90 0", solid="0",
              disableshadows="1"))
    E(ent("prop_static", (0, 0, SPRING), model="models/pennmodern/purlins.mdl", angles="0 90 0", solid="0",
          disableshadows="1"))
    E(ent("prop_static", (0, 0, SPRING), model="models/pennmodern/skylight.mdl", angles="0 90 0", solid="0",
          disableshadows="1"))
    E(ent("prop_static", (0, 0, H - 4 * FT), model="models/pennmodern/clock.mdl", angles="0 0 0",
          solid="6"))


ESC_V = 90                                # escalator push, horizontal u/s (~100 u/s along the 28 degree slope)
WALK_V = 100                              # moving walkway belt speed, u/s
WKX0, WKX1 = 1000, 1880                   # moving walkways in the passage under Eighth Avenue (73 ft)
TEX_BELT_E, TEX_BELT_W = "pennmodern/walkbelt_e", "pennmodern/walkbelt_w"


def movers(W, E):
    """Session 13: moving escalators and walkways. Every escalator.mdl holds two escalators; its SMD -y
    lane runs up (tread_up scrolls toward the top) and its +y lane down. Over each lane of the playerclip
    wedge a trigger_push adds a horizontal base velocity toward that lane's exit; ground movement keeps
    the player on the slope. A push with an upward component would lift the player off the ground every
    tick (CTriggerPush ungrounds on vecPush.z > 0), so the push is level. Lanes: (x0, x1, z bottom,
    z top, y centre, climb sign: +1 climbs toward +x)."""
    lanes = [(-WX, WX, LZ, 0, sum(WELLS[0]) // 2, 1), (-WX, WX, LZ, 0, sum(WELLS[1]) // 2, -1),
             (MX - 672, MX, LZ, 0, (EY0 + EY1) // 2, 1), (EX0, EX1, AZ - 30 * FT, AZ, EYC, 1)]
    for x0, x1, zb, zt, yc, climb in lanes:
        # esc_yaw(1) keeps SMD axes = world axes, so the up lane is at y < yc; esc_yaw(-1) mirrors it.
        up = (yc - 64, yc) if climb > 0 else (yc, yc + 64)
        dn = (yc, yc + 64) if climb > 0 else (yc - 64, yc)
        for (ya, yb), d in ((up, climb), (dn, -climb)):
            E(ent("trigger_push", solids=box(x0, ya, zb, x1, yb, zt + 80, "tools/toolstrigger"),
                  pushdir="0 %d 0" % (0 if d > 0 else 180), speed=str(ESC_V), spawnflags="1", StartDisabled="0"))
    # Moving walkways: two func_conveyor belts, eastbound on the south side (keep right), westbound on
    # the north, each 4 ft wide and 4 u proud of the floor, with dark side rails; open floor between them
    # and along both walls so the walk to the LIRR still goes down the middle.
    for (ya, yb), d, tex in (((-92, -44), 0, TEX_BELT_E), ((44, 92), 180, TEX_BELT_W)):
        E(ent("func_conveyor", solids=box(WKX0, ya, LZ, WKX1, yb, LZ + 4, tex), movedir="0 %d 0" % d,
              speed=str(WALK_V), spawnflags="0", _minlight="0"))
        for ra, rb in ((ya - 8, ya), (yb, yb + 8)):
            W(box(WKX0, ra, LZ, WKX1, rb, LZ + 34, TEX_TRIM))
            W(box(WKX0 - 4, ra - 2, LZ + 34, WKX1 + 4, rb + 2, LZ + 40, "pennmodern/trim_dark"))
    vmf_lib.SCALE.update({TEX_BELT_E: 0.25, TEX_BELT_W: 0.25})


TUN = 4000                                # tunnel beyond each platform end (holds a hidden 3-car train)
TZ = RAIL + 240                           # tunnel ceiling
HIDE = 2200                               # train centre this far into a tunnel is out of sight (S and H)
CARS = (-1032, 0, 1032)                   # car centres along a train (pmcar.mdl, 85 ft + coupler)
CL, CWD, FLOOR, ROOF = 504, 60, 48, 164   # inside of a car: half length, half width, floor, ceiling (over rail)
DOORX, DOORW, DOORTOP = (-410, 410), 30, 132   # pm_models.py DOORS / DOOR_W / DOOR_Z
GANGW, GANGTOP = 22, 140                  # gangway between cars (pm_models.py GANG_Y / GANG_Z)
SEATX = range(-288, 289, 64)              # seat rows in the middle span, clear of the door vestibules
TEX_SEAT, TEX_SEATBACK = "pennmodern/column_blue", "pennmodern/trim_dark"
TEX_CWALL, TEX_CFLOOR, TEX_CCEIL, TEX_CDOOR = ("pennmodern/car_wall", "pennmodern/car_floor",
                                               "pennmodern/car_ceil", "pennmodern/car_door")


def box6(b, tex, faces):
    """Box b with one material per face: faces {normal: material}, the rest tex."""
    x0, y0, z0, x1, y1, z1 = b
    pts = {(1, 0, 0): [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1)], (-1, 0, 0): [(x0, y1, z0), (x0, y0, z0), (x0, y0, z1)],
           (0, 1, 0): [(x1, y1, z0), (x0, y1, z0), (x0, y1, z1)], (0, -1, 0): [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1)],
           (0, 0, 1): [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1)], (0, 0, -1): [(x0, y1, z0), (x1, y1, z0), (x1, y0, z0)]}
    s = "".join(vmf_lib.side(p, n, faces.get(n, tex)) for n, p in pts.items())
    return "solid\n{\n\t\"id\" \"%d\"\n%s}\n" % (nid(), s)


def car_uv(top, height):
    # Wall and door textures (256 px tall) mapped once from top down to top - height.
    sv = height / 256

    def uv(n):
        u = "[0 1 0 0] 0.25" if abs(n[0]) > 0.5 else "[1 0 0 0] 0.25"
        return (u, "[0 0 -1 %g] %g" % (top / sv, sv)) if abs(n[2]) < 0.5 else vmf_lib.axes_for(n, 0.25)
    return uv


def trains(W, E):
    """Moving trains (2026-12-13, decisions/2026-12-13-moving-trains.md). Two trains of three coaches per
    track: north track eastbound, south track westbound. Each train is one func_tracktrain (floor, walls,
    roof and end walls of every car as brushes, unlit inside, nodraw outside) wearing parented
    pmcar.mdl skins, with two sliding doors per car on the platform side (two func_door leaves each,
    parented, sliding into a pocket between the inside wall and the skin). Path per track:
    S (hidden in the entry tunnel, teleport flag) -> P (platform stop) -> H (hidden in the exit tunnel)
    -> S. tools/lua/pm_trains_sv.lua drives speeds, doors, dwell and the passenger hand-over."""
    vmf_lib.FACEUV[TEX_CWALL] = car_uv(RAIL + ROOF, ROOF - FLOOR)
    vmf_lib.FACEUV[TEX_CDOOR] = car_uv(RAIL + DOORTOP, DOORTOP - FLOOR)
    pmid = (QX0 + QX1) // 2
    nd = "tools/toolsnodraw"
    for track, yc, yaw in (("n", (QY1 + QY1 + TW) // 2, 0), ("s", (QY0 - TW + QY0) // 2, 180)):
        d = 1 if yaw == 0 else -1
        sx, hx = (QX0 - HIDE, QX1 + HIDE) if d > 0 else (QX1 + HIDE, QX0 - HIDE)
        pre = "pmt_" + track
        E(ent("path_track", (sx, yc, RAIL), targetname=pre + "_S", target=pre + "_P", spawnflags="16"))
        E(ent("path_track", (pmid, yc, RAIL), targetname=pre + "_P", target=pre + "_H"))
        E(ent("path_track", (hx, yc, RAIL), targetname=pre + "_H", target=pre + "_S"))
        # Train 2 starts just short of H: a train that starts ON H drives back along the path to S
        # instead of taking the teleport (found in the first train test).
        E(ent("path_track", (hx - d * 64, yc, RAIL), targetname=pre + "_H0", target=pre + "_H"))
        for k, cx in ((1, sx), (2, hx - d * 64)):   # train 1 waits at S, train 2 starts at H and wraps round
            name = "%s%d" % (pre, k)

            def wb(x0, y0, z0, x1, y1, z1):   # car frame (facing +x, doors on -y) to world
                xs, ys = sorted((cx + d * x0, cx + d * x1)), sorted((yc + d * y0, yc + d * y1))
                return xs[0], ys[0], RAIL + z0, xs[1], ys[1], RAIL + z1
            sol = [box(cx - 8, yc - 8, RAIL - 8, cx + 8, yc + 8, RAIL + 8, "tools/toolsorigin")]

            def inner(b, n, tex):   # nodraw box whose face toward the inside (car-frame normal n) is tex
                return box6(wb(*b), nd, {(d * n[0], d * n[1], n[2]): tex})
            for c in CARS:
                x0, x1 = c - CL, c + CL
                sol.append(inner((x0, -CWD, 22, x1, CWD, FLOOR), (0, 0, 1), TEX_CFLOOR))
                sol.append(inner((x0, -CWD, ROOF, x1, CWD, ROOF + 6), (0, 0, -1), TEX_CCEIL))
                sol.append(inner((x0, CWD - 4, FLOOR, x1, CWD, ROOF), (0, -1, 0), TEX_CWALL))
                for xa, xb, nx, end in ((x0 - 4, x0, 1, c == CARS[0]), (x1, x1 + 4, -1, c == CARS[-1])):
                    if end:   # train ends stay closed
                        sol.append(inner((xa, -CWD, FLOOR, xb, CWD, ROOF), (nx, 0, 0), TEX_CWALL))
                        continue
                    for yb in ((-CWD, -GANGW), (GANGW, CWD)):   # end wall either side of the gangway
                        sol.append(inner((xa, yb[0], FLOOR, xb, yb[1], ROOF), (nx, 0, 0), TEX_CWALL))
                    sol.append(inner((xa, -GANGW, GANGTOP, xb, GANGW, ROOF), (nx, 0, 0), TEX_CWALL))
                if c != CARS[-1]:   # gangway to the next car: floor, two side walls, roof
                    g0, g1 = x1 + 4, c + 1032 - CL - 4
                    sol.append(inner((g0, -GANGW, 22, g1, GANGW, FLOOR), (0, 0, 1), TEX_CFLOOR))
                    sol.append(inner((g0, -GANGW, GANGTOP, g1, GANGW, GANGTOP + 6), (0, 0, -1), TEX_CCEIL))
                    for yb, ny in (((-GANGW - 4, -GANGW), 1), ((GANGW, GANGW + 4), -1)):
                        sol.append(inner((g0, yb[0], FLOOR, g1, yb[1], GANGTOP), (0, ny, 0), TEX_SEATBACK))
                for rx in SEATX:   # 2 + 2 seats, facing pairs: cushion and a back on alternate sides
                    bx = rx + (14 if (rx // 64) % 2 == 0 else -18)
                    for ya, yb in ((-CWD + 4, -GANGW), (GANGW, CWD - 4)):
                        sol.append(box(*wb(c + rx - 16, ya, FLOOR, c + rx + 16, yb, FLOOR + 18), TEX_SEAT))
                        sol.append(box(*wb(c + bx, ya, FLOOR + 18, c + bx + 4, yb, FLOOR + 46), TEX_SEATBACK))
                xs = [x0] + [c + o + s * DOORW for o in DOORX for s in (-1, 1)] + [x1]
                for i in range(0, len(xs) - 1, 2):   # door-side wall between and beside the openings
                    sol.append(inner((xs[i], -CWD, FLOOR, xs[i + 1], -CWD + 4, ROOF), (0, 1, 0), TEX_CWALL))
                for o in DOORX:
                    dc = c + o
                    sol.append(inner((dc - DOORW, -CWD, DOORTOP, dc + DOORW, -CWD + 4, ROOF), (0, 1, 0), TEX_CWALL))
                    for s in (-1, 1):   # leaves meet at dc, slide outward 28 u into the pocket
                        lb = wb(min(dc, dc + s * DOORW), -CWD - 2, FLOOR, max(dc, dc + s * DOORW), -CWD, DOORTOP)
                        E(ent("func_door", solids=box(*lb, TEX_CDOOR), targetname=name + "_door",
                              parentname=name, movedir="0 %d 0" % (0 if s * d > 0 else 180), speed="36",
                              lip="2", wait="600", forceclosed="0", dmg="0", spawnflags="4096",
                              noise1="", noise2="", _minlight="0"))
                mdl = {CARS[0]: "pmcab_a", CARS[-1]: "pmcab_b"}.get(c, "pmcar")   # cab fronts at both ends
                E(ent("prop_dynamic", (cx + d * c, yc, RAIL), model="models/pennmodern/%s.mdl" % mdl,
                      angles="0 %d 0" % (90 + yaw), parentname=name, solid="0", disableshadows="1"))
            E(ent("func_tracktrain", solids="".join(sol), targetname=name, target=pre + ("_S" if k == 1 else "_H0"),
                  startspeed="600", speed="0", height="0", wheels="50", bank="0", orientationtype="0",
                  spawnflags=str(1 | 2 | 16 | 512), dmg="0", volume="0", _minlight="0"))


def build():
    world, ents = [], []
    W, E = world.append, ents.append
    hall(W)
    lower(W)
    side_halls(W, E)
    pylons(W)
    lirr(W, E)
    amtrak(W, E)
    njt(W, E)
    platforms(W, E)
    movers(W, E)
    trains(W, E)
    props(E)
    ents += [
        ent("light_environment", (0, 0, H - 64), angles="-60 30 0", pitch="-60",
            _light="255 240 215 220", _ambient="170 190 220 35"),
        ent("light", (0, 0, SPRING), _light="240 235 225 40"),
        ent("light", (0, 0, LZ + 9 * FT), _light="240 240 235 90"),
        ent("light", (-50 * FT, 0, LZ + 9 * FT), _light="240 240 235 60"),
        ent("light", (50 * FT, 0, LZ + 9 * FT), _light="240 240 235 60"),
        ent("info_player_start", (-HX + 200, 0, 8), angles="0 0 0"),
        ent("env_cubemap", (0, 0, 200)),
        ent("env_cubemap", (0, 0, LZ + 100)),
    ]
    NL = "\n"
    ents.append(ent("env_tonemap_controller", (0, 0, 64), targetname="tonemap"))
    conn = ['"OnMapSpawn" "tonemap,SetAutoExposureMin,0.5,0,-1"',
            '"OnMapSpawn" "tonemap,SetAutoExposureMax,1.2,0,-1"',
            '"OnMapSpawn" "tonemap,SetBloomScale,0.2,0,-1"']
    block = "\tconnections" + NL + "\t{" + NL + "".join("\t\t" + c + NL for c in conn) + "\t}" + NL + "}" + NL
    ents.append(ent("logic_auto", (0, 0, 96), spawnflags="1")[:-2] + block)
    world_s = ('world' + NL + '{' + NL + '\t"id" "%d"' + NL + '\t"mapversion" "1"' + NL + '\t"classname" "worldspawn"' + NL
               + '\t"skyname" "sky_day01_01"' + NL + '%s}' + NL) % (nid(), "".join(world))
    head = ('versioninfo' + NL + '{' + NL + '\t"editorversion" "400"' + NL + '\t"editorbuild" "8000"' + NL + '\t"mapversion" "1"' + NL
            + '\t"formatversion" "100"' + NL + '\t"prefab" "0"' + NL + '}' + NL)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(head + world_s + "".join(ents), encoding="ascii", newline=NL)
    print("wrote", OUT, _id[0], "ids")


if __name__ == "__main__":
    build()
