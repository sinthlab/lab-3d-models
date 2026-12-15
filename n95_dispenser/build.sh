#!/bin/zsh
# Builds the print STLs, preview PNGs and the HTML mockup. Run from this folder.
set -e
mkdir -p stl png mockup
S=n95_dispenser.scad
M=--backend=manifold
rm -f stl/n95_dispenser.stl                      # rev 2 one-piece column, replaced by the parts below
openscad -o stl/n95_container.stl -D 'part="container_print"' $M $S
openscad -o stl/n95_mount.stl     -D 'part="mount_print"'     $M $S
openscad -o stl/n95_lid.stl       -D 'part="lid_print"'       $M $S
openscad -o stl/n95_top_brace.stl -D 'part="brace_print"'     $M $S
openscad -o stl/n95_fit_test.stl  -D 'part="fit_test"'        $M $S
for t in test_dovetail_mount test_dovetail_container test_hinge_mount test_hinge_lid; do
  openscad -o stl/$t.stl -D "part=\"$t\"" $M $S
done
# previews: preview mode so the ghost masks (%) show
openscad -o png/front.png -D 'part="assembly"' -D 'lid_angle=0'  --imgsize=1400,1050 --camera=105,57,120,62,0,215,1000 --colorscheme=Tomorrow $S
openscad -o png/open.png  -D 'part="assembly"' -D 'lid_angle=95' --imgsize=1400,1050 --camera=105,57,140,55,0,220,1050 --colorscheme=Tomorrow $S
openscad -o png/back.png  -D 'part="mount"'                      --imgsize=1400,1050 --camera=105,0,120,75,0,30,1000  --colorscheme=Tomorrow --render=true $M $S
openscad -o png/exploded.png -D 'part="exploded"' --imgsize=1200,1700 --camera=0,0,0,72,0,235,1000 --viewall --autocenter --colorscheme=Tomorrow $S
openscad -o png/section.png  -D 'part="section"'  --imgsize=1400,560 --projection=o --camera=7.5,4.3,50,0,0,0,55 --colorscheme=Tomorrow $S
openscad -o png/brace.png    -D 'part="brace_view"' --imgsize=1400,1050 --camera=132,50,215,48,0,205,800 --colorscheme=Tomorrow --render=true $M $S
# HTML mockup (orbitable): parts in place, as used
for p in container mount lid masks; do
  openscad -o mockup/$p.stl -D "part=\"$p\"" --export-format binstl $M $S 2>> mockup/log.txt
done
openscad -o mockup/outer.echo -D 'part="lid"' $S 2>/dev/null
python3 -I mockup/build_mockup.py
