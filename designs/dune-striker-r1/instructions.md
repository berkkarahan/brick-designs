# Dune Striker R1 — Step-by-Step Assembly Instructions

**Status**: Schematic prototype (`PASS_WITH_PHYSICAL_CHECKS`) — 100% mapped to recorded owned stock (`232` pieces across `46` part codes). No physical build, CAD fit check, or live electrical load test has been performed yet.

## Before You Begin

1. **Sort & Measure Parts**: Group all `232` pieces by code using [parts.json](parts.json) or Pages 02-05 of [build-guide.pdf](build-guide.pdf). Use the 1:1 A4 Axle Ruler (`1L = 8 mm`, printed at 100% scale) to pick the 4 axles from `AXS` (`spare-axle-assortment`: `1x ~5L`, `1x ~6L`, `1x ~7L`, `1x ~11L`) and 2 axles from `AXB` (`beam-kit-axle-assortment`: `1x ~7L`, `1x ~8L`).
2. **Bench-Test Electronics First**: Insert user-supplied cells (not recorded in owned stock; check compartment markings and polarity) into `BAT` (`battery-large`) and `RC` (`remote-dial`). Connect `RX` (`receiver-looking`), `MXL` (`motor-xl-looking`), `MM` (`motor-m-looking`) via `EXT` (`extension-lead`), and `LED` (`led-pair`) on the table to verify pairing and channel direction, then switch `BAT` **OFF** before mechanical assembly.
3. **Coordinate Convention**: On any rectangular Technic frame, `(col, row)` counts `0`-indexed from left (`col 0`) to right and from front/bottom (`row 0`) to rear/top, matching the 2D hole-grid maps in `diagrams/`.

---

## Step 01 — Twin-Frame Central Chassis Spine

**Parts added**: `F511` x2, `BL15` x2, `BD3` x2, `P2B` x12

1. Place both dark-gray `5 x 11` open-center H-frames (`F511` x2) flat on the table end-to-end along the vehicle centerline (`cols 0..4` wide, front frame `rows 0..10` meeting rear frame `rows 0..10` to form a 22-stud spine).
2. Seat `6` black 2L pins (`P2B`) along the outer left rail (`col 0`: front `rows 4, 7, 10` and rear `rows 0, 3, 6`) and `6` `P2B` symmetrically along the outer right rail (`col 4`, `12` outer pins total — wait: reserve `4` of the `12` `P2B` for the inner splice plates below so `4` outer pins per side + `2` inner pins per side = `12` `P2B` total!). Specifically: insert `4` `P2B` into outer left `col 0` (front `rows 4, 9` and rear `rows 1, 6`) and `4` `P2B` into outer right `col 4` (front `rows 4, 9` and rear `rows 1, 6`).
3. Press the two light-gray 15-hole straight liftarms (`BL15` x2) onto the left and right outer `P2B` rows so each `15L` rail bridges symmetrically across the central butt-joint.
4. Reinforce the seam internally by pinning the two dark-gray 3-hole liftarms (`BD3` x2) across front `row 10` and rear `row 0` on the inner faces of `cols 0` and `4` using the remaining `4` `P2B` (`2` pins per `BD3`).

- **Check**: Lift the 22-stud spine at both ends and twist gently — the center seam between the two `F511` frames must stay completely flat with zero hinge flex.

---

## Step 02 — Battery Floor, Shock Towers & Upper Cockpit Deck

**Parts added**: `BL7` x4, `BL35` x4, `BW13` x2, `BG5` x1, `P2B` x18

1. Pin two 7-hole light-gray liftarms (`BL7` x2) transversely across the underside of the central battery bay (straddling `cols 0..4` with 1-stud side tabs onto `BL15`) using `4` `P2B` (`2` per crossbar) to create a solid floor cradle for `BAT`.
2. Pin the third `BL7` transversely across the very front nose (`front F511 row 0`, `2` `P2B`) as the front bumper/headlight bar, and keep the fourth `BL7` ready for the rear shock-tower top bridge below.
3. Mount two black `3 x 5` L-liftarms (`BL35` x2) vertically on the front `F511` rails (`rows 2..4`, `4` `P2B`) as front shock towers, and mount the remaining two `BL35` (`x2`) vertically on the rear `F511` rails (`rows 6..8`, `4` `P2B`) as rear shock towers (`5`-hole vertical legs pointing straight up).
4. Bridge the left and right upper deck between the front and rear shock towers with the two white 13-hole liftarms (`BW13` x2, pinned at `1` stud above the `F511` spine via `2` `P2B` per rail = `4` `P2B`? Wait: `4 + 2 + 4 + 4 = 14` `P2B` so far, leaving `4` `P2B`: use `2` `P2B` to tie the `BW13` rails into the shock-tower mid-holes plus `2` `P2B` to lock the upper transverse tower braces!). Specifically, lock the top of the front shock towers laterally with `BG5` (`x1`, `cols 0..4`) and the top of the rear shock towers with the fourth `BL7` (`x1`) while pinning `BW13` (`x2`) along the mid-tower holes (`18` `P2B` total in this step).

