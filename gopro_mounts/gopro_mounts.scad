// GoPro (Hero 10, standard 2-finger) adapters
//   part = "qs29"      : Vanguard QS-29 replacement quick-release plate with a GoPro 3-prong buckle
//   part = "fit_test"  : QS-29 plate outline only (open frame), to check the fit in the head before the real print
//   part = "rail_15"   : GoPro 3-prong buckle for 1.5" (15-series) 80/20 / Faztek T-slot, 2 x 5/16-18 bolts
//
// Units: mm. Print flat on the bed exactly as modelled (prongs pointing up), no supports.
// Build all STLs with:  ./build.sh
//
// QS-29 pocket measured on the head (2026-12-08): 42 mm along the jaws; fixed jaw -> latch 40.8 mm at the corners
// but only 39.6 mm where the open latch sticks into the pocket; ~7 mm deep. The plate uses 39.6 so it drops in
// with the latch open; the latch then pushes it against the fixed jaw, so the corner gap does not matter.

part = "qs29";          // "qs29" | "fit_test" | "rail_15" | "buckle_test"

/* ---------- GoPro 3-prong buckle (mates with the 2 fingers on the camera) ---------- */
gp_prong_t   = 3.0;     // thickness of each prong
gp_gap       = 3.3;     // gap between prongs (camera fingers are ~3.0 mm)
gp_r         = 7.5;     // outer radius of the rounded prong tips
gp_hole_d    = 5.4;     // M5 thumbscrew clearance
gp_hole_z    = 11.0;    // hole centre above the base surface (gives the camera body room to tilt)
gp_web_z     = 2.5;     // solid web between prongs up to this height (camera fingers swing above it)
gp_nut_af    = 8.4;     // M5 hex nut across flats + clearance (nut_style = "hex")
gp_tap_d     = 4.3;     // pilot hole the M5 thumbscrew cuts its own thread into (nut_style = "tap")
gp_insert_d  = 6.4;     // M5 heat-set insert hole, e.g. CNC Kitchen M5 short (nut_style = "insert")
gp_insert_l  = 6.0;
gp_boss_d    = 13.0;
gp_boss_h    = 4.5;
nut_style    = "tap";   // "tap" = no nut, screw threads into the plastic | "insert" = brass heat-set insert | "hex" = M5 nut pocket
gp_angle     = 0;       // rotate the buckle about Z; 0 = screw axis runs along X (across the clamp jaws)

/* ---------- Vanguard QS-29 plate ---------- */
qs_base      = [39.6, 42.0];   // footprint at the bottom face. X = fixed jaw -> latch (too long at 42), Y = along the jaws (42 fits)
qs_top       = [35.6, 38.0];   // top face after the bevel
qs_h         = 7.0;            // total plate thickness = measured pocket depth
qs_bevel_h   = 2.5;            // height of the bevelled band at the top edge (the clamp lips bear on it)
qs_corner_r  = 2.0;            // vertical corner radius
qs_fit       = 0.15;           // clearance taken off every side for printing

/* ---------- 1.5" (15-series) T-slot base ---------- */
rail_w       = 38.1;           // 1.5"
rail_len     = 64.0;           // along the rail
rail_t       = 7.0;            // plate thickness under the bolt heads
slot_open    = 8.13;           // 15-series slot opening = 0.320"
rail_key     = false;          // key under the base that drops into the slot. Off: it sits on the bed and leaves the
                               // rest of the base overhanging, so it only prints with supports. The base is rail-width, so line up the edges.
key_w        = 7.8;
key_h        = 1.6;
key_len      = 32.0;           // one key in the middle, clear of the bolt holes
bolt_d       = 8.5;            // 5/16" clearance
bolt_pitch   = 48.0;           // centre-to-centre along the rail

$fn = 72;
eps = 0.01;

/* ================= modules ================= */

module rrect(size, r) {
    offset(r) square([size[0] - 2*r, size[1] - 2*r], center = true);
}

// Truncated, bevelled QS plate body
module qs_body() {
    b = qs_base - [2*qs_fit, 2*qs_fit];
    t = qs_top  - [2*qs_fit, 2*qs_fit];
    hull() {
        linear_extrude(qs_h - qs_bevel_h) rrect(b, qs_corner_r);
        translate([0, 0, qs_h - eps]) linear_extrude(eps) rrect(t, qs_corner_r);
    }
}

