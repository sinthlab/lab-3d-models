# N95 wall dispenser (2026-12-14, rev 4)

Gravity-feed wall dispenser for Kimtech 53358 N95 pouch respirators (the whole loose 50-pack), stuck to the wall
with Command strips. Source: `n95_dispenser.scad` (parametric). Rebuild everything with `./build.sh`.

| File | What it is |
|---|---|
| `stl/n95_mount.stl` | Wall plate, 291 x 273 mm, ~220 g. Ledge, two dovetail channels, hinge knuckles |
| `stl/n95_container.stl` | Open-backed column, 264 W x 112 D x 262 H mm, ~350 g. Bottom slot, finger notch, level window |
| `stl/n95_lid.stl` | Hinged lid, ~85 g |
| `stl/n95_top_brace.stl` | Drop-in brace for the top of the container, 269 x 105 x 13 mm, ~26 g. Stops the side walls bending inward out of the channels |
| `stl/n95_fit_test.stl` | 15 mm tall ring of the inside footprint. Lay a mask flat in it before printing the container |
| `png/front.png`, `png/open.png`, `png/back.png` | Previews: closed, lid open, back of the mount with the strip guides |
| `png/exploded.png`, `png/section.png` | How the parts go together: exploded view, and a top-down slice through one dovetail joint |
| `mockup/mockup.html` | Orbitable 3D mockup on a wall with 50 masks and an open/close lid button (three.js from unpkg; needs internet) |

The STLs are already oriented for printing. Bambu Studio projects (H2D 0.4, PETG Basic, Textured PEI, 0.20 mm,
5 walls, 15 % infill, no supports), already sliced:
- `bambu/n95_fit_ring.3mf`: the fit ring alone, ~26 g, ~31 min.
- `bambu/n95_test_pieces.3mf`: one plate, fit ring + dovetail and hinge test slices, ~41 g, ~1 h 7 min.
- `bambu/n95_top_brace.3mf`: the top brace alone, ~26 g, ~37 min.
- `bambu/n95_dispenser_full.3mf`: plate 1 container (~346 g, 6 h 9 min), plate 2 mount (~219 g, 4 h 36 min),
  plate 3 lid (~78 g, 1 h 41 min).
Rebuild them with `python3 -I bambu/flatten_presets.py`, then the Bambu Studio CLI (see the commands in this README's
history, or ask).

## How it works

- Masks lie flat, long straight edge to the front, straps tucked in as packed. The mount plate is the container's back.
- Pull the bottom mask out through the full-width slot at the bottom of the front wall (9 mm tall, about two settled
  masks). Pinch it through the finger notch above the slot and the thumb cut in the floor. The stack drops.
- The slot is full width so the mask never has to bend to get out. If two come out at once, lower `slot_h`; if it
  is hard to start one, raise it.
- The window up the front shows how many are left.
- Open the lid to refill. It swings back about 95 degrees and leans on the wall.

Earlier revisions: rev 1 stood the masks upright in a pocket (27 cm off the wall for 50). Rev 2 was a one-piece column
taking masks off the top; a bottom slot in it would have needed a 20 cm bridge, which is why the container is now
open-backed and prints lying on its front.

## Mask size (measured 2026-12-14)

- Outline, folded as packed: a trapezoid, ~246 mm along the long straight edge with the corner tabs lying flat
  (taped after the rev 3 fit ring, sized for 197 mm, came out too narrow), ~97-100 mm deep, ~73-75 mm across the
  narrow edge. Set as `mask_w = 250`, `mask_h = 100`, `mask_top = 74`, with `clear` 5 mm all round: the inside is
  260 x 110 mm, 14 mm wider than a mask, on purpose.
- Thickness: 10 masks ~2 in, so `mask_t = 5.1`; 50 loose = 255 mm. The column is 260 mm inside (255 + 5 mm slack),
  sized for the H2D (`max_bed = 300`); on a 256 mm printer set `max_bed = 254` and the lid squeezes the stack ~6 %.

## Printing

No supports on any part. PETG (PLA can creep on a warm wall), 0.2 mm layers.

- Container: lying on its front (as exported), 264 x 262 mm footprint, 110 mm tall. The slot, notch and window are
  holes in the first layer, and the dovetail flanges at the top overhang at 45 degrees. 5 walls (2.0 mm walls solid).
- Mount: flat on its back, 291 x 273 mm footprint (H2D), 15 mm tall. The channel lips overhang at 45 degrees.
- Lid: flat, top up.
- Print `stl/n95_fit_test.stl` first if you want to check the width before the 350 g container.

## Assembly

The container has no back: the mount plate is its back wall. A 45 degree flange runs up the back edge of each container side wall and slides down a matching channel on the mount until the container floor sits on the mount's ledge. The channels hold it against the wall, the ledge holds it up, and the lid, pinned to the mount's hinge knuckles, closes the top and stops the container lifting out.

![Exploded view: lid and filament pins at the top, container in the middle, mount at the bottom](png/exploded.png)

Top-down slice through the left dovetail at mid-height, with the wall at the bottom of the picture:

![Section through the dovetail joint between the container and the mount](png/section.png)

1. Stick the mount to the wall: 6 Large Command strips (19 x 92 mm) in the guides on its back. Wipe the wall with
   isopropyl alcohol, press each strip for 30 s, wait 1 h before loading.
2. Slide the container down the channels until it sits on the ledge. The mount knuckles are outboard of the channels,
   so the container slides in and out freely while the lid is off.
3. Drop the top brace into the container: long bar at the back against the mount, the two clips over the side walls near the front.
4. Put the lid on, line up the knuckles, and push a ~25 mm piece of 1.75 mm filament into the hinge from each side.
   A dab of glue or a melted end keeps them in.

The brace is there because the printed container's open back lets the 2 mm side walls flex at the top, and a flange leaves its channel once the wall bends ~4.7 mm inward. The lid rests flat on the rim and does not hold the walls. The brace limits that bend to ~0.3 mm per side.

![Top brace (orange) in the container, lid left off](png/brace.png)

Loaded: ~0.7 kg of plastic plus 50 masks, centre of mass ~55 mm off the wall, over a 25 cm tall plate.

## Checked in the model

- The container's footprint swept up the full mount height does not touch the mount (it can slide in).
- The lid swept from 1 to 95 degrees does not touch the mount or the container; it rests on the rim when closed.
- Dovetail: 0.3 mm clearance all round (`dt_clr`).
- Printed test slices (rev 3): the dovetail slides well at 0.3 mm and the 1.75 mm filament pin fits the 2.0 mm hole.
  The rev 4 fit ring fits a mask. The printed container flexes out of the channels at the top, hence the brace.
- Top brace: does not touch the container, the mount or a centred mask in the model. The lid rests on its clips, which lifts
  the lid's front edge ~1.3 mm. Not yet printed.
