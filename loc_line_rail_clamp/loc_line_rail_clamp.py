"""Clamp that holds 1/2" Loc-Line modular hose square to 1.5" (15-series) T-slot rail, using only the two rail screws.

Two halves, each with its own foot on the rail. A printed pin and hook joins them on the far side of the hose, so they
swing shut like a nutcracker and the rail screws keep them shut. Needs Python 3.11, cadquery 2.8 and trimesh; run
`python loc_line_rail_clamp.py` (or ./build.sh) to write stl/ and step/ and print the fit checks. Units: mm.
Frame: rail face = z 0, rail along Y, split plane y = 0, nozzle end of the hose toward +Z (away from the rail).
"""
import math, pathlib
import cadquery as cq
import trimesh

HERE = pathlib.Path(__file__).resolve().parent

# ---- 1/2" Loc-Line hose, outside shape of one segment ----
PITCH = 21.94          # segment to segment along a straight hose
# (distance from the socket lip, outside radius), from the lip toward the ball end
SEG = [(0, 11.5), (-0.6, 12.25), (-1.27, 12.44), (-3.42, 12.44), (-5, 12.34), (-7, 11.92), (-8.1, 11.53),
       (-16.47, 8.14), (-18.32, 8.14), (-19, 8.68), (-20, 9.33), (-21, 9.84), (-PITCH, 10.19)]
X0 = 8.23              # puts the two necks symmetric about the middle of the jaw

# ---- Jaws ----
JAW_L = 38.1           # jaw length along the hose: one full segment plus the neck on each side of it
FIT_R = 0.10           # radial clearance on the hose (closing the gap below gives the squeeze)
FIT_X = 0.45           # axial slack in front of each socket lip
HALF_GAP = 0.8         # each half stops this far from the split plane
WALL = 4.5             # around the hose
R_JAW = 12.54 + WALL

# ---- Feet on the rail ----
RAIL = 38.1            # rail width
HX = 35.0              # hose axis from the rail centreline (leaves 3.5 mm beside the rail)
FLANGE = 7.0           # foot thickness: 5/16-18 x 5/8" screws
BOLT = 8.6             # 5/16" clearance
BY = 18.0              # screw holes at +/- this along the rail
FOOT = 30.0            # feet end at +/- this

# ---- Pin and hook ----
PIN_R = 3.5
CLR = 0.3              # clearance around the pin and between socket and hook: raise it if the hinge is stiff
R1 = PIN_R + CLR       # socket inside
R2 = R1 + 3.2          # socket outside
R3 = R2 + CLR          # hook inside
R4 = R3 + 5.5          # hook outside
PX = HX + 12.54 + 3.0 + 7.3   # pin axis from the rail centreline
WEB = 4.5              # web between hook and pin
WEB_A = 10             # its direction when closed (degrees)
OPEN = 55              # swing (degrees)


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def disc(r, x, h=JAW_L):
    return cq.Workplane("XY").circle(r).extrude(h).translate((x, 0, 0))


def ring(r_in, r_out, a0, a1):
    """Part of a ring around the pin axis, from angle a0 to a1."""
    n = 24
    p = [(0, 0)] + [(60 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 60 * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    s = cq.Workplane("XY").polyline(p).close().extrude(JAW_L).translate((PX, 0, 0))
    return disc(r_out, PX).cut(disc(r_in, PX)).intersect(s)


def hose(clear=True, n=2):
    """Outside shape of a straight hose in place in the clamp; with clearance it is the cutter for the jaws."""
    out = None
    for k in range(-n, n + 1):
        p = [(x + X0 + k * PITCH, r + (FIT_R if clear else 0)) for x, r in SEG]
        if clear:
            p[0] = (p[0][0] + FIT_X, p[0][1] + 0.6)
        s = cq.Workplane("XY").polyline([(p[0][0], 0)] + p + [(p[-1][0], 0)]).close().revolve(360, (0, 0, 0), (1, 0, 0))
        out = s if out is None else out.union(s)
    return out.rotate((0, 0, 0), (0, 1, 0), 90).translate((HX, 0, JAW_L / 2))


def half():
    """+y half without the pin and hook."""
    g, f = HALF_GAP, FLANGE
    b = box(-RAIL / 2, 24, g, FOOT, 0, f).edges("|Z and >Y").fillet(5)
    b = b.union(disc(R_JAW, HX).intersect(box(0, 90, g, 60, 0, JAW_L)))
    b = b.union(cq.Workplane("XZ").polyline([(8.5, f - 1), (HX, f - 1), (HX, JAW_L), (20, JAW_L)]).close().extrude(-16).translate((0, g, 0)))
    b = b.union(cq.Workplane("XZ").polyline([(-15, f - 1), (24, f - 1), (24, JAW_L)]).close().extrude(-8).translate((0, g, 0)))
    return b.cut(cq.Workplane("XY").circle(BOLT / 2).extrude(20).translate((0, BY, -1)))


def hook_half():
    """Carries the pin, on an arm that reaches around the socket."""
    b = half().cut(disc(R3, PX))
    b = b.union(ring(R3, R4, WEB_A, 178).intersect(box(0, 90, HALF_GAP, 60, 0, JAW_L)))
    b = b.union(ring(R3, R4, WEB_A - 14, WEB_A + 14))
    b = b.union(box(0, R4 - 0.6, -WEB / 2, WEB / 2, 0, JAW_L).rotate((0, 0, 0), (0, 0, 1), WEB_A).translate((PX, 0, 0)))
    return b.union(disc(PIN_R, PX)).cut(hose())


def socket_half():
    """Carries the socket the pin turns in."""
    b = half().mirror("XZ")
    b = b.union(cq.Workplane("XY").polyline([(HX + 8, -HALF_GAP), (PX - R1 - 1, -HALF_GAP), (PX - 1, -R1 - 1), (PX - 1, -R2),
                                             (HX + 10, -13)]).close().extrude(JAW_L))
    b = b.union(ring(0.01, R2, WEB_A + 38, WEB_A + 360 - OPEN - 40)).cut(disc(R1, PX))
    return b.cut(disc(R1 + 0.3, PX, 0.6)).cut(hose())      # wider at the bottom: room for first-layer squish


if __name__ == "__main__":
    A, B, H = hook_half(), socket_half(), hose(clear=False)
    vol = lambda a, b: round(a.val().intersect(b.val()).Volume(), 2)
    for a in (0, 15, 30, 45, OPEN):
        w = A.rotate((PX, 0, 0), (PX, 0, 1), -a)
        print(f"swung open {a} deg: overlap with other half {vol(w, B)}, with hose {vol(w, H)} (want 0)")
    print("hook pulled 2 mm off the socket: overlap", vol(A.translate((0, 2, 0)), B), "(want > 0)")
    for name, w in {"loc_line_rail_clamp_hook_half": A, "loc_line_rail_clamp_socket_half": B}.items():
        for d in ("stl", "step"):
            (HERE / d).mkdir(exist_ok=True)
        cq.exporters.export(w, str(HERE / "stl" / f"{name}.stl"), tolerance=0.03, angularTolerance=0.12)
        cq.exporters.export(w, str(HERE / "step" / f"{name}.step"))
        m = trimesh.load(HERE / "stl" / f"{name}.stl")
        print(name, "valid", w.val().isValid(), "solids", len(w.solids().vals()), "watertight", m.is_watertight, "size", m.extents.round(1))