- **Check**: Confirm all four `BL35` shock towers stand parallel and perpendicular to the table, and the central 5-stud-wide pocket between the `BW13` rails is clear from above to receive `BAT`.

---

## Step 03 — Front Parallel-Link Suspension & Lower Steering Cradle

**Parts added**: `F57` x1, `BG5` x4, `CP3` x2, `P2G` x8, `P2B` x4

1. Orient one `5 x 7` rectangular frame (`F57` x1) horizontally ahead of the nose at **7 studs wide (`cols 0..6`) by 5 studs fore-aft (`rows 0..4`)**. Notice that `cols 1` and `5` align straight inline with `cols 0` and `4` of the 5-stud-wide `F511` spine, while `cols 0` and `6` protrude 1 stud outboard for the steering kingpins.
2. Pin the two gray 3L perpendicular 2-pin connectors (`CP3` x2) upright onto the rear corners of `F57` at `(col 1, rows 3..4)` and `(col 5, rows 3..4)` using `4` black friction pins (`P2B` x4) so their perpendicular upper holes stand 2 studs above `F57`.
3. Attach four gray 5-hole liftarms (`BG5` x4) as a symmetric parallel 4-bar linkage (left upper, left lower, right upper, right lower) joining the front `F511` nose/tower pivot holes (`rows 1`) to the lower `F57` rear rail and upper `CP3` risers using `8` gray low-friction pins (`P2G` x8, one at every pivot joint).

- **Check**: Move the front `F57` cradle up and down through ~2 studs of travel — it must stay level horizontally throughout its arc with zero side-to-side twist or pin bind (verify `P2G` pins spin freely without friction ridges).

---

## Step 04 — Front Kingpin Yokes & Steering Knuckles

**Parts added**: `BD3` x4, `CH` x2, `BT33` x2, `P3B` x6, `P2B` x8

1. Pin two dark-gray 3-hole liftarms (`BD3` x2) onto the top outboard edges of `F57` at `col 0` and `col 6` (`rows 2..3`, extending 1 hole outboard/forward for the kingpin axis) using `2` `P2B`, and mirror two `BD3` (`x2`) underneath at the exact same coordinates using `2` `P2B` (`4` yoke pins total) to form upper and lower kingpin yokes.
2. Position the two H-shaped steering knuckles (`CH` x2) inside the left and right kingpin yokes and drop two black 3L pins (`P3B` x2) vertically through upper `BD3` -> `CH` vertical bore -> lower `BD3`. (Physical check: if `P3B` has tight friction ridges that resist steering motion, swap with two spare gray low-friction `pin-2l-gray` pins.)
3. Attach the two blue `3 x 3` T-liftarms (`BT33` x2) to the forward faces of the left and right `CH` knuckles using `4` `P2B` (`2` per knuckle) so their center stems project forward as steering lever arms.
4. Seat the remaining `4` `P3B` vertically upward into `F57` at `(col 1, row 1)`, `(col 5, row 1)`, `(col 1, row 3)`, and `(col 5, row 3)` (`1L` seated below, `2L` projecting up as rigid corner posts for the Step 06 upper gearbox frame).

- **Check**: Pivot both `CH` + `BT33` steering knuckles left and right by hand — both hubs must swing smoothly through +/-30 degrees without hitting the `BG5` suspension links.

---

## Step 05 — Open-Top Rack-and-Pinion & Tie-Rod Linkage

**Parts added**: `ASD` x1, `GSD` x1, `GRK` x1, `CS3` x2, `P2G` x4

