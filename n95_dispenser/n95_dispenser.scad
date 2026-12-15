// Gravity-feed wall dispenser for Kimtech 53358 N95 pouch respirators (the whole loose 50-pack). Rev 3, three parts:
//   MOUNT     : flat plate stuck to the wall with Command strips. Carries a ledge the container sits on, two dovetail
//               channels the container slides down into, and the hinge knuckles for the lid.
//   CONTAINER : open-backed column (the mount plate is its back). Masks lie flat, long straight edge to the front.
//               Pull the bottom mask out through the full-width slot at the bottom of the front wall; the stack drops.
//               A finger notch above the slot and a thumb cut in the floor let you pinch the bottom mask. A window up
//               the front shows how many are left.
//   LID       : hinged on the mount, rests on the container rim. Open it to refill; it swings back to ~95 degrees
//               and leans on the wall. Hinge pin: two pieces of 1.75 mm filament, pushed in from each side.
//
// Assembly: slide the container down the channels onto the ledge, then fit the lid and push in the pins. The mount
// knuckles sit outboard of the channels, clear of the container's path, so it slides in and out with the mount on the
// wall; the lid knuckle spans the container and must come off first (pull the pins).
//
// Printing, no supports anywhere (use the *_print parts, already oriented):
//   container: lying on its FRONT, so the slot, notch and window are holes in the first layer (nothing bridges) and
//              the dovetail flanges overhang at 45 degrees.
//   mount:     flat on its back; the channel lips overhang at 45 degrees; the knuckles lie along the bed.
//   lid:       flat, top up.
//
// (Rev 1 stood the masks upright in a pocket: 27 cm off the wall for 50. Rev 2 was a one-piece column taking masks
// off the top; a bottom slot in it would have needed a 20 cm bridge.)
//
// Units: mm. Coordinates (as used): X across, Y out from the mount plate's front face (Y = 0) into the room, Z up from
// the container floor's underside. Build all STLs with:  ./build.sh
//
// Mask measured 2026-12-14, folded as packed with the straps tucked inside: a trapezoid, ~246 mm along the long
// straight edge with the corner tabs lying flat (taped after the rev 3 fit ring came out too narrow), ~97-100 mm
// deep, ~73 mm across the narrow edge; 10 masks ~2 in (51 mm) thick.

part = "assembly";   // "assembly" | "container" | "mount" | "lid" | "masks" | "fit_test"
                     // | "brace" | "container_print" | "mount_print" | "lid_print" | "brace_print"
                     // | "test_dovetail_mount" | "test_dovetail_container" | "test_hinge_mount" | "test_hinge_lid"
                     //   (30 mm slices of the real parts, oriented for printing: check the slide fit and the pin)

/* ---------- masks ---------- */
mask_w      = 250;       // long straight edge, corner tabs flat (tape: ~246 mm; rounded up for slack)
mask_h      = 100;       // long edge to narrow edge (measured ~97-100); runs front to back here
mask_top    = 74;        // narrow edge width (measured ~73)
mask_tab    = 20;        // length of the straight corner tabs before the sides slope in
mask_n      = 50;        // the whole bag
mask_t      = 5.1;       // measured: 10 masks ~2 in, loosely stacked (they settle under their own weight)
clear       = 5;         // gap all round the mask so it drops without catching
stack_slack = 5;         // extra column height over a loose stack of mask_n
max_bed     = 300;       // longest print dimension allowed (Bambu H2D: 325 x 320 x 325; 256 on X1/P1/A1)

/* ---------- container ---------- */
wall        = 2.0;       // side and front walls (5 perimeters at 0.4)
floor_t     = 2.4;
corner_r    = 5;         // front vertical corners
slot_h      = 9;         // dispensing slot height above the floor: ~2 settled masks. Lower it if two come out at once
notch_w     = 60;        // finger notch above the slot, centred
notch_h     = 28;
notch_r     = 10;
thumb_w     = 50;        // thumb cut in the front of the floor, 45 degree sides
thumb_d     = 20;
view_w      = 30;        // level window up the front
view_gap    = 15;        // solid wall between the notch and the window
view_top    = 25;        // solid wall above the window

