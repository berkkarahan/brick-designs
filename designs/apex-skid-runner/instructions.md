# Apex Skid-Runner -- Step-by-Step Assembly & Calibration Guide

**Status**: `prototype-needs-verification` | **Total BOM**: `340 pieces` across `51 codes` (`100% owned stock`, `0 shortages`)

## Coordinate Convention & Pre-Build Preparation

- **Axes**: `X = 0..14` runs front-to-rear (`15L` full chassis rail length; front axle at `X = 2`, center U-joint seam at `X = 7`, rear axle at `X = 12`). `Y = 0..10` runs left-to-right (`11L` core width; Left pod `Y = 0..4`, center channel `Y = 5`, Right pod `Y = 6..10`). `Z = 0..4` runs bottom-to-top.
- **Axle Measurement**: Measure four `~7-8L` (`AXL`), four `~6L` (`AXT`), and four `~2-3L` (`AXS`) shafts against the 1:1 ruler in [build-guide.pdf](build-guide.pdf) before starting.
- **Electrical Bench Check**: Load user-supplied batteries (not recorded in inventory) into `BAT` and `RC` following molded polarity markings. Plug `RX` into `BAT`, test `ML` (Channel A), `MXL` (Channel B), and `LED` + `EXT`, then **switch `BAT` OFF** during assembly.

---

## Step 01 -- Assemble four corner gearbox pods and 15L rails

*Lay out FL, RL, FR, and RR 5x7 frames and tie them longitudinally with four 15L main beams.*

- **Parts added**: `F57` x4, `B15` x4, `P2B` x16
- **Diagrams**: `diagrams/step-01a.json`, `diagrams/step-01b.json`

1. Place two F57 frames on the Left side (Y=0..4) at X=0..6 (Front-Left) and X=8..14 (Rear-Left), leaving a 1-stud gap at X=7.
2. Mirror two F57 frames on the Right side (Y=6..10) at X=0..6 (Front-Right) and X=8..14 (Rear-Right), leaving a 1-stud centerline gap at Y=5.
3. Insert 16x P2B black 2L pins upward/downward into corner holes (0,0), (6,0), (0,4), and (6,4) across the four pods.
4. Press two B15 15L rails along the Left girder (Y=0 bottom outer and Y=4 top inner) and two B15 rails along the Right girder (Y=6 top inner and Y=10 bottom outer).

- **Check**: Left and right 15L box girders sit flat and parallel with a crisp 1-stud gap at X=7 between front and rear F57 pods.

---

## Step 02 -- Bridge twin girders with 5x11 H-frames and 11L bars

*Lock the Left and Right pods into a rigid 11L x 15L chassis core using FH11 center H-frames, CP3 gussets, and B11 end bars.*

- **Parts added**: `FH11` x2, `B11` x4, `CP3` x4, `P3B` x12, `P2B` x8
- **Diagrams**: `diagrams/step-02a.json`, `diagrams/step-02b.json`

1. Position one FH11 5x11 open H-frame underneath the center seam (spanning Y=0..10 across X=5..9) and pin it into all four F57 pods using 4x P3B long pins at (X=6/8, Y=1/9).
2. Attach 4x CP3 perpendicular 2-pin gussets along the inner Y=4 and Y=6 walls at X=5 and X=9 to brace vertical shear across the center bay.
3. Cap the upper center seam (Y=0..10, X=5..9) with the second FH11 H-frame and secure with 4x P3B pins.
4. Tie the front nose (X=0) and rear tail (X=14) across Y=0..10 using 4x B11 11L crossmembers (upper and lower pairs) fastened with 8x P2B pins and 4x P3B corner pins.

- **Check**: Twist the 11L x 15L chassis gently by hand: it should feel box-rigid with the Y=5 center channel and all four F57 windows completely unobstructed.

---

## Step 03 -- Install drive shafts, inline U-joints & bevel drives

*Build Left (Y=2) and Right (Y=8) longitudinal shafts coupled at X=7 by UJs, meshing 90-deg G12T -> G20T bevel pairs in all four pods.*