// GoPro 3-prong buckle standing on z = 0, screw axis along X
module gopro_buckle() {
    w = 3*gp_prong_t + 2*gp_gap;
    difference() {
        union() {
            for (i = [0:2]) {
                x = -w/2 + i*(gp_prong_t + gp_gap);
                translate([x, 0, 0]) rotate([90, 0, 90])
                    linear_extrude(gp_prong_t) prong_profile();
            }
            // web between prongs + flared root for strength
            translate([-w/2, -gp_r, 0]) cube([w, 2*gp_r, gp_web_z]);
            hull() {
                translate([-w/2 - 1.5, -gp_r - 2, 0]) cube([w + 3, 2*gp_r + 4, eps]);
                translate([-w/2, -gp_r, 0]) cube([w, 2*gp_r, gp_web_z]);
            }
            translate([w/2 - eps, 0, gp_hole_z]) rotate([0, 90, 0])
                    hull() {
                        cylinder(d = gp_boss_d, h = gp_boss_h);
                        translate([gp_hole_z - 0.01, 0, 0]) cylinder(d = gp_boss_d, h = gp_boss_h); // run boss down to the base
                    }
        }
        // screw hole: clearance through the first two prongs (all the way through for the nut and insert styles)
        x_far = w/2 - gp_prong_t;      // inner face of the far prong
        x_out = w/2 + gp_boss_h;       // outer face of the boss
        translate([-w/2 - 5, 0, gp_hole_z]) rotate([0, 90, 0])
            cylinder(d = gp_hole_d, h = (nut_style == "tap" ? x_far + w/2 + 5 : w + 20));
        if (nut_style == "tap")        // far prong + boss: ~7.5 mm of plastic for the screw to thread into
            translate([x_far - 1, 0, gp_hole_z]) rotate([0, 90, 0]) cylinder(d = gp_tap_d, h = 20);
        if (nut_style == "insert")     // pressed in from the outside with a soldering iron
            translate([x_out - gp_insert_l, 0, gp_hole_z]) rotate([0, 90, 0]) cylinder(d = gp_insert_d, h = gp_insert_l + 1);
        if (nut_style == "hex")
            translate([w/2 + 0.3, 0, gp_hole_z]) rotate([0, 90, 0])
                cylinder(d = gp_nut_af / cos(30), h = gp_boss_h + 1, $fn = 6);
    }
}

module prong_profile() {
    hull() {
        translate([0, gp_hole_z]) circle(r = gp_r);
        translate([-gp_r, 0]) square([2*gp_r, eps]);
    }
}

module label(txt, size = 4, depth = 0.6) {
    linear_extrude(depth + eps)
        text(txt, size = size, font = "Liberation Sans:style=Bold", halign = "center", valign = "center");
}

/* ================= parts ================= */

module qs29_gopro() {
    difference() {
        qs_body();
        translate([0, -qs_top[1]/2 + 5, qs_h - 0.6]) label("QS29", 3.5);
    }
    translate([0, 0, qs_h - eps]) rotate([0, 0, gp_angle]) gopro_buckle();
}

module qs29_fit_test() {
    b = qs_base - [2*qs_fit, 2*qs_fit];
    difference() {
        qs_body();
        // open the middle so it prints in minutes, keep a cross bar for the label
        for (s = [-1, 1])
            translate([0, s*(b[1]/4 + 1), -1])
                linear_extrude(qs_h + 2) rrect([b[0] - 14, b[1]/2 - 11], 2);
        translate([0, 0, qs_h - 0.6])
            label(str(qs_base[0], "x", qs_base[1], " t", qs_h), 3.2);
    }
}

module rail15_gopro() {
    difference() {
        union() {
            translate([0, 0, rail_t/2]) cube([rail_w, rail_len, rail_t], center = true);
            if (rail_key)
                translate([0, 0, -key_h/2 + eps]) cube([key_w, key_len, key_h], center = true);
        }
        for (s = [-1, 1])
            translate([0, s*bolt_pitch/2, -key_h - 1]) cylinder(d = bolt_d, h = rail_t + key_h + 2);
        translate([0, -bolt_pitch/2 + 10.5, rail_t - 0.6]) label("15", 3.5);
    }
    translate([0, 0, rail_t - eps]) rotate([0, 0, gp_angle]) gopro_buckle();
}

// Buckle on a small base: checks the camera-finger gap and the self-tapped thread before printing a full plate
module buckle_test() {
    difference() {
        translate([2, 0, 1.5]) cube([30, 32, 3], center = true);
        translate([0, -13, 3 - 0.6]) label(str("gap ", gp_gap), 3.2);
    }
    translate([0, 0, 3 - eps]) gopro_buckle();
}

if (part == "qs29")          qs29_gopro();
else if (part == "buckle_test")   buckle_test();
else if (part == "fit_test") qs29_fit_test();
else if (part == "rail_15")  rail15_gopro();
