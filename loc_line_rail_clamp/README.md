# Loc-Line clamp for 1.5" T-slot rail (rev 2, 2026-12-17)

Holds 1/2" Loc-Line modular hose on 1.5" (15-series) 80/20 / Faztek rail, beside the rail and pointing straight out from its face. The only hardware is the two rail screws: the clamp is two halves, each with its own foot on the rail, joined by a printed pin and hook on the far side of the hose. They swing shut like a nutcracker and the rail screws keep them shut.

It clamps on the middle of the hose, so the hose stays assembled and tubing can run straight through it. Two ribs in the jaws sit in the necks between segments, so the hose cannot slide.

**Not printed or tested yet.** Swing, fit and slicing have been checked in CAD only. Rev 1, which used a separate cap with four M4 screws, is in the git history.

| Closed | Open |
|---|---|
| ![Closed on the hose](png/assembled.png) | ![Swung open](png/open.png) |

## Print

`bambu/loc_line_rail_clamp.3mf` has both halves, sliced for the Bambu H2D, 0.4 nozzle, PETG Basic, Textured PEI, 0.20 mm, 5 walls, 40 % infill, no supports: ~53 g, ~1 h 46.

The STLs in `stl/` are already in print orientation; `step/` has the same parts for editing.

## Hardware

2 x 5/16-18 x 5/8" button-head screws and 15-series T-nuts. 3/4" screws may bottom out in the slot.

## Assembly

1. Bolt the socket half (tan in the pictures) to the rail and lay the hose in it, with the nozzle end pointing away from the rail face.
2. Hold the hook half (orange) swung open and slide it down so its pin drops into the socket.
3. Swing it shut, squeeze the two feet together by hand, and tighten both rail screws. A gap of about 1.5 mm between the halves is normal.

To take the hose out, remove the hook half's screw and swing that half open.

The grip depends on the rail screws staying tight, so check them now and then. Pull hard on the hose by hand, and check the flow through any tubing inside, before relying on it.

## Changing it

`loc_line_rail_clamp.py` (CadQuery) has every size at the top; `./build.sh` rewrites `stl/` and `step/` and repeats the fit checks. If the hinge is stiff or sloppy, change `CLR` (0.3 mm). If the jaws are too tight or loose on the hose, change `FIT_R`. The jaw is shaped for a segment 24.9 mm across at the widest, 16.3 mm at the neck and 21.9 mm from one segment to the next.
