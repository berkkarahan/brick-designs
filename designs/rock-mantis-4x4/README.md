# Rock Mantis 4x4

High-clearance, high-articulation 4WD RC rock crawler engineered strictly within recorded owned stock (`"origin": "authored"`). Designed for slow, high-torque indoor obstacle climbing over books, thresholds, and uneven cushions without relying on unverified differential spider gears or unowned ball joints.

## Artifacts & Documentation

- [Bill of Materials (`parts.json`)](parts.json): 46 requirement codes across 43 distinct inventory `part_id`s, 262 total pieces (zero unmapped or unknown-only parts).
- [Strict Stock Check (`inventory-check.json`)](inventory-check.json): machine-verified `check --strict --json` output (`buildable_within_recorded_stock: true`, zero shortages).
- [Adversarial Audit (`VERIFICATION.md`)](VERIFICATION.md): strict stock, assortment realism, phantom-part, physical/electrical honesty, and PDF visual QA log.
- [Step-by-Step Assembly Guide (`instructions.md`)](instructions.md): 13 explicit build steps with `(col, row)` coordinates, shaft stacking sequences, and per-step checks.
- [Structured Guide Source (`guide.json`)](guide.json) & [Editable Vector Diagrams (`diagrams/`)](diagrams/): 17 JSON diagram sources (`hero.json`, `step-01a.json`..`step-13.json`) and matching `.svg` exports (`diagrams/hero.svg`..`diagrams/step-13.svg`).
- [Illustrated Build Guide PDF (`build-guide.pdf`)](build-guide.pdf): 18-page visually QA-verified A4 assembly manual with cropped kit thumbnails, 1:1 axle ruler, vector isometric + hole-grid views, shaft stacking strips, and RC wiring/control table.

## Core Architecture & Subassemblies

1. **Central Skid-Belly 3:1 Transfer Chassis (Steps 01-02)**:
   - Twin horizontal `frame-5x11-dark-gray` (`CF1` x2) H-frames spaced `2L` vertically (`z = 0` lower skid deck, `z = +2` upper transfer deck) by four vertical `beam-l-3x5-black` (`BL35` x4) corner shock towers and flanked by full-length `beam-15l-light-gray` (`B15` x2) chassis rails locked with `pin-3l-black` (`P3B` x8).
   - `motor-xl-looking` (`MXL` x1) mounts to the upper H-frame crossbar (`z = +2, col 2`), driving `small-dark-gear` (`G8`, candidate 8T) on `axle-stop-offset-black` (`ASO5`) vertically into `upper-gear-dark-gray` (`G24`, candidate 24T) on the lower longitudinal `AX10` (candidate 10L) transfer output shaft (`3:1` high-torque reduction). Both shafts are double-supported by the H-frame front (`row 2`) and rear (`row 8`) crossbars.

2. **Rear Locked-Spool Live Axle & 4-Link Red Coilover Suspension (Steps 03-05)**:
   - One `frame-5x7` (`F57`, oriented `5L` wide x `7L` long) houses a 90-degree 1:1 `knob-gear-tan` (`KGT` x2) final drive (`1.0L x 1.0L` orthogonal offset) driving a one-piece solid rear axle (`AX12`, candidate 12L white axle from `beam-kit-axle-assortment`, `1/11` used) out to outboard `connector-perp-3l-center-pin-dark-gray` (`CP3C` x2) bearings carried between upper/lower `beam-9l-dark-gray` (`B9` x2) bridges on `beam-3l-dark-gray` (`B3` x4) risers.
   - Suspended on lower `suspension-arm` (`SA` x2) trailing links, upper `beam-7l-light-gray` (`B7` x2) links fitted with `connector-perp-2l-gray` (`CP2` x4) two-axis roll-articulation gimbals on `pin-2l-gray` (`P2G`), angled `shock-red` (`SR` x2) coilovers, and a concentric `6L`-span double-`universal-joint` (`UJ` x2 + `AX4`) rear propshaft.

