"""Clamp that holds 1/2" Loc-Line modular hose square to 1.5" (15-series) T-slot rail.

Two parts: a base that bolts to the rail and a cap that closes on the hose. Needs Python 3.11, cadquery 2.8 and
trimesh; run `python loc_line_rail_clamp.py` (or ./build.sh) to write stl/ and step/. Units: mm.
Jaw frame: hose axis = X, split plane = z 0, nozzle end of the hose toward -X.
Rail frame: rail face = z 0, rail along Y, nozzle end toward +Z (away from the rail).
"""
import math, pathlib
import cadquery as cq
import trimesh

HERE = pathlib.Path(__file__).resolve().parent

# ---- 1/2" Loc-Line hose, outside shape of one segment ----
PITCH = 21.94          # segment to segment along a straight hose
# (x from the socket lip, outside radius), from the lip toward the ball end
SEG = [(0, 11.5), (-0.6, 12.25), (-1.27, 12.44), (-3.42, 12.44), (-5, 12.34), (-7, 11.92), (-8.1, 11.53),
       (-16.47, 8.14), (-18.32, 8.14), (-19, 8.68), (-20, 9.33), (-21, 9.84), (-PITCH, 10.19)]
X0 = 8.23              # puts the two necks symmetric about the middle of the jaw

# ---- Jaws ----
RAIL = 38.1            # rail width
JAW_L = 38.1           # jaw length along the hose: one full segment plus the neck on each side of it
FIT_R = 0.10           # radial clearance on the segment (closing the gap below gives the squeeze)
FIT_X = 0.45           # axial slack in front of each socket lip
HALF_GAP = 0.8         # each half stops this far from the split plane
BLK = 23.5             # jaw half width
TOP = 17.5             # cap height above the hose axis
SX, SY = 12.0, 18.0    # M4 screw positions
M4 = 4.5               # screw clearance hole
M4_HEAD = 8.0          # recess for the socket head
SEAT = 5.5             # plastic under the head, measured from the split plane
NUT_AF, NUT_T = 7.3, 3.5   # M4 hex nut slot: across flats, thickness
NUT_Z = 7.0            # plastic between the split plane and the nut

# ---- Rail plate ----
FLANGE = 7.0           # plate thickness: 5/16-18 x 5/8" screws
BOLT = 8.6             # 5/16" clearance
BOLT_Y = 24.0          # bolt holes at +/- this along the rail
PLATE_Y = 32.0         # plate half length
SIDE_GAP = 3.0         # jaw stands this far off the side of the rail
D_X = RAIL / 2 + SIDE_GAP + 19.5   # hose axis from the rail centreline


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def cyl(d, h, at):
    return cq.Workplane("XY").circle(d / 2).extrude(h).translate(at)


def hose_cutter():
    out = None
    for k in (-2, -1, 0, 1, 2):
        pts = [(x + X0 + k * PITCH, r + FIT_R) for x, r in SEG]
        pts[0] = (pts[0][0] + FIT_X, pts[0][1] + 0.6)
        s = cq.Workplane("XY").polyline([(pts[0][0], 0)] + pts + [(pts[-1][0], 0)]).close().revolve(360, (0, 0, 0), (1, 0, 0))
        out = s if out is None else out.union(s)
    return out


def screw_holes(b, z_bot):
    for x in (-SX, SX):
        for y in (-SY, SY):
            b = b.cut(cyl(M4, 30 - z_bot, (x, y, z_bot)))
    return b


def cap():
    c = 30.0                                               # 45 degree shoulders: y + z = c
    b = cq.Workplane("YZ").polyline([(-BLK, HALF_GAP), (BLK, HALF_GAP), (BLK, c - BLK), (c - TOP, TOP), (TOP - c, TOP),
                                     (-BLK, c - BLK)]).close().extrude(JAW_L / 2, both=True)
    b = b.edges("|X and >Z").fillet(2).faces("<X or >X").edges().chamfer(0.5)
    b = screw_holes(b, -16)
    h = M4 / 2
    for x in (-SX, SX):
        for y in (-SY, SY):
            b = b.cut(cyl(M4_HEAD, 20, (x, y, SEAT)))
            # two 0.2 mm bridging steps: the recess prints face down, so the hole closes in from straight bridges
            b = b.cut(box(x - h, x + h, y - 3.3, y + 3.3, SEAT - 0.2, SEAT)).cut(box(x - h, x + h, y - h, y + h, SEAT - 0.4, SEAT))
    return b.cut(hose_cutter())


def to_rail(w):
    """jaw frame -> rail frame: nozzle end points away from the rail, the cap comes off sideways."""
    return w.rotate((0, 0, 0), (0, 1, 0), 90).translate((D_X, 0, JAW_L / 2))


def base():
    inner = -(D_X - RAIL / 2) + 2.0
    j = box(-JAW_L / 2, JAW_L / 2, -BLK, BLK, inner, -HALF_GAP).edges("|X").fillet(2)
    j = screw_holes(j, inner - 1)
    for x in (-SX, SX):
        for s in (-1, 1):                                  # nut slots, open to the sides, flats against the walls
            n = cq.Workplane("XY").polygon(6, NUT_AF / math.cos(math.pi / 6)).extrude(NUT_T).rotate((0, 0, 0), (0, 0, 1), 30)
            y0, y1 = sorted((s * SY, s * 40))
            j = j.cut(n.translate((x, s * SY, -NUT_Z - NUT_T))).cut(box(x - NUT_AF / 2, x + NUT_AF / 2, y0, y1, -NUT_Z - NUT_T, -NUT_Z))
    j = to_rail(j.cut(hose_cutter()))
    e = RAIL / 2 + SIDE_GAP
    b = box(-RAIL / 2, e, -PLATE_Y, PLATE_Y, 0, FLANGE).edges("|Z and <X").fillet(5)
    b = b.union(cq.Workplane("XZ").polyline([(-12, FLANGE - 1), (e, FLANGE - 1), (e, 36)]).close().extrude(7, both=True))
    for s in (-1, 1):
        b = b.cut(cyl(BOLT, 20, (0, s * BOLT_Y, -1)))
    return b.union(j)


if __name__ == "__main__":
    for name, w in {"loc_line_rail_clamp_base": base(), "loc_line_rail_clamp_cap": cap().rotate((0, 0, 0), (1, 0, 0), 180)}.items():
        w = w.translate((0, 0, -w.val().BoundingBox().zmin))
        for d in ("stl", "step"):
            (HERE / d).mkdir(exist_ok=True)
        cq.exporters.export(w, str(HERE / "stl" / f"{name}.stl"), tolerance=0.03, angularTolerance=0.12)
        cq.exporters.export(w, str(HERE / "step" / f"{name}.step"))
        m = trimesh.load(HERE / "stl" / f"{name}.stl")
        print(name, "valid", w.val().isValid(), "solids", len(w.solids().vals()), "watertight", m.is_watertight, "size", m.extents.round(1))
