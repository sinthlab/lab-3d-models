"""Twist-in cable and tube clips for 1.5" (15-series) T-slot rail. No screws or T-nuts.

Hold the clip with its ring across the rail, push the anchor head into the slot, and turn it a quarter turn so the
ring runs along the rail. The head catches behind the slot lips and a sprung base presses on the rail face, which
keeps it snug and stops it turning back. Needs Python 3.11, cadquery 2.8 and trimesh; ./build.sh writes stl/ and step/.
Units: mm. Frame: x along the slot (the print's vertical axis), y across the slot, z out from the rail face (face at z = 0).
The whole part is printed lying on its side (x up), so every layer holds the full profile and the springs bend within a layer.
"""
import math, pathlib
import cadquery as cq
import trimesh

HERE = pathlib.Path(__file__).resolve().parent

# ---- Slot (generic 15-series numbers, not measured on the Faztek rail: the fit test settles it) ----
SLOT_OPEN = 8.1        # slot opening (80/20 lists 0.32")
LIP = 4.3              # slot lip thickness to plan for (80/20's rigid clip has a 4.5 mm head gap); the fit test settles it

# ---- Anchor ----
ANCHOR_X = 7.0         # anchor head and neck length along the slot: must pass the slot opening when turned
NECK_D = 7.0           # round neck that sits in the slot opening and turns in it
HEAD_HALF = 8.0        # half the head length across the slot after the turn (laps ~4 mm under each lip)
HEAD_T = 2.6           # head thickness; its lower half is bevelled 45 degrees to clear the slot's sloped walls
LEAD = 0.9             # 45 degree bevel on the head's top edges, so it ramps under the lips as it turns
PRELOAD = 0.5          # how far the base springs must flex when fitted; GAP = lip - PRELOAD
GAP = LIP - PRELOAD    # head top to the base feet

# ---- Sprung base ----
BASE_HALF = 15.0       # half length of the base beam across the rail (rail face is 38.1 wide)
FOOT_W = 2.0           # feet at the beam ends, the only parts that touch the rail face
BEAM_T = 1.5           # beam thickness: flexes ~0.5 mm with a few newtons per side
BEAM_Z = 0.8           # beam underside above the rail face (room for it to flex)
CLIP_X = 10.0          # clip length along the rail (beam and holder)

# ---- Holders ----
NECK_W, NECK_H = 5.0, 1.2      # post between the beam and the ring
GAP_FRAC = 0.72                # ring opening as a fraction of the inside diameter (snap-in)
RINGS = {                       # name: (inside diameter, wall)
    "4p5": (4.5, 1.8),          # thin USB cables
    "6p5": (6.5, 1.8),          # 1/4" OD Tygon, thicker USB cables
    "9": (9.0, 2.0),            # 2 or 3 cables
    "13": (13.0, 2.2),          # small bundle
}
TIE_W, TIE_T = 5.2, 2.2        # zip-tie tunnel (ties up to 4.8 mm wide)
FIT_GAPS = (3.0, 3.4, 3.8, 4.2, 4.6)   # fit test: one 6.5 ring clip per gap, marked by 1..5 grooves

# ---- Twin-pocket clip with hinged wings (like the 80/20 12319) ----
TW_X = 14.0            # length along the rail
TW_HALF = 14.5         # half width across the rail, to the outside of the pocket walls
TW_WALL = 1.8          # outer pocket walls
TW_POST = 1.2          # half width of the centre post the wings hinge from
TW_FLOOR_Z = 2.0       # floor underside above the rail face (the leaf springs live under it)
TW_FLOOR_T = 2.0       # floor thickness (rigid; the springs are the two leaves under it)
TW_POCKET_H = 10.0     # pocket depth: each pocket is ~11 x 10 mm (Tygon plus two or three USB cables)
HINGE_T = 0.8          # living hinge thickness (two printed lines); it rests flat when the wing is closed
HINGE_L = 3.0          # free hinge length past the post: longer bends more gently
WING_T = 1.8           # wing thickness
CLR = 0.4              # printed clearance between the wing, its hook and the wall
BARB = 1.0             # how far the catch on each wall sticks out; the hook's tooth laps it by BARB - CLR


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def prism_yz(pts, x0, x1):
    """Polygon in (y, z), extruded along x from x0 to x1."""
    return cq.Workplane("YZ").polyline(pts).close().extrude(x1 - x0).translate((x0, 0, 0))


