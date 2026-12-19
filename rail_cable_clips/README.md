# Twist-in cable and tube clips for 1.5" T-slot rail (rev 1, 2026-12-19)

Clips that hold 1/4" Tygon, camera USB cables and other cables along a 1.5" (15-series) 80/20 / Faztek rail. Like the 80/20 drop-in cable clip (12319), they need no screws or T-nuts and go in anywhere along the slot, not only from an open rail end. Push the anchor into the slot with the ring across the rail, then turn it a quarter turn: the head catches behind the slot lips and the sprung base presses on the rail face, which holds it snug and stops it turning back.

**Not printed or tested yet.** The slot sizes are generic 15-series numbers, not measured on the Faztek rail, so print the fit test first.

| The set | On a rail (Tygon and a USB cable) | Underside: the anchor head |
|---|---|---|
| ![Set](png/set.png) | ![On the rail](png/on_rail.png) | ![Anchor](png/anchor.png) |

## Sizes

| File | Holds | Ring inside diameter |
|---|---|---|
| `clip_ring_4p5` | thin USB cables (up to about 4.5 mm) | 4.5 mm |
| `clip_ring_6p5` | 1/4" OD Tygon, thicker USB cables | 6.5 mm |
| `clip_ring_9` | 2 or 3 cables | 9 mm |
| `clip_ring_13` | a small bundle | 13 mm |
| `clip_zip_tie` | anything: a cable tie (up to 4.8 mm wide) goes through the tunnel | - |

- Each clip is 10 mm long along the rail and 30 mm across it, so it fits on any rail face. The ring opening is 72 % of its diameter: the cable snaps in from the front.
- The anchor head is 16 x 7 mm and laps about 4 mm under each slot lip. Its top edges are bevelled so it ramps under the lips as you turn it.
- The base is a thin beam that only touches the rail face at its two ends. Fitted, it flexes about 0.5 mm, which is what keeps the clip tight.

## Print

Bambu H2D, 0.4 nozzle, PETG Basic, Textured PEI, 0.20 mm, 4 walls, 25 % infill, no supports. Every clip prints lying on its side, so the layers run the full profile and the springs, ring and head bend within a layer instead of across layer lines.

1. `bambu/fit_test.3mf` first (~32 min, ~8 g): five 6.5 mm ring clips, each with a different head-to-base gap (2.8, 3.2, 3.6, 4.0 and 4.4 mm), told apart by 1 to 5 grooves across the top of the base at one end. Try them on the rail. The right one turns in with a firm push, then sits tight and does not rattle or turn back by itself. Too tight to turn: try the next groove count up. Loose: the next one down.
2. `bambu/clip_set.3mf` (~29 min, ~8 g): one of each size, made with the 3.6 mm gap (3 grooves). If a different fit-test clip was best, set `LIP` in `rail_cable_clips.py` to that gap plus 0.5, rerun `./build.sh` and re-slice. Print more copies by duplicating them in Bambu Studio.

## Fitting

1. Hold the clip with the ring running across the rail and push the anchor head into the slot.
2. Turn the clip a quarter turn (either way) until the ring runs along the rail. Press on the ends of the base while turning if it is stiff.
3. Push the cable or tube into the ring. To remove, pull the cable out and turn the clip back a quarter turn.

## Changing it

`rail_cable_clips.py` (CadQuery) has every size at the top: `RINGS` for ring sizes, `LIP` for the slot fit, `PRELOAD` for how hard the base springs. `./build.sh` rewrites `stl/`, `step/` and `png/` and checks that the head passes the slot when turned along it and laps the lips by `PRELOAD` when turned across it. The slot outline in that check is generic, not measured.
