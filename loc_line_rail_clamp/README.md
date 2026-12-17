# Loc-Line clamp for 1.5" T-slot rail (2026-12-17)

Holds 1/2" Loc-Line modular hose on 1.5" (15-series) 80/20 / Faztek rail, beside the rail and pointing straight out from its face. It clamps on the middle of the hose, so the hose stays assembled and tubing can run straight through it. Two ribs in the jaws sit in the necks between segments, so the hose cannot slide.

**Not printed or tested yet.** Collisions, nut and screw fit, and slicing have been checked in CAD only.

| Assembled | Opened |
|---|---|
| ![Assembled](png/assembled.png) | ![Opened](png/exploded.png) |

## Print

Sliced for the Bambu H2D, 0.4 nozzle, PETG Basic, Textured PEI, 0.20 mm, 5 walls, 40 % infill, no supports:

- `bambu/loc_line_rail_clamp.3mf`: base and cap, ~56 g, ~1 h 54.
- `bambu/loc_line_rail_clamp_cap_only.3mf`: cap only, ~16 g, ~44 min, for a quick fit check on the hose. It is the same cap.

The STLs in `stl/` are already in print orientation; `step/` has the same parts for editing.

## Hardware

- 2 x 5/16-18 x 5/8" button-head screws and 15-series T-nuts. 3/4" screws may bottom out in the slot.
- 4 x M4x20 socket-head screws and 4 x M4 hex nuts.

## Assembly

1. Bolt the base to the rail.
2. Slide the M4 nuts into the slots in the sides of the base.
3. Press the hose in with the nozzle end pointing away from the rail face.
4. Screw on the cap. If it does not seat, turn it end for end: it only fits one way round. A gap of about 1.5 mm between the halves is normal, so stop once the hose is snug.

Pull hard on the hose by hand, and check the flow through any tubing inside, before relying on it.

## Changing it

`loc_line_rail_clamp.py` (CadQuery) has every size at the top; `./build.sh` rewrites `stl/` and `step/`. The jaw is shaped for a segment 24.9 mm across at the widest, 16.3 mm at the neck and 21.9 mm from one segment to the next. If the cap is too tight or loose on the hose, change `FIT_R`.
