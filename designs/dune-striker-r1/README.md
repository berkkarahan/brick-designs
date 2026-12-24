# Dune Striker R1

Low-slung, rear-wheel-drive RC open-wheel desert buggy authored strictly within recorded owned stock (`inventory/parts.json`). Features a twin-H-frame central spine, white `panel-5x11-white` side pods, an angled `beam-bent-11-5l-dark-gray` roll cage with working `led-pair` nose headlights, 4-wheel coil-spring suspension (`shock-yellow` x2 front, `shock-red` x2 rear), bump-steer-free front worm-reduced rack-and-pinion steering (`motor-m-looking`), and an enclosed rear trailing-arm drive pod (`motor-xl-looking`).

## Artifacts

- [Bill of materials (`parts.json`)](parts.json): 46 requirement lines, 232 total pieces, 100% mapped to recorded owned stock (`"origin": "authored"`).
- [Strict stock check (`inventory-check.json`)](inventory-check.json): CLI output from `node tools/inventory.mjs check designs/dune-striker-r1 --strict --json`.
- [Adversarial verification & QA (`VERIFICATION.md`)](VERIFICATION.md): strict inventory, assortment realism, phantom-part, physical honesty, and PDF visual QA record.
- [Step-by-step assembly instructions (`instructions.md`)](instructions.md): 14 explicit build and RC bench-test steps with `(col, row)` frame coordinates, shaft stacking sequences, and control truth table.
- [Structured guide source (`guide.json`)](guide.json) & [Editable vector diagrams (`diagrams/`)](diagrams/): 18 pure-ASCII JSON schematic sources (`hero.json`, `step-01a/b.json` .. `step-14.json`) and matching `.svg` vector exports (`hero.svg`, `step-01a/b.svg` .. `step-14.svg`).
- [Illustrated assembly guide (`build-guide.pdf`)](build-guide.pdf): 21-page publication-grade A4 PDF featuring cropped source kit photos, 4 categorized part-sorting pages, a true-scale 1:1 A4 axle ruler (`1L = 8 mm`), 14 single-page illustrated steps, and a 46-row BOM reconciliation & pre-run safety summary.

## Mechanical Architecture & Subassemblies

1. **Central Twin-H-Frame Spine & Power Core (`F511` x2, `BL15` x2, `BW13` x2, `PNL11` x2, `BAT` x1, `RX` x1)**:
   - Two `frame-5x11-dark-gray` (`F511`, oriented 5 studs wide `cols 0..4` x 11 studs long `rows 0..10`) butt-join inline into a 22-stud core, spliced externally by two `beam-15l-light-gray` (`BL15`) lower rails and internally by two `beam-3l-dark-gray` (`BD3`) plates (`P2B` x12).
   - Four `beam-7l-light-gray` (`BL7`) crossbeams form the central battery floor supports, front bumper bar, and rear shock-tower brace. Four `beam-l-3x5-black` (`BL35`) vertical shock towers and two `beam-13l-white` (`BW13`) upper deck rails cradle `battery-large` (`BAT`) low in the center of gravity with `receiver-looking` (`RX`) accessible on top, flanked by two `panel-5x11-white` (`PNL11`) desert side pods (`PBK` x12).

2. **Front Parallel-Link Sprung Steering Subframe (`F57` x2, `SYEL` x2, `MM` x1, `GWM` -> `GUG`/`GSD` -> `GRK`)**:
   - Four `beam-5l-gray` (`BG5`) parallel 4-bar leading links on frictionless `pin-2l-gray` (`P2G` x8) pivots suspend a 7-stud-wide `frame-5x7` (`F57`) front module against two `shock-yellow` (`SYEL`) coil springs (`P2G` x4) and `connector-perp-3l-2pin-gray` (`CP3` x2) risers.
   - Because `motor-m-looking` (`MM`, extended by `extension-lead` `EXT`), the `worm-small-gray` (`GWM` on `AXS` ~6L shaft with `BF` thrust bushes) -> `upper-gear-light-gray` (`GUG`) -> common `axle-stop-dark-gray` (`ASD`) vertical shaft -> `small-dark-gear` (`GSD`) -> `gear-rack-black` (`GRK`) steering gearbox, `connector-straight-three` (`CS3` x2) tie-rods, and `connector-h` (`CH` x2) + `beam-t-3x3-blue` (`BT33` x2) steering knuckles (on `P3B` kingpins inside `BD3` x4 yokes) all travel vertically together on the front module, vertical wheel travel introduces **zero bump-steer**.
   - Front `road-wheel-tire` (`WHL` x2) spin on `axle-stop-offset-black` (`ASO` x2) stub axles spaced with `bush-half` (`BH` x4) and locked inboard by `bush-full` (`BF` x2).