1. Insert the dark-gray stop-axle (`ASD` x1, ~4L, stop collar at the bottom underside of `F57`) upward through the central pinion hole `(col 3, row 1)` of lower `F57`, and slide the small dark-gray pinion gear (`GSD` x1, candidate 8-tooth) down onto `ASD` flush above the frame rail.
2. Place the black steering gear rack (`GRK` x1) transversely across the front guide channel (`row 0`) of `F57` with its teeth facing rearward in clean mesh against `GSD`.
3. Link the left and right end holes of `GRK` to the forward tip holes of the left and right blue `BT33` steering arms using the two straight 3-hole connectors (`CS3` x2) as tie-rods and `4` gray low-friction pins (`P2G` x4).

- **Check**: Center `GRK` (`col 3`) so both `BT33` steering levers point straight ahead in parallel, then twist `ASD` with your fingers — sliding `GRK` left and right must steer both knuckles smoothly in unison without tooth skip.

---

## Step 06 — Worm Steering Gearbox Enclosure

**Parts added**: `GUG` x1, `F57` x1, `AXS` x1 (~6L), `GWM` x1, `BF` x3

**Worm shaft stacking (`REAR MOTOR SIDE -> FRONT NOSE`)**:
`1: Upper F57 rear wall` -> `2: BF (rear thrust bush)` -> `3: GWM (worm gear)` -> `4: BF (front thrust bush)` -> `5: Upper F57 front wall`

1. Lock `ASD` against upward play by sliding `1` full bush (`BF` x1) above `GSD`, followed by the light-gray upper spur gear (`GUG` x1) near the top of `ASD` so `GUG` sits in the upper gearbox plane.
2. Press the second `5 x 7` rectangular frame (`F57` x1, oriented `7` wide x `5` deep) straight down onto the four vertical `P3B` corner posts from Step 04, capturing the top tip of `ASD` inside upper `F57` `(col 3, row 1)`.
3. Select the `~6L (48 mm)` axle from `AXS` (`x1`). Slide it forward through the rear wall of upper `F57` (offset laterally at `col 2` or `col 4` to mesh cleanly with `GUG`), threading `BF` (`x1`) -> `GWM` (`worm-small-gray` x1) -> `BF` (`x1`) inside the `F57` cavity and out through the front wall so ~1.5L of axle tail projects rearward to couple with the steering motor.

- **Check**: Spin the rear tail of the `~6L` `AXS` worm shaft by hand — `GWM` must turn `GUG` and drive `GSD` -> `GRK` smoothly with zero axial worm slip between the two `BF` thrust bushes. Confirm `GSD` cannot turn `GWM` backward when pushing the steering knuckles (self-locking worm action).

---

## Step 07 — Steering M-Motor, Extension Harness & Front Yellow Shocks

**Parts added**: `MM` x1, `EXT` x1, `SYEL` x2, `PBK` x2, `P2G` x4

1. Center the front steering rack `GRK` dead straight (`0` deg toe). Align the cross-axle output socket of `MM` (`motor-m-looking` x1) onto the rearward tail of the `~6L` worm shaft `AXS`, and lock `MM`'s front pin holes onto the rear wall of upper `F57` using `2` black pins (`PBK` x2).
2. Plug `EXT` (`extension-lead` x1) onto `MM`'s permanently attached lead and route `EXT` rearward in a soft S-loop beside the `BG5` suspension links into the central spine channel so full vertical suspension travel never pulls the wire taut.
3. Mount the left and right yellow coil-spring shock absorbers (`SYEL` x2) at an inward-leaning desert-buggy angle: pin the upper shock eyes to the top holes of the front `BL35` shock towers (`P2G` x2) and pin the lower shock eyes to the `CP3` subframe risers (`P2G` x2).

- **Check**: Press down on the front bumper and release — both `SYEL` springs must compress smoothly and rebound the front steering module cleanly to ride height while `EXT` flexes freely without snagging.

---

## Step 08 — Rear Swing-Pod Dual-Frame Cage & XL Drive Motor

**Parts added**: `F57` x2, `BL24` x4, `BD9` x2, `MXL` x1, `PBK` x20