/* ---------- dovetail (container flange in mount channel) ---------- */
dt_w        = 5;         // flange sticks out this far past the side wall, 45 degree face
dt_flat     = 1.2;       // straight part of the flange next to the plate
dt_clr      = 0.3;       // sliding clearance
ch_wall     = 8;         // channel wall outside the flange (also the length of each mount knuckle)

/* ---------- mount ---------- */
mount_t     = 3.0;       // plate thickness
ledge_h     = 3.0;       // ledge under the container floor
ledge_d     = 12;        // how far the ledge reaches under the floor

/* ---------- hinge and lid ---------- */
hinge_r     = 3.5;       // knuckle radius
hinge_gap   = 0.4;       // clearance knuckle-to-plate and knuckle-to-rim
pin_d       = 2.0;       // hole for 1.75 mm filament as the pin
kn_gap      = 0.5;       // end gap between mount and lid knuckles
lid_t       = 2.4;
lid_front   = 6;         // lid overhangs the front by this much, to lift it
lid_angle   = 0;         // preview only: 0 closed, ~95 open against the wall

/* ---------- top brace (drop-in, keeps the side walls from bending inward out of the channels) ---------- */
br_h        = 12;        // height; its underside is the print bed face
br_bar      = 4;         // back bar thickness, front to back
br_arm      = 2.4;       // side arm thickness
br_clr      = 0.3;       // gap to the container wall, each face
br_gus      = 25;        // corner gusset legs (the mask is narrow at the back, so there is room)
br_y1       = 105;       // front end of the arms
br_clip_y   = 75;        // the clips over the rim run from here to br_y1. Keep them far from the hinge: the lid rests on them
br_clip_t   = 0.8;       // clip thickness on top of the rim (lifts the lid's front edge ~1 mm)
br_leg      = 2.0;       // clip leg outside the wall

/* ---------- Command strip guides on the mount's back ---------- */
strip_w     = 19;        // Large Command strip
strip_l     = 72;        // adhesive part only (92 with the tab)
strip_n     = 3;         // per row; two rows
groove_w    = 0.8;
groove_d    = 0.4;

test_h      = 30;        // height of the test slices
test_d      = 25;        // depth of the container test slice (side wall + flange)

$fn = 64;
eps = 0.01;

/* ---------- derived ---------- */
in_w   = mask_w + 2*clear;
in_d   = mask_h + 2*clear;
out_w  = in_w + 2*wall;
out_d  = in_d + wall;
ch_w   = dt_w + dt_clr + ch_wall;               // channel block width outside each container side
hinge_stack = hinge_gap + 2*hinge_r;
out_h  = min(floor_t + mask_n*mask_t + stack_slack, max_bed - ledge_h - hinge_stack);
in_h   = out_h - floor_t;
ya     = hinge_gap + hinge_r;                   // hinge axis
za     = out_h + hinge_gap + hinge_r;
mx0    = -ch_w;                                 // mount extents
mx1    = out_w + ch_w;
mz0    = -ledge_h;
mz1    = za + hinge_r;
lid_y0 = ya + hinge_r + kn_gap;                 // lid plate starts here, in front of the knuckle
fl_out = dt_w + dt_clr;                          // flange + clearance outside each container side
kx0    = -fl_out;                                // lid knuckle spans kx0..kx1; mount knuckles are outboard of it
kx1    = out_w + fl_out;

/* ================= helpers ================= */

module xcyl(x0, x1, r) { translate([x0, ya, za]) rotate([0, 90, 0]) cylinder(r = r, h = x1 - x0); }
module pin_hole() { translate([mx0 - 1, ya, za]) rotate([0, 90, 0]) cylinder(d = pin_d, h = mx1 - mx0 + 2); }

