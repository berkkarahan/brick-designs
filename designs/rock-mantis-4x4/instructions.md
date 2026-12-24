# Rock Mantis 4x4 - Step-by-Step Assembly Instructions

Status: `prototype-needs-verification` | Total pieces: **262** across **46** part codes (`100%` owned stock).

## Pre-Build Preparation

1. **Measure axles at 1:1 scale**: Separate `ASD4` (x4), `ASO5` (x2), `AX3` (x1, 24 mm), `AX4` (x2, 32 mm), `AX8` (x1, 64 mm), `AX10` (x1, 80 mm), and `AX12` (x1, 96 mm long white axle; see Step 04 note if 88 mm).
2. **Separate pin types**: Keep `P2G` (x31 low-friction gray pivot pins) separate from `P2B` (x46 black friction pins), `P3B` (x22 long black pins), and `PA2B` (x24 black axle-pins).
3. **Bench-test RC electronics & linear actuator**: Install user-supplied batteries (not in owned stock) observing polarity markings, pair `RC` with `RX`, test `MXL` and `ML` unloaded, and verify `LA` linear-actuator stroke and end-stop slip clutch before assembly. Power **OFF** before Step 02.

## Step 01 - Assemble central skid-belly H-frame & 4WD output shaft

_Build the double-deck 5x11 H-frame spine, four vertical shock towers, and lower 24T transfer shaft._

- **Parts added**: `CF1` x2, `B15` x2, `BL35` x4, `G24` x1, `AX10` x1, `BLG` x4, `P3B` x8
- **Shaft stacking (`REAR END (ROW 9.5)` -> `FRONT END (ROW 0.5)`)**: 1. `CF1` (Rear bar (8,2)) -> 2. `BLG` (Rear spacer) -> 3. `BLG` (Gear lock) -> 4. `G24` (24T output) -> 5. `BLG` (Gear lock) -> 6. `BLG` (Front spacer) -> 7. `CF1` (Front bar (2,2))

1. Lay one CF1 H-frame flat (z=0). Pass AX10 (80 mm) through rear crossbar (8,2), thread BLG x2, G24, and BLG x2 inside the center bay, and exit front crossbar (2,2) with 1.5L protruding fore and aft.
2. Pin B15 x2 (15L rails) along outer flanks row=0 and row=4 using P3B x8 at cols 0, 1, 9, and 10 (2L overhang fore and aft).
3. Stand four BL35 towers upright at the corners (5L legs up) and press the upper CF1 H-frame onto the P3B pins 2L above the lower deck (z=+2).

> **Check**: AX10 spins freely with zero axial walk, 1.5L protrudes equally fore/aft, and upper CF1 sits parallel 2L above lower CF1.

## Step 02 - Mount XL drive motor & 3:1 transfer pinion

_Install MXL on the upper H-frame deck so G8 meshes vertically into G24 for high-torque 4WD reduction._

- **Parts added**: `MXL` x1, `G8` x1, `ASO5` x1, `BLG` x2, `P2B` x2
- **Note**: Motor shaft note: Inspect MXL physically. If its black cross-axle is permanently fixed, slide G8 directly onto it; if MXL has a recessed socket, seat ASO5 through the upper CF1 crossbars (2,2) and (8,2).

1. Insert two P2B friction pins into the front mounting holes flanking the MXL rotary output.
2. Pass ASO5 through the upper CF1 crossbar hole (2,2) at z=+2, thread BLG, G8 (candidate 8T pinion), and BLG directly above G24, and support the shaft tip in rear crossbar hole (8,2).
3. Press MXL onto the upper CF1 crossbar so G8 meshes cleanly with G24 across the 2L (16 mm) vertical center spacing. Dress MXL's attached cable upward between the rear shock towers.

> **Check**: Turning AX10 by hand rotates G24 and G8 smoothly at a 3:1 ratio without binding or spreading the two H-frames.

## Step 03 - Build rear live-axle pumpkin & 90-deg knob-gear spool

_Assemble the locked-spool right-angle final drive inside a 5L-wide x 7L-long rear F57 housing._

- **Parts added**: `F57` x1, `KGT` x2, `ASD4` x1, `AX12` x1, `BH` x1, `BLG` x2
- **Shaft stacking (`LEFT SIDE (COL 0)` -> `RIGHT SIDE (COL 4)`)**: 1. `F57` (Left wall (0,3)) -> 2. `KGT` (Driven gear (x=1)) -> 3. `BLG` (Center-right gap) -> 4. `BLG` (Right lock (x=3)) -> 5. `F57` (Right wall (4,3))

