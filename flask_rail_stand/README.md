# Flask stand for 1.5" T-slot rail (rev 1, 2026-12-18)

Shelf for the 1 L Erlenmeyer flask that catches flush waste from the reward line. It bolts to the front face of a horizontal 1.5" (15-series) 80/20 / Faztek rail and reaches out from it in one direction only, since the frame stands against the wall. The flask sits in a cup with a 25 mm rim, so it cannot slide off. Point the Loc-Line nozzle (see [loc_line_rail_clamp](../loc_line_rail_clamp/)) into the flask neck.

**Not printed or tested yet.** Fit has been checked in CAD only, against a 131 mm flask base. The flask in use is a Pyrex No. 4980 1000 mL Erlenmeyer, which measured about 13.1 cm across the base with a tape.

| Stand | On the rail with the flask |
|---|---|
| ![Stand](png/stand.png) | ![On the rail](png/on_rail.png) |

## Sizes

- Pocket 138 mm across, for a 1000 mL Erlenmeyer with a 131 mm base (Pyrex No. 4980 and Kimble KIMAX are both 131 mm), so about 3.5 mm slack all round. For another flask, change `FLASK_D`.
- Rim 25 mm above a 3 mm floor, beveled on the inside so the flask drops in.
- The cup hangs below the rail: the back plate covers the rail face, and the rim top is level with the rail's bottom face. The flask base ends up 28 mm below the rail, and its centre 75 mm out from the rail face.
- Overall 146 mm along the rail, 148 mm out from it, 66 mm tall. Needs 146 mm of clear rail face between posts or other parts.

## Print

`bambu/flask_rail_stand.3mf`, sliced for the Bambu H2D, 0.4 nozzle, PETG Basic, Textured PEI, 0.20 mm, 4 walls, 25 % infill, no supports: ~159 g, ~3 h 38. It prints the way it hangs, floor on the bed. The screw holes are teardrop shaped so they print without sagging.

`bambu/flask_fit_ring.3mf` is a fit test: only the bottom 8 mm of the cup (~22 g, ~37 min). Optional for the Pyrex 4980; worth printing first for any other flask.

## Hardware

2 x 5/16-18 x 5/8" button-head screws and 15-series T-nuts, the same as the Loc-Line clamp. The holes are 90 mm apart on the rail slot centreline.

## Assembly

1. Slide or drop two T-nuts into the front slot of the rail, about 90 mm apart.
2. Hold the stand with its back plate flat on the rail face and the rim top level with the bottom of the rail, then tighten both screws.
3. Set the flask in the cup.

## Changing it

`flask_rail_stand.py` (CadQuery) has every size at the top; `./build.sh` rewrites `stl/`, `step/` and `png/` and checks that the stand clears the flask and the rail. If the flask is too loose or tight, change `SLACK` (3.5 mm a side). A stand for a vertical post would need the two screws one above the other; it is not drawn yet.
