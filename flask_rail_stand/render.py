"""Writes the png/ pictures: the stand alone, and on a rail with a flask in it. Needs pyvista; ./build.sh runs it."""
import pathlib
import cadquery as cq
import pyvista as pv
import flask_rail_stand as f

HERE = pathlib.Path(__file__).resolve().parent


def rail(length=260):
    """Generic 1.5 in T-slot outline, for illustration only; runs along x behind the stand."""
    r = cq.Workplane("YZ").rect(f.RAIL, f.RAIL).extrude(length / 2, both=True).edges("|X").fillet(1)
    slot = cq.Workplane("YZ").polyline([(-4.1, 20), (4.1, 20), (4.1, 15.5), (10.2, 15.5), (10.2, 12.8), (5, 7.6), (-5, 7.6),
                                        (-10.2, 12.8), (-10.2, 15.5), (-4.1, 15.5)]).close().extrude(length, both=True)
    for a in (0, 90, 180, 270):
        r = r.cut(slot.rotate((0, 0, 0), (1, 0, 0), a))
    r = r.cut(cq.Workplane("YZ").circle(6.6).extrude(length, both=True))
    return r.translate((0, -f.RAIL / 2, f.RAIL_Z + f.RAIL / 2))


def mesh(wp, name):
    p = HERE / "png" / f"_{name}.stl"
    cq.exporters.export(wp, str(p), tolerance=0.05, angularTolerance=0.1)
    m = pv.read(str(p)); p.unlink(); return m


def shot(parts, name, cam):
    pl = pv.Plotter(off_screen=True, window_size=(1100, 900))
    pl.set_background("white")
    for m, color, opacity in parts:
        pl.add_mesh(m, color=color, opacity=opacity, smooth_shading=False, specular=0.2)
        if opacity == 1:
            pl.add_mesh(m.extract_feature_edges(35, boundary_edges=False, non_manifold_edges=False, manifold_edges=False),
                        color="black", line_width=1.2)
    pl.camera_position = cam
    pl.camera.zoom(1.0 if name == "on_rail" else 1.25)
    pl.screenshot(str(HERE / "png" / f"{name}.png"))
    pl.close()


if __name__ == "__main__":
    (HERE / "png").mkdir(exist_ok=True)
    S = pv.read(str(HERE / "stl" / "flask_rail_stand.stl"))
    R, F = mesh(rail(), "rail"), mesh(f.flask(), "flask")
    tan, grey, glass = "#d9a066", "#8a9099", "#9cc3dd"
    shot([(S, tan, 1)], "stand", [(260, 330, 260), (0, 60, 25), (0, 0, 1)])
    shot([(R, grey, 1), (S, tan, 1), (F, glass, 0.35)], "on_rail", [(480, 600, 420), (0, 50, 110), (0, 0, 1)])