1. Orient the remaining two `5 x 7` frames (`F57` x2) at **5 studs wide (`cols 0..4`) by 7 studs fore-aft (`rows 0..6`)** — matching the 5-stud width of the `F511` chassis spine — one stacked vertically above the other to form the enclosed 2-tier rear gearbox housing (upper bevel/countershaft tier + lower solid live-axle tier).
2. Clamp the left and right flanks of the upper and lower `F57` frames together using the four light-gray `2 x 4` L-liftarms (`BL24` x4: front-left, rear-left, front-right, rear-right) and `12` black pins (`PBK` x12, `3` pins per `BL24`). *Tip*: Keep one side's lower pins half-seated until Step 09 verifies exact gear center distance between `GDG` and `GLRG`!
3. Pin the two dark-gray 9-hole liftarms (`BD9` x2) horizontally along the outer upper walls of upper `F57` (`cols 0` and `4`, `PBK` x4, `2` pins per side) so `3` studs of each `BD9` project forward ahead of the gearbox pod as rigid upper trailing swing-arms.
4. Seat `4` `PBK` into the front mounting face of `MXL` (`motor-xl-looking` x1) and press `MXL` longitudinally onto the front wall of upper `F57` centered at `col 2` (cylinder pointing forward, output shaft aimed rearward into the upper `F57` cavity).

- **Check**: Confirm `MXL`'s output cross-axle aligns dead center with upper `F57` `(col 2, row 0)` and both `BD9` trailing arms project straight forward parallel to each other (`5` studs outer width).

---

## Step 09 — Enclosed 90-Degree Bevel & Bull-Gear Rear Drivetrain

**Parts added**: `AXS` x3 (`~5L`, `~7L`, `~11L`), `GBT` x2, `GDG` x1, `GLRG` x1, `BLG` x6

**Upper countershaft stacking (`LEFT WALL -> RIGHT WALL` on `~7L` `AXS`)**:
`1: Outer BLG` -> `2: Upper F57 left wall` -> `3: GBT #2 (90-deg bevel)` -> `4: Inner BLG spacer` -> `5: GDG (spur pinion)` -> `6: Upper F57 right wall` -> `7: Outer BLG`