3. **Front U-Joint Steered Live Axle & Yellow Coilover Suspension (Steps 06-07, 09)**:
   - Matching `frame-5x7` (`F57`) front housing with a second 90-degree `knob-gear-tan` (`KGT` x2) spool final drive feeds a transverse `AX8` (candidate 8L) inner shaft into left and right `universal-joint` (`UJ` x2) CV joints centered at kingpins `x = -2` and `x = +6`.
   - Open-center C-yoke steering knuckles (`beam-t-3x3-blue` `BT3` x4 pivoting on frictionless `pin-2l-gray` kingpins inside `z = +/-3` `beam-9l-dark-gray` `B9` x2 bridges) wrap cleanly above and below the `3L` universal joints, carrying outboard `CP3C` (x2) wheel bearings, `axle-stop-dark-gray` (`ASD4` x2) front wheel stub axles, and forward `connector-h` (`CH` x2) steering struts linked by a double-pinned laminated tie-rod (`beam-7l-light-gray` `B7` + `beam-5l-gray` `B5` x2).
   - Suspended on front lower `suspension-arm` (`SA` x2) leading links, gimbaled upper `beam-7l-light-gray` (`B7` x2 + `CP2` x4) bars, angled `shock-yellow` (`SY` x2) coilovers, and a concentric `6L`-span double-`universal-joint` (`UJ` x2 + `AX4`) front propshaft (6 `UJ` total across the model out of 10 owned).

4. **Axle-Mounted Folded 3:1 Linear-Actuator Steering Pod (Step 08)**:
   - Mounting both `linear-actuator` (`LA` x1) and `motor-l-looking` (`ML` x1) side-by-side (`7L` compact width) atop the front kingpin bridge via `beam-l-2x4-light-gray` (`BL24` x4) stanchions eliminates bump steer across full 4-link roll articulation and puts crawling weight bias over the front tires.
   - Parallel `2L` spur reduction (`G8` candidate 8T -> `G24S` candidate 24T light-gray round gear) triples steering force and slows actuator stroke for controllable dial input, while `LA`'s internal leadscrew holds front wheel angle against rocks without back-driving.

5. **Upper Power Deck, Exoskeleton Roll Cage & White Armor Shell (Steps 10-13)**:
   - `battery-large` (`BAT` x1) pins by its Technic mounting ears between two `beam-l-3x5-black` (`BL35` x2) saddle brackets with `receiver-looking` (`RX` x1) forward on `beam-5l-gray` (`B5` x2) crossbars and `remote-dial` (`RC` x1) paired for two-channel control.
   - Four `beam-bent-11-5l-dark-gray` (`BB11` x4) form two overhead roll-cage arches (`B5` x2 roof crossbars) and two lower rock-slider bars (`CP3P` x4 lateral standoffs), topped by two `panel-5x11-white` (`PNL` x2 + `B2` x4 tabs) roof and sloped-hood armor plates.

## Stock Assumptions & Required Physical Checks

- **Zero physical or CAD testing**: All geometry is derived from recorded kit imagery and standard-equivalent Technic `1L = 8 mm` pitch; mold tolerances and fit must be verified during dry-fit assembly.
- **Assortment & stopped-axle lengths**: `AX3` (1x ~3L), `AX4` (2x ~4L), `AX8` (1x ~8L), and `AX10` (1x ~10L) draw only 5 pieces total from the 30-piece `spare-axle-assortment`; `AX12` (1x ~12L white axle) draws 1 piece from the 11-piece `beam-kit-axle-assortment`. Measure all axles against the 1:1 PDF ruler before assembly.
- **Gear mesh & pin friction**: Confirm `G8` (8T) + `G24`/`G24S` (24T) tooth counts at `2L` (16 mm) center spacing, confirm `P2G` gray pins spin freely in suspension/steering pivots while `P2B`/`P3B` black pins hold with friction, and confirm whether motor shafts are fixed male cross-axles or removable starter axles.
- **Locked-spool scrub & actuator end-stops**: Front and rear locked-spool `knob-gear-tan` drives maximize off-road climbing traction without unverified `differential-housing` internals, so expect wider turning scrub on high-grip dry floors. Test `linear-actuator` stroke limits and internal end-stroke slip clutch unloaded before linking the tie-rod, and avoid pulsing past full steering lock.
- **Batteries not included**: Compatible AA/AAA cells for `battery-large` and `remote-dial` are not part of owned stock; verify voltage and polarity markings on the physical units before powering on.
