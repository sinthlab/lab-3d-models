#!/bin/zsh
# Builds every STL and a preview PNG of each part. Run from this folder.
set -e
mkdir -p stl png
S=gopro_mounts.scad
for n in tap insert hex; do
  openscad -o stl/qs29_gopro_$n.stl   -D 'part="qs29"'    -D "nut_style=\"$n\"" $S
  openscad -o stl/rail15_gopro_$n.stl -D 'part="rail_15"' -D "nut_style=\"$n\"" $S
done
# Fit frame at the measured size (scad defaults)
openscad -o stl/qs29_fit_test_39.6x42_t7.stl -D 'part="fit_test"' $S
for g in 3.1 3.3 3.5; do
  openscad -o stl/test_buckle_gap_$g.stl -D 'part="buckle_test"' -D "gp_gap=$g" $S
done
# Pan-tilt rail mount: one link fits both bases
openscad -o stl/pan_base_post.stl -D 'part="pan_base"' -D 'pan_axis="along"'  $S
openscad -o stl/pan_base_rail.stl -D 'part="pan_base"' -D 'pan_axis="across"' $S
openscad -o stl/pan_link.stl      -D 'part="pan_link"' $S
V=$(mktemp -t pan_view).scad
cat > $V <<SCAD
include <$PWD/$S>
part = "none";
rotate([90, 0, 0]) pan_assembly();   // post standing up
SCAD
openscad -o png/pan_assembly.png --imgsize=900,800 --camera=0,-20,20,72,0,300,330 -D 'pan_yaw=40' -D 'cam_tilt=15' $V
rm -f $V
for p in qs29 rail_15 fit_test buckle_test pan_base pan_link; do
  openscad -o png/$p.png -D "part=\"$p\"" --imgsize=1200,900 --camera=0,0,8,55,0,35,150 --render=true --backend=manifold $S
done