- **Parts added**: `AXL` x4, `AXT` x4, `UJ` x2, `G12T` x4, `G20T` x4, `BF` x8, `BH` x8
- **Diagram**: `diagrams/step-03.json`
- **Shaft sequence (`FRONT WALL (X=0)` -> `CENTER UJ (X=7)`)**: 1. `AXL` (~7-8L shaft) -> 2. `BH` (0.5L shim) -> 3. `G12T` (bevel driver) -> 4. `BF` (1L spacer) -> 5. `UJ` (X=7 coupler)

> **Note**: Chirality rule: Fit G20T on the FRONT side of FL and RL AXT axles (Left) and on the FRONT side of FR and RR AXT axles (Right) so same-side wheels spin together.

1. Slide 2x Left AXL (~7-8L) shafts along midline Y=2 through FL and RL F57 walls, joining their inner tips at X=7 inside 1x UJ. Repeat along Y=8 on the Right with 2x AXL + 1x UJ.
2. On each AXL inside its F57 window (X=2 front, X=12 rear), fit 1x BH shim, 1x G12T small tan bevel driver, and 1x BF full bush.
3. Pass 4x AXT (~6L) transverse shafts through the F57 side walls at X=2 (FL, FR) and X=12 (RL, RR) with 1L protruding outboard; mesh 1x G20T tan bevel gear against each G12T and lock with 1x BF + 1x BH per corner.

- **Check**: Spin the Left longitudinal shaft by hand: both FL and RL AXT stubs rotate smoothly in the same direction. Repeat for FR and RR on the Right.

---

## Step 04 -- Mount Left L-motor and 2-stud primary gear stage

*Erect the Left BL35 motor bulkhead and mesh ML (motor-l-looking) via G20L -> G12L onto the Front-Left longitudinal shaft.*

- **Parts added**: `ML` x1, `BL35` x2, `B5` x1, `ASW` x1, `G20L` x1, `G12L` x1, `BLG` x2, `P3B` x4, `P2B` x4
- **Diagrams**: `diagrams/step-04a.json`, `diagrams/step-04b.json`

1. Pin 2x BL35 black 3x5 L-beams vertically onto the Left center spine at X=5..6 using 4x P3B long pins so their vertical holes align over Y=1..3.
2. Slide the Front-Left AXL shaft 2 studs forward, place G12L (~12T light-gray gear) and 1x BLG bush into the rear bay of Front-Left F57 at X=5, then push AXL back into the center UJ coupler.
3. Pin ML (motor-l-looking) facing forward onto the BL35 plate at Z=2 (2 studs above AXL) with 2x P2B pins, and brace the rear of ML with 1x B5 strap and 2x P2B pins.
4. Insert 1x ASW white stopped axle into ML, slide on G20L (~20T light-gray gear) to mesh cleanly with G12L below, and retain with 1x BLG bush.

- **Check**: G20L and G12L mesh smoothly on the 2-stud vertical spacing with slight backlash and zero rubbing against the F57 frame.

---

## Step 05 -- Mount Right XL-motor and 3-stud speed overdrive

*Erect the Right BL35 bulkhead and gear up the slower, higher-torque MXL (motor-xl-looking) via GRG -> G12D on a 3-stud spacing to match Left wheel RPM.*

- **Parts added**: `MXL` x1, `BL35` x2, `B5` x1, `ASW` x1, `GRG` x1, `G12D` x1, `BLG` x2, `P3B` x4, `P2B` x4
- **Diagrams**: `diagrams/step-05a.json`, `diagrams/step-05b.json`

1. Pin 2x BL35 black 3x5 L-beams vertically onto the Right center spine at X=5..6 using 4x P3B long pins aligned over Y=7..9.
2. Slide the Front-Right AXL shaft 2 studs forward, drop G12D (~12T dark-gray gear) and 1x BLG bush at X=5 inside Front-Right F57, and push AXL back into the Right center UJ.
3. Mount MXL (motor-xl-looking) facing forward at Z=3 (3 studs above AXL) with 2x P2B front pins and 1x B5 rear cradle strap + 2x P2B pins.
4. Insert 1x ASW white stopped axle into MXL, fit GRG (large black ~36T gear) meshing with G12D below, and lock with 1x BLG bush.