def anchor(gap, top=BEAM_Z):
    """Head and neck; the neck runs up to z = top (the underside of whatever sits on it)."""
    zt, h = -gap, HEAD_HALF
    head = prism_yz([(-h, zt), (h, zt), (h, zt - HEAD_T / 2), (h - HEAD_T / 2, zt - HEAD_T),
                     (-h + HEAD_T / 2, zt - HEAD_T), (-h, zt - HEAD_T / 2)], 0, ANCHOR_X)
    # lead-in bevels on the top edges of both long faces, outside the neck
    for x in (0, ANCHOR_X):
        s = 1 if x == 0 else -1
        for y0, y1 in ((NECK_D / 2, h + 1), (-h - 1, -NECK_D / 2)):
            w = (cq.Workplane("XZ").polyline([(x - s, zt + 0.01), (x + s * LEAD, zt + 0.01), (x - s, zt - LEAD - 1)]).close()
                 .extrude(-(y1 - y0)).translate((0, y0, 0)))
            head = head.cut(w)
    neck = (cq.Workplane("XY").circle(NECK_D / 2).extrude(gap + top + 0.5).translate((ANCHOR_X / 2, 0, zt - 0.1))
            .intersect(box(0, ANCHOR_X, -5, 5, zt - 1, top + 1)))
    return head.union(neck)


def base():
    b = box(0, CLIP_X, -BASE_HALF, BASE_HALF, BEAM_Z, BEAM_Z + BEAM_T)
    for s in (-1, 1):
        y0, y1 = sorted((s * BASE_HALF, s * (BASE_HALF - FOOT_W)))
        b = b.union(box(0, CLIP_X, y0, y1, 0, BEAM_Z + 0.1))
    return b


TOP = BEAM_Z + BEAM_T          # beam top


def ring(d, wall):
    ri, ro = d / 2, d / 2 + wall
    zc = TOP + NECK_H + ro
    r = (cq.Workplane("YZ").center(0, zc).circle(ro).circle(ri).extrude(CLIP_X)
         .union(box(0, CLIP_X, -NECK_W / 2, NECK_W / 2, TOP - 0.1, zc - ri + 0.5)))
    g = GAP_FRAC * d / 2
    zi, zo = zc + math.sqrt(ri ** 2 - g ** 2), zc + math.sqrt(ro ** 2 - g ** 2)
    r = r.cut(box(-1, CLIP_X + 1, -g, g, zc, zc + ro + 1))
    flare = wall * 0.7   # lead-in so the cable pushes in
    r = r.cut(prism_yz([(-g, (zi + zo) / 2), (g, (zi + zo) / 2), (g + flare, zo + 1), (-g - flare, zo + 1)], -1, CLIP_X + 1))
    return r


def tie():
    hy, h = 3.5, 6.0
    t = box(0, CLIP_X, -hy, hy, TOP - 0.1, TOP + h)
    x0 = (CLIP_X - TIE_W) / 2
    return t.cut(box(x0, x0 + TIE_W, -hy - 1, hy + 1, TOP + 1.6, TOP + 1.6 + TIE_T)).edges("|Y and >Z").fillet(1.5)


def grooves(c, n):
    """n shallow grooves across the top of the beam's +y end, to tell the fit-test clips apart."""
    for i in range(n):
        y = BASE_HALF - FOOT_W - 1.0 - 1.6 * i
        c = c.cut(box(-1, CLIP_X + 1, y - 0.4, y + 0.4, TOP - 0.4, TOP + 0.1))
    return c


def clip(holder, gap=GAP):
    return anchor(gap).union(base()).union(holder)