module front_round_box(x0, x1, y0, y1, z0, h, r) {
    // box with square back corners and rounded front vertical corners
    hull() {
        translate([x0, y0, z0]) cube([x1 - x0, eps, h]);
        for (x = [x0 + r, x1 - r]) translate([x, y1 - r, z0]) cylinder(r = r, h = h);
    }
}

function flange_l() = [[0, 0], [-dt_w, 0], [-dt_w, dt_flat], [0, dt_flat + dt_w]];
function flange_r() = [for (p = flange_l()) [out_w - p[0], p[1]]];

/* ================= container ================= */

module container() {
    difference() {
        union() {
            front_round_box(0, out_w, 0, out_d, 0, out_h, corner_r);
            linear_extrude(out_h) { polygon(flange_l()); polygon(flange_r()); }
        }
        // cavity, open at the back and the top
        translate([wall, -1, floor_t]) cube([in_w, in_d + 1, in_h + 1]);
        // dispensing slot, full inner width
        translate([corner_r, out_d - wall - 1, floor_t]) cube([out_w - 2*corner_r, wall + 2, slot_h]);
        // finger notch above the slot, level window above that
        translate([0, out_d + 1, 0]) rotate([90, 0, 0]) linear_extrude(wall + 2) {
            hull() {
                translate([(out_w - notch_w)/2, floor_t + slot_h - 1]) square([notch_w, 1]);
                for (x = [(out_w - notch_w)/2 + notch_r, (out_w + notch_w)/2 - notch_r])
                    translate([x, floor_t + slot_h + notch_h - notch_r]) circle(r = notch_r);
            }
            v0 = floor_t + slot_h + notch_h + view_gap + view_w/2;
            v1 = out_h - view_top - view_w/2;
            hull() for (z = [v0, v1]) translate([out_w/2, z]) circle(d = view_w);
        }
        // thumb cut in the floor at the front
        translate([0, 0, -1]) linear_extrude(floor_t + 2)
            polygon([[(out_w - thumb_w)/2, out_d + 1], [(out_w + thumb_w)/2, out_d + 1],
                     [(out_w + thumb_w)/2 - thumb_d - 1, out_d - thumb_d], [(out_w - thumb_w)/2 + thumb_d + 1, out_d - thumb_d]]);
    }
}

/* ================= mount ================= */

module channel(fl, x_out) {
    // block outside one container side, with a 45 degree lip over the flange
    linear_extrude(out_h - mz0) translate([0, 0]) difference() {
        hull() { polygon([[x_out, 0], [x_out, dt_flat + dt_w], [fl[3][0] + (x_out < 0 ? -dt_clr : dt_clr), dt_flat + dt_w],
                          [fl[3][0] + (x_out < 0 ? -dt_clr : dt_clr), 0]]); }
        offset(delta = dt_clr) polygon(fl);
    }
}

module mount_knuckles() {
    for (r = [[mx0, kx0 - kn_gap], [kx1 + kn_gap, mx1]])
        hull() {
            xcyl(r[0], r[1], hinge_r);
            translate([r[0], -mount_t, za - hinge_r]) cube([r[1] - r[0], mount_t, 2*hinge_r]);
        }
}

function strip_x(i) = mx0 + 12 + i * (mx1 - mx0 - 24 - strip_w - 2*groove_w) / (strip_n - 1);
// [x of the groove's left edge, z of the adhesive's bottom, tab direction (-1 down, +1 up)]
strips = concat([for (i = [0 : strip_n - 1]) [strip_x(i), mz0, -1]],
                [for (i = [0 : strip_n - 1]) [strip_x(i), mz1 - strip_l, 1]]);

module strip_guides() {
    for (s = strips) translate([s[0], -mount_t - eps, s[2] < 0 ? s[1] - eps : s[1] - groove_w]) difference() {
        cube([strip_w + 2*groove_w, groove_d + eps, strip_l + groove_w + eps]);
        translate([groove_w, -1, s[2] < 0 ? -1 : groove_w]) cube([strip_w, groove_d + 2, strip_l + 1]);
    }
}