- **Check**: Verify GRG clears the lower chassis rails cleanly and turns G12D + both Right corner outputs without tight spots.

---

## Step 06 -- Attach lower clevises and four SA swing wishbones

*Build double-shear BL24 lower hinge brackets under all four corners and pivot each SA wishbone on a stopped ASD shaft.*

- **Parts added**: `BL24` x8, `SA` x4, `ASD` x4, `BLG` x4, `PBK` x16
- **Diagram**: `diagrams/step-06.json`

1. At Front-Left (X=1 and X=3) and Rear-Left (X=11 and X=13), pin pairs of BL24 2x4 L-beams downward along the outer Y=0 rail using 8x PBK black pins (2 pins per bracket).
2. Repeat along the outer Y=10 Right rail at X=1, X=3, X=11, and X=13 using the remaining 4x BL24 brackets and 8x PBK pins.
3. Place the inboard double barrel of 1x SA suspension wishbone inside each BL24 clevis pair so the wishbone extends straight outward under the AXT output shaft.
4. Slide 1x ASD (~4L dark-gray stopped axle) longitudinally through each clevis + SA hinge and cap the tip with 1x BLG bush.

- **Check**: Lift and drop all four SA wishbones: each arm must swing freely through a clean vertical arc with zero fore-aft slop.

---

## Step 07 -- Install upper B5 camber links and CH wheel uprights

*Complete all four independent parallelogram suspension corners by linking B5 upper arms and CH hub uprights with low-friction P2G pins.*

- **Parts added**: `CP2` x8, `PA2` x8, `B5` x4, `CH` x4, `P2G` x8, `P3B` x4
- **Diagram**: `diagrams/step-07.json`

1. Mount 2x CP2 2L perpendicular connectors above each corner's AXT shaft (at X=1 & X=3 front; X=11 & X=13 rear) using 8x PA2 black axle-pins.
2. Hinge the inboard end of 1x B5 5-hole gray camber link to each corner's upper CP2 pair using 1x P2G gray low-friction pivot pin (4x B5 and 4x P2G total).
3. At the outboard end of each SA lower wishbone, hinge the bottom barrel of 1x CH H-shaped wheel upright using 1x P3B 3L pin spanning both wishbone ears.
4. Connect the outboard end of each B5 upper link to the top barrel of CH with 1x P2G gray pivot pin so CH stays nearly vertical throughout travel.

- **Check**: Cycle all four CH uprights up and down: every parallelogram linkage must move smoothly without binding, keeping CH's center hole aligned with AXT.

---

## Step 08 -- Build braced BT3 shock towers and SHY/SHR shocks

*Erect cross-braced blue T-beam shock towers at X=2 and X=12 and fit yellow front springs (SHY x2) and red rear springs (SHR x2).*

- **Parts added**: `BT3` x8, `B9` x4, `SHY` x2, `SHR` x2, `P3B` x8, `P2B` x8, `P2G` x8
- **Diagram**: `diagrams/step-08.json`

1. Pin paired double-shear BT3 blue 3x3 T-beams upright at all four corners (X=2 front FL/FR, X=12 rear RL/RR, set at Y=1 and Y=9) using 8x P3B long pins.
2. Brace Left-to-Right across the Front shock towers (X=2, Y=1..9) with 2x B9 9-hole dark-gray strut bars and 4x P2B pins. Repeat across the Rear towers (X=12) with 2x B9 and 4x P2B.
3. Pin the upper eyes of 2x SHY yellow coil shocks inside the Front-Left and Front-Right BT3 tower forks using 2x P2G gray pins, and pin their lower eyes into the mid-span hole of each front SA wishbone with 2x P2G pins.
4. Pin 2x SHR red coil shocks between the Rear-Left and Rear-Right BT3 tower forks and rear SA mid-span holes using 4x P2G gray pins.

- **Check**: Press down on the center of the chassis and release: all four corners should compress smoothly and rebound evenly to ride height.

---

## Step 09 -- Assemble twin-U-joint half-shafts and WHL wheels