def twin(gap=GAP):
    """Two open-top pockets either side of a centre post, each closed by a wing on a living hinge.
    Printed closed, with the hooks already under the catches (CLR clear all round), so the hinges rest flat."""
    X, W, fz = TW_X, TW_HALF, TW_FLOOR_Z
    ftop = fz + TW_FLOOR_T
    hw = ftop + TW_POCKET_H                 # wall tops
    hp = hw + CLR                           # post top = wing and hinge underside
    wi = W - TW_WALL                        # wall inside face
    leg_i = W + BARB + CLR                  # hook leg inside face
    leg_o = leg_i + 1.4
    c = box(0, X, -W, W, fz, ftop)                                   # floor
    c = c.union(box(0, X, -TW_POST, TW_POST, ftop - 0.1, hp))        # centre post
    c = c.union(box(0, X, -0.01, 0.01, hp - 0.1, hp + HINGE_T))      # (joins the two hinges over the post)
    for s in (-1, 1):
        m = lambda pts: [(s * y, z) for y, z in pts]
        c = c.union(prism_yz(m([(wi, ftop - 0.1), (W, ftop - 0.1), (W, hw), (wi, hw)]), 0, X))          # wall
        c = c.union(prism_yz(m([(W - 0.1, hw - 0.3), (W + BARB, hw - 1.6), (W + BARB, hw - 2.0), (W - 0.1, hw - 2.0)]), 0, X))  # catch
        # leaf spring under the floor: rooted beside the neck, foot on the rail face near the wall
        c = c.union(prism_yz(m([(3.6, fz + 0.05), (3.6, 1.0), (W - 1.9, 0), (W - 1.1, 0), (W - 1.1, 0.9), (5.0, fz + 0.05)]), 0, X))
        # wing: hinge strip from the post, then the wing plate out past the wall, then the hook leg down outside the catch
        hinge_end = TW_POST + HINGE_L
        c = c.union(prism_yz(m([(0, hp), (hinge_end + 0.5, hp), (hinge_end + 0.5, hp + HINGE_T), (0, hp + HINGE_T)]), 0, X))
        c = c.union(prism_yz(m([(hinge_end, hp), (leg_o, hp), (leg_o, hp + WING_T), (hinge_end, hp + WING_T)]), 0, X))
        tz = hw - 2.0 - CLR                 # tooth top, just under the catch
        c = c.union(prism_yz(m([(leg_i, hp + 0.1), (leg_o, hp + 0.1), (leg_o + 1.2, tz - 3.2), (leg_o + 0.2, tz - 3.4),
                                (leg_i, tz - 1.4), (W + CLR, tz - 0.9), (W + CLR, tz), (leg_i, tz)]), 0, X))     # leg, tooth, thumb tab
    return anchor(gap, fz).union(c)


def rail_slot(length=60):
    """Generic slot outline (for the clearance check only): lips LIP thick, opening SLOT_OPEN."""
    o, li = SLOT_OPEN / 2, -LIP
    pts = [(-o, 1), (o, 1), (o, li), (10.2, li), (10.2, li - 2.7), (5, li - 7.9), (-5, li - 7.9), (-10.2, li - 2.7),
           (-10.2, li), (-o, li)]
    void = prism_yz(pts, -length / 2, length / 2)
    return box(-length / 2, length / 2, -19.05, 19.05, -20, 0).cut(void)


def export(c, name):
    for d in ("stl", "step"):
        (HERE / d).mkdir(exist_ok=True)
    # print orientation: lying on the x = 0 face (head and neck flush with it), x up
    p = c.rotate((0, 0, 0), (0, 1, 0), -90)
    cq.exporters.export(p, str(HERE / "stl" / f"{name}.stl"), tolerance=0.02, angularTolerance=0.1)
    cq.exporters.export(c, str(HERE / "step" / f"{name}.step"))
    m = trimesh.load(HERE / "stl" / f"{name}.stl")
    print(f"{name:22s} valid {c.val().isValid()} solids {len(c.solids().vals())} watertight {m.is_watertight} "
          f"size {m.extents.round(1)} g {m.volume / 1000 * 1.27:.1f}")


if __name__ == "__main__":
    for k, (d, w) in RINGS.items():
        export(clip(ring(d, w)), f"clip_ring_{k}")
    export(clip(tie()), "clip_zip_tie")
    export(twin(), "clip_twin_pocket")
    for i, g in enumerate(FIT_GAPS, 1):
        export(grooves(clip(ring(*RINGS["6p5"]), g), i), f"fit_gap_{str(g).replace('.', 'p')}")
    # checks: as drawn (feet on the face, beam unflexed) the head overlaps the lips by PRELOAD;
    # turned along the slot it passes straight through.
    R = rail_slot()
    c = clip(ring(*RINGS["6p5"])).translate((-ANCHOR_X / 2, 0, 0))
    across = c.rotate((0, 0, 0), (0, 0, 1), 0)
    along = anchor(GAP).translate((-ANCHOR_X / 2, 0, -0.3)).rotate((0, 0, 0), (0, 0, 1), 90)   # anchor only, base lifted off
    v = lambda a: round(a.val().intersect(R.val()).Volume(), 2)
    print("across slot, overlap with rail (want > 0, = lip contact):", v(across))
    # fitted, the beam bows and the anchor sits PRELOAD deeper than drawn: then the head just touches the lips
    print("across slot, anchor PRELOAD deeper (want 0):", v(anchor(GAP).translate((-ANCHOR_X / 2, 0, -PRELOAD - 0.01))))
    print("along slot, pushed in (want 0):", v(along))
    print("turn sweep radius", round(math.hypot(HEAD_HALF, ANCHOR_X / 2), 2), "vs slot cavity half width 10.2")