module mount() {
    difference() {
        union() {
            // plate, rounded corners in XZ
            hull() for (x = [mx0 + 5, mx1 - 5], z = [mz0 + 5, mz1 - 5])
                translate([x, 0, z]) rotate([90, 0, 0]) cylinder(r = 5, h = mount_t);
            translate([mx0, -eps, mz0]) cube([mx1 - mx0, ledge_d, ledge_h]);          // ledge
            translate([0, 0, mz0]) { channel(flange_l(), mx0); channel(flange_r(), mx1); }
            mount_knuckles();
        }
        pin_hole();
        strip_guides();
    }
}

/* ================= lid ================= */

module lid() {
    difference() {
        union() {
            front_round_box(0, out_w, lid_y0, out_d + lid_front, out_h, lid_t, corner_r);
            hull() {
                xcyl(kx0, kx1, hinge_r);
                translate([kx0, ya, out_h]) cube([kx1 - kx0, lid_y0 + 5 - ya, lid_t]);   // starts under the axis, so it only rises as the lid opens
            }
        }
        pin_hole();
    }
}

/* ================= top brace ================= */

module brace_side() {                            // left half: x = 0 is the container's outer left face
    xi = wall + br_clr;                          // arm's outer face
    translate([0, 0, out_h - br_h]) {
        translate([xi, 0.5, 0]) cube([br_arm, br_y1 - 0.5, br_h]);
        translate([xi, 0.5, 0]) cube([out_w/2 - xi + eps, br_bar, br_h]);
        linear_extrude(br_h) polygon([[xi, 0.5], [xi + br_arm + br_gus, 0.5], [xi + br_arm + br_gus, 0.5 + br_bar],
                                      [xi + br_arm, 0.5 + br_bar + br_gus], [xi, 0.5 + br_bar + br_gus]]);
        // clip: over the rim and down the outside
        translate([-br_clr - br_leg, br_clip_y, 0]) cube([br_leg, br_y1 - br_clip_y, br_h + br_clip_t]);
        translate([-br_clr - br_leg, br_clip_y, br_h + eps]) cube([br_leg + br_clr + xi + br_arm, br_y1 - br_clip_y, br_clip_t - eps]);
        translate([xi, br_clip_y, 0]) cube([br_arm, br_y1 - br_clip_y, br_h + br_clip_t]);
    }
}

module brace() { brace_side(); translate([out_w, 0, 0]) mirror([1, 0, 0]) brace_side(); }

/* ================= masks, fit test ================= */

module mask_outline() {
    polygon([[0, 0], [mask_w, 0], [mask_w, mask_tab],
             [(mask_w + mask_top)/2, mask_h], [(mask_w - mask_top)/2, mask_h], [0, mask_tab]]);
}

module ghost_masks() {
    t = min(mask_t, in_h / mask_n);              // settled under the lid
    for (i = [0 : mask_n - 1])
        translate([wall + clear, clear + mask_h, floor_t + i*t]) mirror([0, 1, 0])
            linear_extrude(t - 0.5) mask_outline();
}

module fit_test() {
    difference() {
        cube([in_w + 2*wall, in_d + 2*wall, 15]);
        translate([wall, wall, -1]) cube([in_w, in_d, 17]);
    }
}

/* ================= output ================= */

assert(mz1 - mz0 <= max_bed + 0.01, "mount longer than the bed");
assert(kx0 - kn_gap - mx0 >= 6, "mount knuckles too short: raise ch_wall");
assert(2*strip_l + 2*groove_w < mz1 - mz0, "strip rows overlap");

module lid_at(a) { translate([0, ya, za]) rotate([a, 0, 0]) translate([0, -ya, -za]) lid(); }