1. Orient one F57 horizontally with its 5-hole ends facing front/rear (cols 0..4) and 7-hole rails on left/right (rows 0..6).
2. From inside the F57 cavity, push ASD4 (4L stopped axle) forward through chassis-facing center hole (2,6) after sliding one KGT knob gear onto the inner stop end; lock the outside with BH (0.5L half-bush).
3. Slide AX12 (12L = 96 mm long white axle) transversely through left side port (0,3), thread the second KGT at x=1 (meshing at 90 degrees with the pinion lobes) plus BLG x2 on the right side, and exit right port (4,3) centered equally.

> **Check**: Spinning ASD4 drives AX12 smoothly through 90 degrees with zero lobe skipping, and ASD4's flat inner gear face clears AX12 at row 3.

## Step 04 - Add rear outboard hub bridges, bearings & rear wheels

_Widen and brace the rear live axle in double shear out to x=-2 and x=+6, then mount both rear wheels._

- **Parts added**: `B3` x4, `B9` x2, `CP3C` x2, `PA2B` x4, `P3B` x2, `P2B` x6, `BF` x2, `BH` x2, `WHL` x2

1. Place two B3 risers along rows 2..4 on top of F57 rails (cols 0 and 4, z=+1) and lay one B9 (9L dark-gray bridge) transversely across row 3 (z=+2, spanning x=-2..+6); lock both sides down into F57 (0,3) and (4,3) using P3B x2.
2. Pin two B3 risers underneath F57 rails (z=-1) at (0,2),(0,4),(4,2),(4,4) using P2B x4, then pin the lower B9 bridge across row 3 (z=-2, x=-2..+6) using P2B x2 at (0,3) and (4,3).
3. Slide BF (1L full bush) onto each side of AX12, insert PA2B axle-pins into top and bottom of two CP3C 3L center-pin posts, and snap the CP3C posts onto AX12 between the upper and lower B9 end holes at x=-2 and x=+6.
4. Slide BH (0.5L spacer) onto each outer AX12 tip (omit BH if your white axle measures 11L) and press WHL x2 rear wheels firmly onto the cross-axle ends.

> **Check**: Both rear wheels sit square without camber sag, supported by outboard CP3C bearings, and rotate together smoothly when turning the ASD4 pinion.

## Step 05 - Link rear 4-link suspension, U-joint shaft & red shocks

_Connect the rear live axle to the central chassis with gimbaled 4-links, phased U-joints, and red coilovers._

- **Parts added**: `SA` x2, `B7` x2, `CP2` x4, `UJ` x2, `AX4` x1, `SR` x2, `P2G` x12, `PA2B` x4

1. Assemble the rear double-cardan propshaft: press UJ -> AX4 (4L) -> UJ with both inner U-joint yokes aligned in the EXACT SAME PLANE (in-phase), then slide one end onto the rear AX10 transfer stub and the other onto the rear ASD4 pinion.
2. Pivot two SA lower trailing arms from the rear lower B15 rail overhang back to the lower rear F57 side rails using four P2G low-friction gray pins (~6L pivot span matching the propshaft arc).
3. Build two roll-articulating upper links: fit CP2 perpendicular gimbals onto both ends of two B7 (7L) bars using PA2B x4, then pin them with P2G x4 from the upper CF1 rear rail to the upper rear B9 bridge.
4. Pin SR x2 (red coilover shocks) diagonally using P2G x4 from the top holes of the rear BL35 shock towers down to the rear upper B9 bridge.

> **Check**: Press down and twist one rear tire: the rear axle articulates >20 degrees in roll and springs back cleanly while AX10 turns both rear wheels without U-joint binding.

## Step 06 - Build front live-axle pumpkin & fixed kingpin bridges

_Assemble the front 90-degree spool housing and elevated z=+/-3 kingpin bridges for C-yoke clearance._

- **Parts added**: `F57` x1, `KGT` x2, `ASD4` x1, `AX8` x1, `BH` x1, `BLG` x2, `B3` x6, `B5` x2, `B9` x2, `P3B` x8, `P2B` x4

1. Orient the second F57 (5 cols wide x 7 rows long) with rear pinion hole (2,0) facing the chassis. Install ASD4 + KGT + BH longitudinally at (2,0) and slide AX8 (8L = 64 mm) transversely through (0,3)-(4,3) with the driven KGT at x=1 and BLG x2 on the right so 1.5L protrudes past each side.
2. Stack two B3 risers per side on top of F57 (z=+1 and z=+2 along rows 2..4, cols 0 and 4), pin down into F57 at y=2 and y=4 with P3B x4, then cap with the upper B9 kingpin bridge along row 3 (z=+3, x=-2..+6) pinned at y=3 with P3B x2.
3. Underneath F57, pin B5 x2 along rows 1..5 (z=-1, cols 0 and 4) using P2B x4 at y=1 and y=5, add B3 x2 at z=-2 (rows 2..4), and lock the lower B9 kingpin bridge at z=-3 (row 3, x=-2..+6) with P3B x2 at y=3.

