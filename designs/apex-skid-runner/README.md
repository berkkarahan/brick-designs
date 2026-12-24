# Apex Skid-Runner

**Status**: `prototype-needs-verification` (100% mapped to recorded owned stock; physical fit, gear tooth counts, motor RPM ratio, and electrical behavior require bench verification).

## Concept & Play Profile

**Apex Skid-Runner** is a compact, zero-turning-radius 4x4 RC rally brawler engineered strictly from the repository's owned Technic beam/frame kit, spare-parts kit, and motor/RC kit (**340 pieces across 51 BOM codes / 50 distinct stock IDs**). Instead of fragile steering knuckles, left wheels (`FL + RL`) and right wheels (`FR + RR`) are driven by independent longitudinal shafts and articulated twin-universal-joint half-shafts through four coil-sprung parallelogram suspension corners:

- **Both channels forward**: fast 4x4 straight sprint over uneven obstacles with independent 4-wheel suspension travel.
- **Left & right channels counter-rotated**: instant zero-radius tank spin on `road-wheel-tire` (`WHL` x4).
- **Single-side throttle**: tight rally pivot turn.
- **Twin front rally lamps**: `led-pair` (`LED` x1) mounted in the wrap-around front bull-bar light bar (`B7` + `BB11`).

## Subassembly Architecture & Exact Topology

### 1. Symmetrical `11L x 15L` Twin-Frame Core Chassis
- **Four Corner Gearbox Pods**: Four `frame-5x7` (`F57` x4) rectangular frames lie horizontally at Front-Left (`X = 0..6, Y = 0..4`), Rear-Left (`X = 8..14, Y = 0..4`), Front-Right (`X = 0..6, Y = 6..10`), and Rear-Right (`X = 8..14, Y = 6..10`), separated by a 1-stud centerline spine channel (`Y = 5`) and a 1-stud center coupler seam (`X = 7`).
- **Longitudinal & Transverse Ties**: Four `beam-15l-light-gray` (`B15` x4) rails run the full `15L` length (`X = 0..14`), locked by four `beam-11l-light-gray` (`B11` x4) end crossmembers at `X = 0` and `X = 14`, plus lower and upper `frame-5x11-dark-gray` (`FH11` x2) center H-frames spanning `Y = 0..10` across `X = 5..9` with `connector-perp-3l-2pin-gray` (`CP3` x4) gussets, `pin-2l-black` (`P2B`), and `pin-3l-black` (`P3B`).

### 2. Asymmetric Speed-Equalized Left/Right Skid Drivetrain
- **Longitudinal Distribution Lines (`Y = 2` Left, `Y = 8` Right)**: Four medium `~7L-8L` shafts (`AXL` x4 from `spare-axle-assortment`) span the front and rear `frame-5x7` pods, coupled inline across `X = 7` by two `universal-joint`s (`UJ` x2) so chassis flex under suspension hits cannot bind the shafts.
- **Four 90-Degree Bevel Final Drives (`X = 2` Front, `X = 12` Rear)**: Inside every `frame-5x7` window, a `lower-gear-tan` (`G12T` x4, candidate 12T bevel driver) on `AXL` meshes at 90 degrees with an `upper-gear-tan` (`G20T` x4, candidate 20T bevel driven gear) on a `~6L` transverse output shaft (`AXT` x4 from `beam-kit-axle-assortment`), spaced and shimmed by `bush-full` (`BF` x8) and `bush-half` (`BH` x8).
- **Left L-Motor Stage (`motor-l-looking`, `ML` x1)**: Mounted on a vertical `beam-l-3x5-black` (`BL35` x2) bulkhead at `2-stud` center height above the Front-Left shaft (`AXL`) with a `beam-5l-gray` (`B5` x1) rear strap. `ML` drives `upper-gear-light-gray` (`G20L` x1, candidate 20T) -> `lower-gear-light-gray` (`G12L` x1, candidate 12T) on a `axle-stop-white` (`ASW` x1) input shaft (`~1.67x` shaft step-up before the `12:20` corner bevel reduction -> `~1.00x` net L-motor RPM at the left wheels).
- **Right XL-Motor Speed-Compensated Stage (`motor-xl-looking`, `MXL` x1)**: Mounted on a mirrored `beam-l-3x5-black` (`BL35` x2) bulkhead at `3-stud` center height above the Front-Right shaft (`AXL`) with a `beam-5l-gray` (`B5` x1) rear strap. Because standard XL-type motors spin slower (~220 RPM) with higher torque than L-type motors (~385 RPM), `MXL` drives `large-ring-gear-black` (`GRG` x1, candidate 36T) -> `lower-gear-dark-gray` (`G12D` x1, candidate 12T) on `ASW` (`x1`), providing `~3.0x` shaft step-up (`~1.80x` net XL-motor RPM after the `12:20` corner bevel reduction) to equalize left and right wheel speeds within ~3%.
- **Physical Tracking Calibration Options**: Because kit motor speeds and gear tooth counts are inferred from photos, verify straight-line tracking physically. You can swap `G20L`/`G12L` on the existing 2-stud Left motor mount for high-torque mode, or substitute optional spare gears from owned stock (not part of this baseline 340-piece BOM, such as `upper-gear-light-gray-round` 1:1 pairs on the 2-stud holes) if your physical motor RPM ratio differs.

