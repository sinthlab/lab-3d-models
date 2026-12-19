"""Writes the png/ pictures: the clip set, and clips on a rail with a tube and cables. Needs pyvista; ./build.sh runs it."""
import pathlib
import cadquery as cq
import pyvista as pv
import rail_cable_clips as c

HERE = pathlib.Path(__file__).resolve().parent


def rail(length=200):
    """Generic 1.5 in T-slot outline, for illustration only; face at z = 0, runs along x."""
    r = cq.Workplane("YZ").rect(38.1, 38.1).extrude(length / 2, both=True).edges("|X").fillet(1)
    o, li = c.SLOT_OPEN / 2, 19.05 - c.LIP
    slot = cq.Workplane("YZ").polyline([(-o, 20), (o, 20), (o, li), (10.2, li), (10.2, li - 2.7), (5, li - 7.9), (-5, li - 7.9),
                                        (-10.2, li - 2.7), (-10.2, li), (-o, li)]).close().extrude(length, both=True)
    for a in (0, 90, 180, 270):
        r = r.cut(slot.rotate((0, 0, 0), (1, 0, 0), a))
    return r.cut(cq.Workplane("YZ").circle(6.6).extrude(length, both=True)).translate((0, 0, -19.05))


def mesh(wp, name):
    p = HERE / "png" / f"_{name}.stl"
    cq.exporters.export(wp, str(p), tolerance=0.03, angularTolerance=0.1)
    m = pv.read(str(p)); p.unlink(); return m


def shot(parts, name, cam, zoom=1.0):
    pl = pv.Plotter(off_screen=True, window_size=(1200, 800))
    pl.set_background("white")
    for m, color, opacity in parts:
        pl.add_mesh(m, color=color, opacity=opacity, smooth_shading=False, specular=0.2)
        if opacity == 1:
            pl.add_mesh(m.extract_feature_edges(35, boundary_edges=False, non_manifold_edges=False, manifold_edges=False),
                        color="black", line_width=1.2)
    pl.camera_position = cam
    pl.camera.zoom(zoom)
    pl.screenshot(str(HERE / "png" / f"{name}.png"))
    pl.close()


def tube(d, x0, x1, z, y=0):
    return cq.Workplane("YZ").center(y, z).circle(d / 2).extrude(x1 - x0).translate((x0, 0, 0))


if __name__ == "__main__":
    (HERE / "png").mkdir(exist_ok=True)
    tan, grey, blue, black = "#d9a066", "#8a9099", "#c9e3f0", "#333333"
    # the set, side by side, as fitted (anchor down)
    order = [("ring_4p5", c.ring(*c.RINGS["4p5"])), ("ring_6p5", c.ring(*c.RINGS["6p5"])), ("ring_9", c.ring(*c.RINGS["9"])),
             ("ring_13", c.ring(*c.RINGS["13"])), ("tie", c.tie())]
    parts = [(mesh(c.clip(h).translate((0, i * 36, 0)), k), tan, 1) for i, (k, h) in enumerate(order)]
    shot(parts, "set", [(170, -60, 110), (5, 72, 8), (0, 0, 1)], 0.95)
    # on a rail: Tygon in a 6.5 ring, a USB cable in a 4.5 ring
    R = mesh(rail(), "rail")
    p = [(R, grey, 1)]
    for x, (d, w), cable, col in ((-60, c.RINGS["6p5"], 6.35, blue), (20, c.RINGS["4p5"], 4.2, black)):
        p.append((mesh(c.clip(c.ring(d, w)).translate((x, 0, 0)), f"c{x}"), tan, 1))
        zc = c.TOP + c.NECK_H + d / 2 + w
        p.append((mesh(tube(cable, x - 30, x + 40, zc), f"t{x}"), col, 1 if col == black else 0.6))
    shot(p, "on_rail", [(110, 150, 110), (-15, 0, -5), (0, 0, 1)], 1.2)
    # twin-pocket clip: end view (the printed profile)
    T = mesh(c.twin(), "twin")
    shot([(T, tan, 1)], "twin_profile", [(200, 0, 8), (0, 0, 8), (0, 0, 1)], 1.6)
    # anchor close-up from below the face, rail hidden: head turned across the slot
    shot([(mesh(c.clip(c.ring(*c.RINGS["6p5"])), "a"), tan, 1)], "anchor", [(45, 50, -40), (5, 0, 0), (0, 0, 1)], 1.2)