> **Check**: Upper and lower B9 bridges sit rigid and parallel at z=+3 and z=-3, and AX8 protrudes 1.5L cleanly into the center of both outboard windows.

## Step 07 - Install U-joint C-yoke steering knuckles, tie-rod & front wheels

_Center two CV U-joints on the kingpin axes inside blue BT3 C-yokes, link the laminated tie-rod, and mount front tires._

- **Parts added**: `UJ` x2, `BT3` x4, `CP3C` x2, `CH` x2, `PA2B` x4, `P2B` x8, `P2G` x6, `B7` x1, `B5` x2, `ASD4` x2, `BH` x2, `WHL` x2
- **Shaft stacking (`OUTER WHEEL HUB` -> `KNUCKLE U-JOINT`)**: 1. `ASD4` (Outer stop head) -> 2. `WHL` (Front wheel hub) -> 3. `BH` (0.5L hub spacer) -> 4. `CP3C` (Center pin hole) -> 5. `UJ` (Outer CV socket)

1. Slide UJ x2 onto AX8's ends so each cardan pivot aligns with kingpins x=-2 and x=+6. Sandwich CP3C outboard bearing posts (PA2B x4) and CH steering struts (P2B x4) between upper/lower blue BT3 C-yoke plates (z=+/-2), and pivot both C-yokes inside the B9 bridges on P2G x4 kingpins.
2. Laminate B7 with two overlapping B5 clevis bars (P2B x4) into a rigid 9-hole tie-rod and pin its ends across the left/right CH forward barrels with P2G x2.
3. Pass ASD4 x2 stopped stub axles inward through WHL front wheels, BH half-bushes, and CP3C center holes straight into the outer UJ sockets.

> **Check**: Slide the tie-rod left/right while spinning the front pinion: both front wheels steer smoothly in unison without rubbing C-yokes or binding U-joints.

## Step 08 - Mount folded 3:1 linear-actuator steering pod on front axle

_Install LA and ML side-by-side atop the front kingpin bridge for high-force, zero-bump-steer front steering._

- **Parts added**: `LA` x1, `ML` x1, `BL24` x4, `G8` x1, `G24S` x1, `AX3` x1, `ASO5` x1, `BLG` x2, `P2B` x6, `P2G` x1
- **Note**: Actuator pre-center: Before dropping ASO5 into the tie-rod, turn G24S by hand until LA's piston rod is at exact mid-stroke (~1.5L extended), and align the front wheels straight ahead.

1. Bolt two BL24 stanchions on the left side and two BL24 stanchions on the right side of the front upper B9 kingpin bridge (z=+3) using P2B x4.
2. Anchor LA's cylinder trunnion hole between the right BL24 stanchions with one P2G pivot pin so its rotary input axle points left along the front lane; slide G24S (24T-candidate round gear) and one BLG onto LA's input axle.
3. Pin ML parallel 2L behind LA onto the left BL24 stanchions with P2B x2, fitting G8 (8T-candidate pinion, using AX3 if ML has a female socket) so G8 meshes cleanly with G24S across the 2L spacing.
4. With LA centered at mid-stroke and wheels pointed straight, drop ASO5 vertically through LA's piston rod eye into the double-shear tie-rod clevis slot at x=+2 and secure underneath with one BLG bush.

> **Check**: LA's leadscrew holds front steering angle firmly against hand deflection on the tires; turning G8 rotates G24S 3:1 to sweep steering smoothly left and right.

## Step 09 - Link front 4-link suspension, U-joint shaft & yellow shocks

_Join the complete steered front axle to the central skid chassis with gimbaled 4-links, phased U-joints, and yellow coilovers._

- **Parts added**: `SA` x2, `B7` x2, `CP2` x4, `UJ` x2, `AX4` x1, `SY` x2, `P2G` x12, `PA2B` x4

1. Assemble the front double-cardan propshaft (UJ -> AX4 -> UJ) with both inner U-joint yokes aligned in-phase, coupling the front AX10 transfer output stub to the front ASD4 axle pinion.
2. Connect two SA lower leading arms from the front lower B15 rail overhang forward to the front F57 lower rails using P2G x4 low-friction pins.
3. Assemble two gimbaled upper links from B7 x2, CP2 x4, and PA2B x4, then pin them with P2G x4 between the upper CF1 front rail and the front upper B9 bridge.
4. Mount SY x2 (yellow coilover shocks) diagonally with P2G x4 from the top of the front BL35 shock towers down to the front upper B9 bridge. Loop ML's cable loosely with slack for full droop.

> **Check**: All four wheels rest level; twisting front vs rear axles in opposite directions demonstrates deep diagonal crawler articulation with zero bump steer on the front tires.

## Step 10 - Install upper battery cradle, receiver & stage remote