*Couple inner and outer UJ universal joints across all four suspension arms and install ASO wheel stub axles with WHL road tires.*

- **Parts added**: `UJ` x8, `AXS` x4, `ASO` x4, `BLG` x8, `WHL` x4
- **Diagram**: `diagrams/step-09.json`
- **Shaft sequence (`GEARBOX STUB (INBOARD)` -> `WHEEL TIRE (OUTBOARD)`)**: 1. `AXT` (prior stub) -> 2. `UJ` (inner joint) -> 3. `AXS` (~2-3L link) -> 4. `UJ` (outer joint) -> 5. `BLG` (inner collar) -> 6. `CH` (upright hole) -> 7. `BLG` (outer collar) -> 8. `WHL` (wheel + ASO)

1. Press 1x inner UJ universal joint onto each corner's protruding 1L AXT gearbox output stub (4x inner UJ).
2. Insert 1x AXS (~2-3L short axle) into the outer socket of each inner UJ, then press 1x outer UJ onto the outboard end of AXS (4x AXS + 4x outer UJ).
3. Slide 1x ASO (~5.5L offset-stop black axle) from outside through each WHL road wheel hub and 1x outer BLG bush collar.
4. Pass ASO inward through the central hole of the CH upright and 1x inner BLG bush collar, seating its inner cross-tip firmly into the outer UJ socket.

- **Check**: Compress each wheel vertically through full shock stroke while rotating WHL by hand: AXS must stay engaged in both UJs and ASO must spin freely in CH without rubbing.

---

## Step 10 -- Install centerline battery (BAT) and receiver (RX)

*Mount BAT over X=4..11 and RX over X=1..3 along the upper centerline for neutral 50/50 left-right skid weight distribution.*

- **Parts added**: `BAT` x1, `RX` x1, `B7` x2, `B3` x2, `B5` x2, `CS2` x2, `PBL` x4, `P3B` x4, `PBK` x8
- **Diagram**: `diagrams/step-10.json`

1. Pin 2x B7 7-hole beams longitudinally along the upper center spine (X=4..10 at Y=3 and Y=7) using 4x PBK black pins.
2. Set BAT (large battery box, switched OFF) onto the B7 rails and lock its front and rear Technic mounting ears at X=4 and X=11 with 2x B3 cross brackets and 4x P3B long pins.
3. Forward of BAT (X=1..3), pin 2x B5 transverse cradle bars across the upper rails using 4x PBK pins.
4. Seat RX (receiver-looking) centered on the forward cradle with its black sensor dome facing upward, securing its flanks with 2x CS2 clips and 4x PBL blue pins.

- **Check**: BAT and RX sit low and centered with zero lateral overhang; the BAT power switch and RX black dome remain fully accessible from above.

---

## Step 11 -- Fit wrap-around BB11 bumpers and twin LED lamps

*Add impact-absorbing front and rear double-bent bumpers and seat both LED capsules into the front B7 rally lamp bar.*

- **Parts added**: `BB11` x4, `B3` x4, `B7` x1, `CS2` x2, `PA2` x2, `BLG` x2, `LED` x1, `PBK` x10, `P3B` x4
- **Diagram**: `diagrams/step-11.json`

1. Pin 2x B3 forward standoffs onto the front X=0 crossmembers at Y=3 and Y=7 using 4x PBK pins, then mount 2x stacked BB11 double-bent bumper bars with 2x P3B pins so their angled wings sweep back around the front wheels.
2. Pin 1x B7 light bar across the upper front standoffs (Y=2..8) with 2x PBK pins, fit 2x CS2 + 2x PA2 + 2x BLG lamp bezels at Y=3 and Y=7, and push-fit both capsules of LED (led-pair) facing forward.
3. Route the LED cable backward along the Y=5 center spine channel clear of the front gears.
4. Mirror the rear skid bumper at X=14 using 2x B3 standoffs (4x PBK pins) and 2x stacked BB11 bent bars (2x P3B pins) sweeping forward toward the rear wheel arches.

- **Check**: Compress front and rear wheels fully while steering/spinning tires by hand: tires must clear the swept BB11 bumper wings at full bump.