3. **Rear Triangulated Trailing-Arm Drive Pod (`F57` x2, `SRED` x2, `SARM` x2, `BD9` x2, `MXL` x1, `GBT` x2 -> `GDG` -> `GLRG`)**:
   - Two 5-wide x 7-long `frame-5x7` (`F57`) frames clamped by four `beam-l-2x4-light-gray` (`BL24`) vertical plates (`PBK` x12) house `motor-xl-looking` (`MXL`) longitudinally (`PBK` x4).
   - Torque flows through a ~5L longitudinal `AXS` shaft and 90-degree `flat-bevel-tan` (`GBT` x2) bevel stage onto a ~7L transverse `AXS` countershaft carrying `upper-gear-dark-gray` (`GDG`), dropping power vertically to `large-ring-gear-black` (`GLRG`) on the ~11L solid `AXS` rear live axle (`BLG` x6 bushes) driving both rear `road-wheel-tire` (`WHL` x2, locked with `BF` x4). Zero reliance is placed on unverified internal spider gears of `differential-housing`.
   - Two upper `beam-9l-dark-gray` (`BD9`, `PBK` x4) arms and two lower `suspension-arm` (`SARM`) links share a single coaxial front swing-arm hinge axle (`AXB` ~8L at rear `F511` `row 9`, locked with `BLG` x2, with a second `AXB` ~7L + `BLG` x2 pinning `SARM` rear eyes to lower `F57`) suspended by stiffer `shock-red` (`SRED` x2 on `P2G` x4).

4. **Desert Roll Cage & Twin LED Nose Pods (`BENT11` x4, `BG5` x2, `CP3` x6, `PA2` x16, `LED` x1)**:
   - Four `beam-bent-11-5l-dark-gray` (`BENT11`) liftarms form left/right cabin roof arches and rear engine-bay buttresses, bridged by two `beam-5l-gray` (`BG5`) roof headers using `connector-perp-3l-2pin-gray` (`CP3` x4) and `pin-axle-2l-black` (`PA2` x14) matching the bent beams' end cross-axle holes.
   - Two additional `CP3` bezels (`PA2` x2) mount the wired `led-pair` (`LED`) capsules onto the front `BL7` bumper bar, paired with handheld `remote-dial` (`RC`).

## Stock Assumptions & Required Physical Checks

- **Schematic prototype only**: No physical build, CAD collision check, or electrical load test has been performed yet.
- **Batteries not recorded in stock**: `battery-large` (`BAT`) and `remote-dial` (`RC`) require user-supplied AA/AAA cells; inspect compartment markings and polarity before powering on.
- **Worm-steering stall discipline**: `worm-small-gray` (`GWM`) has no internal slip clutch. Pulse `remote-dial` steering briefly and release immediately before `gear-rack-black` (`GRK`) hits mechanical end-of-travel limits so `motor-m-looking` (`MM`) never stalls.
- **Gear mesh & axle measurements**: Tooth counts and pitch diameters of `GWM`, `GUG`, `GSD`, `GRK`, `GBT`, `GDG`, and `GLRG` are inferred from product images; select the vertical hole pair on `BL24` side plates that produces smooth backlash-free rotation, and measure the 4 axles drawn from `spare-axle-assortment` (`~5L, ~6L, ~7L, ~11L`) and 2 axles from `beam-kit-axle-assortment` (`~7L, ~8L`) against the 1:1 axle ruler in `build-guide.pdf`.
- **Pin friction & shock travel**: Confirm `pin-2l-gray` (`P2G`) spins freely at suspension/tie-rod/shock pivots and swap vertical kingpins `P3B` if friction binds steering return.