_Mount BAT and RX securely above the central transfer deck and prepare RC for channel pairing._

- **Parts added**: `BL35` x2, `B5` x2, `BAT` x1, `RX` x1, `RC` x1, `P3B` x4, `P2B` x4

1. Pin two B5 crossbars across the upper CF1 deck (one forward shelf for RX, one rear shock-tower brace) using P2B x2.
2. Mount RX onto the forward B5 shelf using P2B x2 with its black sensor dome facing upward and clear of surrounding beams.
3. Pin the remaining two BL35 brackets upright at the front and rear of the central battery bay with P3B x2, set BAT between them, and slide two P3B quick-release retaining pins through BAT's Technic mounting ears. Stage RC nearby with power switches OFF.

> **Check**: BAT is locked against roll during steep climbs yet releases cleanly by pulling two P3B ear pins; RX's dome and power switch remain unobstructed.

## Step 11 - Build exoskeleton roll cage & lower rock sliders

_Frame the cab with overhead BB11 roll-cage arches and protect the side flanks with angled BB11 rock sliders._

- **Parts added**: `BB11` x4, `CP3P` x4, `B5` x2, `PA2B` x8, `P2B` x8

1. Insert PA2B axle-pins into both end cross-axle holes of two BB11 (11.5L double-bent beams) and arch them overhead from the front BL35 shock towers to the rear BL35 shock towers as left and right roll-cage rails.
2. Tie the left and right overhead BB11 arches 5L apart across the cab roof using two B5 crossbars and four P2B pins.
3. Pin four CP3P lateral standoffs outward along the left and right B15 chassis rails using P2B x4, then lock the remaining two BB11 beams horizontally/angled along the lower flanks with PA2B x4 as rock sliders.

> **Check**: Lifting the crawler gently by the overhead roll cage feels solid, and full-lock front tires clear the front tips of the lower rock sliders at full compression.

## Step 12 - Fit white 5x11 roof canopy & sloped front hood armor

_Pin both white PNL armor shells onto the exoskeleton cage to complete the Rock Mantis 4x4 silhouette._

- **Parts added**: `PNL` x2, `B2` x4, `P2B` x8

1. Set one white PNL (5x11 panel) across the overhead roll-cage B5 crossbars above BAT and fasten its four corner pin holes with P2B x4, keeping the forward RX dome window uncovered.
2. Attach four B2 (2-hole tabs) to the forward roll-cage A-pillar and front shock-tower holes with P2B x4, then snap the second white PNL across them as a sloped front hood shell over the steering bay.

> **Check**: Both white panels sit rattle-free without pressing on any motor wire, RX dome, BAT switch, or front shock spring.

## Step 13 - Wire RC channels, pair remote & run crawler bench test

_Connect existing motor/receiver leads (no new parts added), verify steering stroke limits, and test 4WD crawling._

- **Parts added**: None (`parts: []` - uses permanently attached motor and receiver leads installed earlier)

1. Confirm BAT and RC power switches are OFF and compatible user-supplied cells are installed observing compartment polarity markings. Plug RX's main power lead into BAT.
2. Connect MXL (central 4WD drive motor) to RX Channel A, and connect ML (front linear-actuator steering motor) to RX Channel B. Tuck all slack loops inside the roll cage well clear of AX10, U-joints, and tires.
3. Hold the crawler lifted off the table, switch BAT and RC ON on matching channel numbers, and pulse Channel A lightly to confirm all four wheels turn in the same forward/reverse direction.
4. Pulse Channel B in short taps to verify left/right linear-actuator steering travel; release the dial immediately at full lock if LA has no internal slip-clutch click.

### ROCK MANTIS 4x4 - TWO-CHANNEL CONTROL & MOTION TRUTH TABLE

| Desired Maneuver | Ch A (MXL 4WD Drive) | Ch B (ML + LA Steering) | Expected Crawler Response |
| --- | --- | --- | --- |
| Crawl straight forward | Forward (slow-med) | Released (hold angle) | All 4 locked-spool wheels pull forward |
| Crawl straight reverse | Reverse (slow-med) | Released (hold angle) | All 4 wheels back down obstacle |
| Steer left on rock | Forward or stopped | Pulse Left -> release | LA pushes tie-rod right; front wheels hold left |
| Steer right on rock | Forward or stopped | Pulse Right -> release | LA pulls tie-rod left; front wheels hold right |
| Return wheels straight | Stopped or rolling | Tap opposite to center | LA centers tie-rod; leadscrew resists kickback |
| Emergency / end-lock stop | Release to neutral | Release immediately | Prevents stalling ML at LA travel end-stop |

> **Check**: All 4 tires drive in the same direction, steering holds angle without back-driving, zero wires touch spinning U-joints, and suspension articulates freely over a 40-50 mm indoor book step.