---

## Step 12 -- Fit white PNL armor deck, roll arches, EXT and RC

*Pin the twin 5x11 white canopy panels with quick-release red pins, add BB11 roof arches, clip the EXT lead, and prepare RC.*

- **Parts added**: `PNL` x2, `BB11` x2, `B3` x2, `EXT` x1, `RC` x1, `PRD` x8, `PA2` x4, `PBL` x2
- **Diagram**: `diagrams/step-12.json`

1. Connect EXT (extension-lead) to the LED harness plug along the Y=5 center channel and retain cable slack under 2x B3 cable-tidy clips pinned with 2x PBL blue pins.
2. Lay Left PNL (5x11 white panel) over Y=0..4, X=2..12 and Right PNL over Y=6..10, X=2..12, pinning all 8 panel corners into the front/rear shock-tower frames with 8x PRD quick-release red pins.
3. Anchor 2x BB11 dark-gray roll-cage arches longitudinally along the outer left and right roof rails using 4x PA2 axle-pins into the shock-tower tops.
4. Place RC (remote-dial transmitter) beside the completed vehicle ready for battery installation and Step 13 channel calibration.

- **Check**: The Y=5 center slot leaves the RX dome and BAT switch uncovered, and pulling 4x PRD red pins releases either PNL armor panel in seconds.

---

## Step 13 -- Wire RC channels, bench-test & calibrate tracking

*Connect ML, MXL, LED+EXT, RX, and BAT with power OFF, verify wheel directions off the ground, and test straight-line tracking.*

- **Parts added**: None (`parts: []` -- wiring, direction check & tracking calibration)
- **Diagram**: `diagrams/step-13.json`

> **Note**: Keep BAT OFF while wiring. User-supplied AA/AAA cells for BAT and RC are not in owned stock -- check molded (+/-) polarity markings.

1. With BAT switched OFF, load fresh batteries into BAT and RC, then plug RX's main power lead into BAT.
2. Plug Left motor ML into RX Channel A (Left control) and Right motor MXL into RX Channel B (Right control).
3. Stack the EXT + LED plug onto BAT (or RX light output) and tuck slack under the B3 clips clear of GRG, G20L, and center UJs.
4. Lift all 4 WHL tires clear of the table, switch ON BAT and RC, verify the Truth Table below, then test straight tracking on a hard floor.

### SKID-STEER CONTROL & MOTION TRUTH TABLE

| Desired Maneuver | Ch A (Left ML) | Ch B (Right MXL) | Vehicle Response |
| --- | --- | --- | --- |
| Straight Sprint | Forward (+) | Forward (+) | All 4 wheels drive forward at matched RPM |
| Straight Reverse | Reverse (-) | Reverse (-) | All 4 wheels drive backward straight |
| Zero-Radius Spin Left | Reverse (-) | Forward (+) | Spins counter-clockwise on its own center |
| Zero-Radius Spin Right | Forward (+) | Reverse (-) | Spins clockwise on its own center |
| Tight Pivot Left | Stop (0) | Forward (+) | Pivots left around braked left wheels |
| Tight Pivot Right | Forward (+) | Stop (0) | Pivots right around braked right wheels |

- **Check**: Bench test confirms twin LEDs glow and all 4 wheels spin true; smooth-floor sprint tracks straight with crisp zero-radius spins.

---

## Straight-Line Tracking & Surface Calibration Notes

1. **XL-vs-L Speed Tuning**: `ML` (`motor-l-looking`) drives `G20L -> G12L` (`2-stud` center) while `MXL` (`motor-xl-looking`) drives `GRG -> G12D` (`3-stud` center) to compensate for slower XL-motor free speed. If your physical vehicle arcs slightly left or right during a full-throttle sprint on a flat hard floor, use the existing vertical holes on `BL35` to swap primary gears (or test optional `1:1` spare gears from owned stock outside the baseline BOM).
2. **Surface Selection**: Four-wheel rubber-tire skid turning works best on smooth tile, hardwood, or laminate floors. Thick carpet creates high lateral tire scrub resistance during zero-radius spins.
