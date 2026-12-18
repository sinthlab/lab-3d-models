# GoPro Hero 10 mounts (2026-12-08)

Source: `gopro_mounts.scad` (parametric). Rebuild everything with `./build.sh`.

Tested (2026-12-08): the QS-29 fit frame at 39.6 x 42 x 7 mm drops into the head and the latch holds it. The 3.3 mm prong gap matches an existing 3-prong adapter, so the buckle gap tests were not needed. Not yet test-fitted: the full QS-29 plate and the rail mount.

| STL | What it is |
|---|---|
| `stl/qs29_fit_test_39.6x42_t7.stl` | Open QS-29 frame at the measured size, to confirm the fit before the full plate |
| `stl/test_buckle_gap_3.1/3.3/3.5.stl` | GoPro buckle on a small base (tap style): finger gap and self-tapped thread test |
| `stl/qs29_gopro_{tap,insert,hex}.stl` | Vanguard QS-29 replacement plate with a GoPro 3-prong buckle, 39.6 x 42 x 7 mm |
| `stl/rail15_gopro_{tap,insert,hex}.stl` | GoPro buckle for 1.5" (15-series) 80/20 / Faztek rail, 2 x 5/16-18 bolts. Tilt only. Not test-fitted yet |
| `stl/pan_base_post.stl`, `stl/pan_base_rail.stl`, `stl/pan_link.stl` | Pan-tilt rail mount (see below): a base for a vertical post or for the side of a horizontal rail, plus the link that fits either. Not printed yet |

Bambu Studio projects (H2D 0.4, PETG Basic, Textured PEI, 0.20 mm, 5 walls, 40 % infill, no supports), already sliced, `tap` style:
- `bambu/qs29_gopro_tap.3mf`: QS-29 plate, ~12 g, ~39 min.
- `bambu/rail15_gopro_tap.3mf`: rail mount, ~16 g, ~45 min.
- `bambu/pan_tilt_post.3mf`: pan-tilt mount for a vertical post (base + link), ~27 g, ~1 h 2 min.
- `bambu/pan_tilt_rail.3mf`: pan-tilt mount for the side face of a horizontal rail (base + link), ~27 g, ~1 h 2 min.
- `bambu/pan_tilt_post_x2.3mf`, `bambu/pan_tilt_rail_x2.3mf`: two complete pan-tilt mounts on one plate, ~54 g, ~1 h 43 min.

For the `insert` or `hex` style, open the 3MF and swap in that STL. The presets the CLI used are in `bambu/presets/` (the n95_dispenser ones with 40 % infill).

The suffix is how the M5 GoPro thumbscrew is held (`nut_style`):
- `tap`: no nut. A 4.3 mm pilot in the far prong and boss (~7.5 mm long). Drive the thumbscrew in once, slowly, to cut the thread.
- `insert`: 6.4 mm bore for an M5 brass heat-set insert (short, ~6 mm), pressed in from the boss side with a soldering iron.
- `hex`: pocket for a loose M5 hex nut.

## QS-29 pocket (measured on the head, 2026-12-08)

- 42 mm along the jaws.
- Fixed jaw to latch: 40.8 mm at the corners, but 39.6 mm where the latch sticks into the pocket even when open.
- About 7 mm deep.
- 42 x 42 frames were too long for the latch to close.

The plate is 39.6 x 42 x 7 mm (`qs_base`, `qs_h`), less `qs_fit` (0.15 mm a side) for printing, with a 2 mm x 2.5 mm
bevel on the top edges. It drops in with the latch open, and the latch pushes it against the fixed jaw, so the
1.2 mm gap at the corners closes up. If it is loose once the latch is shut, raise `qs_base[0]` in 0.2 mm steps (max ~40.6).

## Pan-tilt rail mount

![Pan-tilt mount on a vertical post, panned 40 degrees, with a dummy Hero 10](png/pan_assembly.png)

The fixed rail mount only tilts the camera. This version adds a pan joint: the link swings in a knuckle on the base, and one 5/16-18 x 5/8" button-head screw (the frame hardware) locks it. The screw goes through the near knuckle prong and the link, and cuts its own thread in the far prong, so there is no nut. The camera tilts on the link's buckle with its thumbscrew as before.

- Pick the base so the pan axis is vertical: `pan_base_post` on a vertical post (knuckle axis along the rail), `pan_base_rail` on the side face of a horizontal rail (axis across the rail). The same `pan_link` fits both.
- Range, checked in CAD with a box the size of a Hero 10: pan about 65 degrees either side of straight out. With the lens facing out from the rail, tilt about 35 degrees up and more than 70 degrees down; clip the camera on the other way round, or mount the link upside down, to swap those. For other directions, move the mount to another face of the rail.
- Hardware per mount: 3 x 5/16-18 x 5/8" button-head screws (2 into T-nuts, 1 for the pivot), the GoPro thumbscrew, a 3/16" hex key.
- Assembly: bolt the base to the rail, put the link's tongue between the knuckle prongs, and drive the pivot screw in from the thin prong. The first time, turn it in slowly so it cuts a clean thread. To aim, loosen it a quarter turn, swing, retighten.
- Sizes are at the top of `gopro_mounts.scad` under "Pan-tilt rail mount". `pan_arm_len` (30 mm) moves the camera further out, which gives more upward tilt. `pan_pilot_d` (6.7 mm) sets how hard the pivot screw bites.

## Printing

- PETG (or PLA for the fit tests), 0.2 mm layers, 5 walls, 40 % infill. No supports. Print flat, prongs up.
- Hardware: the GoPro thumbscrew you already have (M5). Only the `hex` version needs a nut.
- Rail mounts: 2 x 5/16-18 x 5/8" button-head screws and two 15-series T-nuts (economy nuts slide in from an open rail end; drop-in nuts go in anywhere). 3/4" screws may bottom out in the slot. No slot key (it would need supports); the base is rail-width, so line up the edges. Snug the screws; overtightening crushes the plastic.
- `gp_angle` turns the buckle on the plate. `gp_gap` sets how tight the camera fingers fit (3.3 mm by default).