if (part == "assembly") {
    color("Silver") mount();
    color("SteelBlue") container();
    color("LightSteelBlue") lid_at(lid_angle);
    %ghost_masks();
}
else if (part == "exploded") {             // README picture: parts pulled apart along how they go together
    color("Silver") mount();
    color("SteelBlue") translate([0, 0, 300]) container();
    color("LightSteelBlue") translate([0, 0, 620]) lid();
    color("OrangeRed") for (x = [mx0 - 40, mx1 + 15]) translate([x, ya, za + 620]) rotate([0, 90, 0]) cylinder(d = 1.75, h = 25);
}
else if (part == "section") {              // README picture: top-down slice through one dovetail at mid-height
    color("DimGray") linear_extrude(1) projection(cut = true) translate([0, 0, -out_h/2]) mount();
    color("SteelBlue") translate([0, 0, 1]) linear_extrude(1) projection(cut = true) translate([0, 0, -out_h/2]) container();
    color("Black") translate([0, 0, 3]) {
        translate([-18, 7.2]) text("0.3 mm sliding gap ->", size = 0.9);
        translate([3.5, 10]) text("container side wall", size = 0.9);
        translate([3.5, 3])  text("<- 45 deg flange on the container", size = 0.9);
    }
    color("White") translate([0, 0, 3]) {
        translate([-12.5, 3.2]) text("mount", size = 0.9);
        translate([-12.5, 1.8]) text("channel", size = 0.9);
        translate([3.5, -2.1]) text("mount plate (against the wall)", size = 0.9);
    }
}
else if (part == "container") container();
else if (part == "mount") mount();
else if (part == "lid") lid();
else if (part == "brace") brace();
else if (part == "brace_print") translate([0, 0, -(out_h - br_h)]) brace();                     // as used, underside on the bed
else if (part == "brace_view") {           // README picture: brace in place, lid left off
    color("Silver") mount();
    color("SteelBlue") container();
    color("OrangeRed") brace();
}
else if (part == "masks") ghost_masks();
else if (part == "fit_test") fit_test();
else if (part == "container_print") translate([0, 0, out_d]) rotate([-90, 0, 0]) container();   // front on the bed
else if (part == "mount_print") translate([0, 0, mount_t]) rotate([90, 0, 0]) mount();          // back on the bed
else if (part == "lid_print") translate([0, 0, -out_h]) lid();
// test slices: cut from the real parts at mid-height (dovetail) and at the hinge, printed the same way up
else if (part == "test_dovetail_mount")
    translate([0, 0, mount_t]) rotate([90, 0, 0]) translate([0, 0, -out_h/2])
        intersection() { mount(); translate([mx0 - 1, -mount_t - 1, out_h/2]) cube([40, 20, test_h]); }
else if (part == "test_dovetail_container")
    translate([0, 0, test_d]) rotate([-90, 0, 0]) translate([0, 0, -out_h/2])
        intersection() { container(); translate([-dt_w - 1, -1, out_h/2]) cube([30, test_d + 1, test_h]); }
else if (part == "test_hinge_mount")
    translate([0, 0, mount_t]) rotate([90, 0, 0]) translate([0, 0, -(mz1 - test_h)])
        intersection() { mount(); translate([mx0 - 1, -mount_t - 1, mz1 - test_h]) cube([40, 30, test_h + 1]); }
else if (part == "test_hinge_lid")
    translate([0, 0, -out_h]) intersection() { lid(); translate([kx0 - 1, -1, out_h - 1]) cube([30, 40, 20]); }

echo(str("Container W x D x H = ", out_w, " x ", out_d, " x ", out_h, " mm; holds ", floor(in_h / mask_t),
         " loose / ", mask_n, " settled"));
echo(str("Mount W x H = ", mx1 - mx0, " x ", mz1 - mz0, " mm; out from the wall ", mount_t + out_d + lid_front, " mm"));
echo(str("MOCK={\"ya\":", ya, ",\"za\":", za, ",\"out_w\":", out_w, ",\"out_h\":", out_h, ",\"mx0\":", mx0,
         ",\"mx1\":", mx1, ",\"mz0\":", mz0, ",\"mz1\":", mz1, ",\"mount_t\":", mount_t, "}"));
