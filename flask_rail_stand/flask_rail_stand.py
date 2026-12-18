"""Shelf that holds a 1 L Erlenmeyer flask on the front face of a horizontal 1.5" (15-series) T-slot rail.

The rail is against a wall, so the shelf only reaches out from the rail face. A back plate bolts flat to the rail
face with the two rail screws; the cup hangs below it and its raised rim keeps the flask from sliding off.
Needs Python 3.11, cadquery 2.8 and trimesh; run `python flask_rail_stand.py` (or ./build.sh) to write stl/ and step/.
Units: mm. Frame: x along the rail, y out from the rail face (rail face at y = 0), z up, shelf floor underside at z = 0.
"""
import math, pathlib
import cadquery as cq
import trimesh

HERE = pathlib.Path(__file__).resolve().parent

# ---- Flask ----
FLASK_D = 131.0        # base diameter of a 1000 mL Erlenmeyer (Kimble KIMAX and Pyrex are both 131 mm)
SLACK = 3.5            # gap all round the flask base: it drops in loosely

# ---- Cup ----
FLOOR = 3.0            # floor thickness
RIM = 25.0             # rim height above the floor (the flask base is rounded over its bottom ~10 mm)
WALL = 4.0             # rim wall thickness
R_IN = FLASK_D / 2 + SLACK
R_OUT = R_IN + WALL
W = 2 * R_OUT          # overall width along the rail

# ---- Back plate on the rail ----
RAIL = 38.1            # rail face height
PLATE = 7.0            # back plate thickness: same 5/16-18 x 5/8" screws as the Loc-Line clamp
BACK = 6.0             # thinnest wall between the flask pocket and the rail face
CY = BACK + R_IN                   # pocket centre, out from the rail face
RAIL_Z = FLOOR + RIM               # rail bottom face sits level with the rim top
TOP = RAIL_Z + RAIL                # back plate top = rail top face
BOLT = 8.6             # 5/16" clearance
BX = 45.0              # screw holes at +/- this along the rail
BZ = RAIL_Z + RAIL / 2             # on the slot centreline
GUSSET = 5.0           # side gussets between the back plate and the cup, thickness
GUSSET_Y = 60.0        # and how far out they reach at the rim


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def cyl(r, z0, z1):
    return cq.Workplane("XY").circle(r).extrude(z1 - z0).translate((0, CY, z0))


def teardrop(x, z):
    """Screw hole through the back plate (along y), pointed on top so it prints without sagging."""
    r = BOLT / 2
    t = r / math.sqrt(2)
    s = (cq.Workplane("XY").circle(r).extrude(PLATE + 2)
         .union(cq.Workplane("XY").polyline([(-t, t), (0, r * math.sqrt(2)), (t, t), (0, 0)]).close().extrude(PLATE + 2)))
    # sketch is in x (along rail) and y (= up); turn it so y becomes z and the extrusion runs along +y
    return s.rotate((0, 0, 0), (1, 0, 0), 90).translate((x, PLATE + 1, z)).mirror("XZ", (0, PLATE / 2, 0))


def stand():
    cup_top = FLOOR + RIM              # = RAIL_Z: the back plate starts where the rim ends
    body = cyl(R_OUT, 0, cup_top).union(box(-R_OUT, R_OUT, 0, CY, 0, cup_top))   # round front, square back
    body = body.cut(cyl(R_IN, FLOOR, cup_top + 1))
    # hollow the two back corners, leaving a back wall, the side walls and a rib under each screw
    corners = box(-W / 2 + WALL, W / 2 - WALL, WALL, CY, FLOOR, cup_top + 1).cut(cyl(R_OUT, 0, cup_top + 2))
    for sx in (-1, 1):
        corners = corners.cut(box(sx * BX - WALL / 2, sx * BX + WALL / 2, 0, CY, 0, cup_top + 2))
    body = body.cut(corners)
    body = body.union(box(-W / 2, W / 2, 0, PLATE, cup_top, TOP))                  # back plate on the rail face
    for sx in (-1, 1):                                                              # side gussets
        x0 = sx * W / 2 - (GUSSET if sx > 0 else 0)
        g = (cq.Workplane("YZ").polyline([(PLATE - 0.5, cup_top - 0.5), (PLATE - 0.5, TOP), (GUSSET_Y, cup_top - 0.5)])
             .close().extrude(GUSSET).translate((x0, 0, 0)))
        body = body.union(g)
    for sx in (-1, 1):
        body = body.cut(teardrop(sx * BX, BZ))
    # bevel the inside of the rim so the flask drops in without catching
    lead = cq.Workplane("XY").add(cq.Solid.makeCone(R_IN - 0.5, R_IN + 2.5, 3.0, cq.Vector(0, CY, cup_top - 3.0)))
    return body.cut(lead)


def flask():
    """Rough 1 L Erlenmeyer (for pictures and the clearance check only)."""
    p = [(0, 0), (FLASK_D / 2 - 8, 0), (FLASK_D / 2, 8), (24, 175), (21, 185), (21, 222), (0, 222)]
    return (cq.Workplane("XZ").polyline(p).close().revolve(360, (0, 0, 0), (0, 1, 0))
            .translate((0, CY, FLOOR)))


def rail():
    return box(-200, 200, -RAIL, 0, RAIL_Z, TOP)


if __name__ == "__main__":
    S = stand()
    F, R = flask(), rail()
    vol = lambda a, b: round(a.val().intersect(b.val()).Volume(), 2)
    print("overlap with flask", vol(S, F), "with rail", vol(S, R), "(want 0)")
    for d in ("stl", "step"):
        (HERE / d).mkdir(exist_ok=True)
    name = "flask_rail_stand"
    cq.exporters.export(S, str(HERE / "stl" / f"{name}.stl"), tolerance=0.03, angularTolerance=0.12)
    cq.exporters.export(S, str(HERE / "step" / f"{name}.step"))
    m = trimesh.load(HERE / "stl" / f"{name}.stl")
    print(name, "valid", S.val().isValid(), "solids", len(S.solids().vals()), "watertight", m.is_watertight,
          "size", m.extents.round(1), "volume cm3", round(m.volume / 1000, 1))
    print("pocket diameter", 2 * R_IN, "pocket centre from rail face", CY, "rail bottom above floor underside", RAIL_Z)
    # fit ring: just the bottom of the cup, to check the flask fits before the full print
    ring = cyl(R_OUT, 0, 8).cut(cyl(R_IN, 1.2, 9)).cut(cyl(R_IN - 10, -1, 9))
    cq.exporters.export(ring, str(HERE / "stl" / "flask_fit_ring.stl"), tolerance=0.03, angularTolerance=0.12)
    cq.exporters.export(F.union(R), str(HERE / "step" / "mockup_flask_and_rail.step"))