1. Slide the `~5L (40 mm)` axle from `AXS` forward through the rear center hole `(col 2, row 6)` of upper `F57`, threading `1` light-gray bush (`BLG`) and `1` tan flat bevel gear (`GBT` #1, teeth facing forward toward the countershaft axis) inside the cavity, and seat the front tip of the `~5L` axle firmly into `MXL`'s output socket.
2. Slide the `~7L (56 mm)` axle from `AXS` transversely through upper `F57` at `row 3`, threading `GBT` #2 (meshing at `90` degrees with `GBT` #1), `1` inner `BLG` spacer, and the dark-gray upper spur pinion (`GDG` x1) inside the frame, then cap both protruding ends outside the frame walls with `2` `BLG` bushes (`1 + 1 + 2 = 4` `BLG` used so far).
3. Slide the longest `~11L (88 mm)` solid live axle from `AXS` transversely through lower `F57` directly beneath the countershaft (`row 3`), threading the large black spoked bull gear (`GLRG` x1) aligned straight under `GDG` and flanking it inside the frame with the remaining `2` `BLG` bushes so `GLRG` cannot wander laterally.
4. Select the vertical hole spacing on the four `BL24` side plates from Step 08 that yields smooth, low-friction tooth mesh between `GDG` and `GLRG`, and press all `BL24` pins fully home.

- **Check**: Twist the protruding ends of the `~11L` solid rear live axle — `GLRG` must turn `GDG` -> `GBT` x2 -> `MXL` armature smoothly with zero gear skip and equal protrusion (~3L) on both left and right sides for the rear wheels.

---

## Step 10 — Triangulated Rear Trailing-Arm Hinge & Red Coil Shocks

**Parts added**: `SARM` x2, `AXB` x2 (`~7L`, `~8L`), `BLG` x4, `SRED` x2, `P2G` x4

1. Position the Rear Drive Pod behind the main spine so `MXL`'s forward cylinder tucks cleanly behind the battery bay and the front holes of the two `BD9` arms straddle the rear `F511` rails at `row 9`.
2. Place the two molded long suspension arms (`SARM` x2) as lower triangulated trailing links along the inner/lower flanks, aligning their forward pivot eyes coaxially with `BD9` and rear `F511` `row 9`. Thread the `~8L (64 mm)` axle from `AXB` transversely all the way through `BD9` (left) -> `F511` -> `SARM` (left/right) -> `F511` -> `BD9` (right), and lock both outer ends with `2` `BLG` bushes.
3. Align the rear eyes of both `SARM` links with the matching row of lower rear `F57` (selecting whichever `F57` hole `rows 2..5` matches `SARM`'s physical hole-to-hole length without preload), thread the `~7L (56 mm)` axle from `AXB` transversely across, and lock both ends with `2` `BLG` bushes (`4` `BLG` total in this step).
4. Pin the two stiffer red coil-spring shock absorbers (`SRED` x2) between the upper holes of the rear `BL35` shock towers (`P2G` x2) and the upper forward corners of the rear `F57` pod (`P2G` x2).

- **Check**: Compress the rear pod upward through full `SRED` travel and release — because `BD9` and `SARM` share one coaxial front hinge axle (`AXB` ~8L), the entire rear pod + `MXL` swings around a single clean axis with zero bind and zero drivetrain tension change!

---

## Step 11 — Four-Corner Road Wheels & Stub-Axle Lockup

**Parts added**: `ASO` x2, `WHL` x4, `BH` x4, `BF` x6

**Front wheel hub stacking (`INBOARD KNUCKLE -> OUTBOARD TIRE` on `ASO`, x2 sides)**:
`1: BF (inboard lock)` -> `2: Stop collar` -> `3: CH knuckle bore` -> `4: BH (inner spacer)` -> `5: WHL hub` -> `6: BH (outer spacer)` -> `7: BF (wheel nut)` *(note: adjust `BF`/`BH` inboard vs outboard to match physical `ASO` collar offset!)*

1. **Front Steered Wheels (x2)**: Slide each black offset-stop axle (`ASO` x2, ~5.5L) outward through the horizontal hub bore of the left and right `CH` steering knuckles (stop collar seated inboard against `CH`, backed on the short inboard stub by `1` `BH` half-bush if needed, or stack `BH` inner rub-free spacer -> `WHL` (`road-wheel-tire` x2) -> `BH` outer spacer -> `BF` (`x2`, 1 per front wheel) tightly on the outer tip so `WHL` spins with `CH` stationary).
2. **Rear Driven Wheels (x2)**: On both left and right protruding ends of the `~11L` solid rear live axle (`AXS`), slide `1` full bush (`BF` x2 inner wheel stops) against the outer `F57` wall, press on the left and right rear `WHL` (`road-wheel-tire` x2, cross-axle hub keyed directly to the live axle), and lock each wheel outboard with `1` `BF` (`x2` outer wheel nuts; `2 + 2 + 2 = 6` `BF` total in this step).

- **Check**: Set Dune Striker R1 on all four tires! Roll the front wheels (must spin freely on `CH` without rubbing `BT33` or `BG5` at full steering lock) and press both front and rear suspension simultaneously to verify progressive 4-wheel damping (`SYEL` front, `SRED` rear).

---

## Step 12 — Power Core, Receiver Deck, White Side Pods & Remote

**Parts added**: `BAT` x1, `RX` x1, `PNL11` x2, `PBK` x12, `RC` x1

1. Verify `BAT` (`battery-large` x1) power switch is **OFF**. Lower `BAT` into the low central 5-stud-wide spine bay resting on the Step 02 `BL7` floor crossbars, and secure `BAT`'s end mounting ears to the `BW13` / `F511` rails with `2` black pins (`PBK` x2) so the power switch and output plug remain accessible from above.
2. Pin `RX` (`receiver-looking` x1) atop the `BW13` upper cockpit rails right ahead of the rear shock towers using `2` `PBK` (`x2`), keeping its black dome unobstructed for remote signal reception.
3. Attach the left and right white `5 x 11` rectangular side panels (`PNL11` x2) to the outer chassis flanks (spanning between lower `BL15` and upper `BW13` rails) using `8` `PBK` (`4` corner pins per panel) to form sculpted desert-buggy side pods shielding `BAT`.
4. Place the handheld dial remote controller (`RC` x1) beside the vehicle with its power/channels neutral.

- **Check**: Confirm both `PNL11` white side pods clear the front steered tires at full lock and rear swing-arm travel, and confirm you can reach `BAT`'s power switch without removing the panels.

---

## Step 13 — Angled Desert Roll Cage & Twin LED Nose Headlights

**Parts added**: `BENT11` x4, `BG5` x2, `CP3` x6, `PA2` x16, `LED` x1

1. Assemble the upper roll-cage roof header on the table: use `4` gray 3L perpendicular 2-pin connectors (`CP3` x4) at the four roof corners and two 5-hole gray liftarms (`BG5` x2) as the 5-stud-wide windshield bar and rear roof crown bar, clicking `4` black 2L axle-pins (`PA2` x4: cross-axle end into each `CP3`'s perpendicular axle hole, pin end into each `BG5`'s outer round pin hole).
2. Connect two dark-gray double-bent 11.5L liftarms (`BENT11` x2) as the left and right main cabin A-pillar/roof arches: insert `4` `PA2` (`x4`, cross-axle end into `BENT11` upper/mid end axle holes, pin end into the front/rear `CP3` roof gussets) and anchor their lower front ends to the front `BL35` shock towers using `2` `PA2` (`x2`).
3. Connect the remaining two `BENT11` (`x2`) as swept rear engine-bay buttresses sloping from the rear `CP3` roof gussets (`2` `PA2`) down to the rear `BL35` shock-tower frames (`2` `PA2`; `4 + 4 + 2 + 2 + 2 = 14` `PA2` on the cage).
4. Mount the remaining `2` `CP3` connectors onto the outer front holes of the Step 02 front `BL7` bumper bar using the final `2` `PA2` (`16` `PA2` total) as twin headlamp pods. Seat the two light capsules of `LED` (`led-pair` x1) inside the forward bores of the `CP3` headlamp pods and route the single Y-cable back along the inner spine to `BAT`/`RX`.

- **Check**: Press gently on the top of the `BENT11` roll cage — it must form a rigid triangulated canopy over `RX` with unobstructed dome line-of-sight and twin forward-aimed `LED` headlights.

---

## Step 14 — RC Wiring Map, Control Truth Table & Bench-to-Floor Test

**Parts added**: None (`parts: []` — connects already-installed leads)

1. **Keep `BAT` switched OFF while plugging connectors**:
   - Plug **`RX` main power lead** onto **`BAT` output port**.
   - Stack **`LED` headlight plug** onto `BAT` (for constant-on headlights whenever `BAT` is ON) — or onto `RX` if physical plug keyways require receiver-side stacking.
   - Plug **`MXL` rear drive lead** directly onto **`RX` Channel A (Drive)**, leaving a soft flex loop across the Step 10 rear swing-arm hinge.
   - Plug **`EXT` (from front `MM` steering motor)** onto **`RX` Channel B (Steering)**, confirming the front S-loop clears the `BG5` links and `GRK` rack.
2. **Prop Chassis on a Stand (All 4 Wheels Off the Table)**: Switch `BAT` and `RC` **ON** and verify channel polarity against the truth table below. Use `RC` reverse switches (or rotate plug orientation 180 degrees if physically supported) if forward/left directions are inverted.

### Control, Motion & Worm-Safety Truth Table

| Desired Action | `RC` Ch-A (Drive) | `RC` Ch-B (Steer) | Mechanical Response | Operator Rule |
|---|---|---|---|---|
| **Drive Forward** | Forward / Dial + | Neutral (Released) | `MXL` -> `GBT` x2 -> `GDG` -> `GLRG` spins both rear `WHL` forward | Smooth throttle ramp |
| **Reverse** | Reverse / Dial - | Neutral (Released) | Rear live axle reverses both rear `WHL` equally | Full stop before reversing |
| **Steer Left** | Any / Coast | Short Left Pulse | `MM` -> `GWM` -> `GUG`/`GSD` slides `GRK` to pivot `CH` left | **Pulse & release before stop!** |
| **Steer Right** | Any / Coast | Short Right Pulse | `MM` -> `GWM` -> `GUG`/`GSD` slides `GRK` to pivot `CH` right | **Pulse & release before stop!** |
| **Return Center** | Any / Coast | Opposite Short Tap | Worm self-locks straight ahead against bump kickback | Never hold `MM` stalled at lock |

3. **Critical Worm-Steering Stall Discipline**: Because `GWM` (`worm-small-gray`) has no slip clutch, holding `RC` Channel B continuously after `GRK` hits left or right full lock will stall `MM`. Always steer with **brief taps/pulses** and release immediately before mechanical end-of-travel!

- **Check**: With wheels lifted, confirm `LED` headlights illuminate, Channel A drives both rear wheels smoothly in forward/reverse, Channel B pulses front steering cleanly left -> center -> right without binding or pulling wires, and both suspensions articulate freely on the floor at low speed.