### 3. 4-Corner Parallelogram Swing-Arm Coil Suspension & Twin-U-Joint Half-Shafts
- **Lower Wishbones & Clevises**: Eight `beam-l-2x4-light-gray` (`BL24` x8, 2 per corner) form double-shear lower clevises pinned with `pin-black` (`PBK`). Four `suspension-arm`s (`SA` x4) pivot on `axle-stop-dark-gray` (`ASD` x4) hinge shafts locked by `bush-light-gray` (`BLG` x4).
- **Upper Camber Guide Links & Uprights**: Eight `connector-perp-2l-gray` (`CP2` x8) anchored by `pin-axle-2l-black` (`PA2` x8) hinge four `beam-5l-gray` (`B5` x4) upper parallel camber links on `pin-2l-gray` (`P2G`, candidate frictionless) pins out to four `connector-h` (`CH` x4) wheel hub uprights.
- **Cross-Braced Shock Towers**: Eight `beam-t-3x3-blue` (`BT3` x8, 2 per corner) tied transversely by four `beam-9l-dark-gray` (`B9` x4) strut bars anchor two front `shock-yellow` (`SHY` x2) and two rear `shock-red` (`SHR` x2) coil springs down to the mid-span holes of `SA` (`P2G` x8).
- **Constant-Articulation Half-Shafts**: Each wheel is driven through an inner `universal-joint` (`UJ`), a short `~2L-3L` coupler axle (`AXS` from `spare-axle-assortment`), an outer `universal-joint` (`UJ`, 8 half-shaft U-joints + 2 center shaft U-joints = 10 total), and an `axle-stop-offset-black` (`ASO` x4) wheel stub shaft passing through `road-wheel-tire` (`WHL` x4), `BLG` (`x8`) hub spacers, and the central bearing hole of `CH`.

### 4. Centerline Electronics, Quick-Release Armor & Wrap-Around Bumpers
- **Balanced Power & RC Deck**: `battery-large` (`BAT` x1) mounts along the upper centerline on `beam-7l-light-gray` (`B7` x2) and `beam-3l-dark-gray` (`B3` x2) ear brackets; `receiver-looking` (`RX` x1) sits forward on `B5` (`x2`) cradle bars with `connector-short-two` (`CS2` x2) and `pin-blue` (`PBL` x4) clips. Controlled by `remote-dial` (`RC` x1).
- **Bumpers, Lamps & Canopy**: Four `beam-bent-11-5l-dark-gray` (`BB11` x4) on `B3` (`x4`) standoffs form wrap-around front and rear bumpers; `led-pair` (`LED` x1) seats in a front `B7` (`x1`) light bar with `CS2` (`x2`), `PA2` (`x2`), and `BLG` (`x2`) lamp collars, routed backward via `extension-lead` (`EXT` x1) under `B3` (`x2`) + `PBL` (`x2`) clips. Two `panel-5x11-white` (`PNL` x2) armor plates attach via tool-free `pin-red` (`PRD` x8) corners beneath two `BB11` (`x2`) upper roll arches (`PA2` x4), leaving a 1-stud central slot (`Y = 5`) for switch and receiver access.

## Stock Assumptions & Required Physical Checks

- **Zero Missing or Unknown-Only Parts**: All 51 BOM codes map to recorded owned `part_id`s with `known_quantity > 0` and aggregated demand `<= owned_known`. Unknown-only lots (`motor-gear-tan`, `motor-pin-red`, `motor-axle-assortment`) are completely excluded.
- **Assortment & Length Checks**: Measure and sort four `~7L-8L` (`AXL`) and four `~2L-3L` (`AXS`) axles from `spare-axle-assortment` (8 of 30 used) plus four `~6L` (`AXT`) axles from `beam-kit-axle-assortment` (4 of 11 used) against the 1:1 A4 axle ruler before building.
- **Batteries Not Included**: Household AA/AAA batteries for `battery-large` (`BAT`) and `remote-dial` (`RC`) are not recorded in owned stock; check molded polarity markings before inserting cells.
- **Skid-Steer Surface Friction & Suspension Geometry**: High-grip rubber `road-wheel-tire` (`WHL`) skid-turns crispest on smooth hard floors (tile, wood, linoleum); thick carpet increases lateral scrub torque. Verify `B5` upper link length matches `SA` hole spacing and that `ASO` spins freely inside `CH`'s center hole.

## Artifacts in This Folder

- [parts.json](parts.json) -- Strict stock-matched bill of materials (340 pieces, 51 codes, 0 shortages).
- [inventory-check.json](inventory-check.json) -- Exact CLI strict inventory verification output (`exit code 3`, `buildable_within_recorded_stock: true`).
- [VERIFICATION.md](VERIFICATION.md) -- Adversarial Stage 3 & Stage 5 QA audit report (`Verdict: PASS_WITH_PHYSICAL_CHECKS`).
- [instructions.md](instructions.md) -- Step-by-step human-readable assembly & calibration manual (13 steps).
- [guide.json](guide.json) -- Structured publication build source with cropped visual cards, 1:1 axle ruler, shaft sequences, and skid-steer truth table.
- [diagrams/](diagrams/) -- 18 editable vector JSON diagram sources (`hero.json`, `step-01a/b.json`, `step-02a/b.json`, `step-03.json`, `step-04a/b.json`, `step-05a/b.json`, `step-06.json`..`step-13.json`) and rendered `.svg` exports.
- [build-guide.pdf](build-guide.pdf) -- Illustrated 21-page publication-grade A4 assembly guide.
