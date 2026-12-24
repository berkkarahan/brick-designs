# Verification Report -- Apex Skid-Runner

`Verdict: PASS_WITH_PHYSICAL_CHECKS`

## 1. Automated Stock & Schema Gate

- **Design file**: [parts.json](parts.json) (`"schema_version": 1`, `"origin": "authored"`, 51 requirement codes, 340 total pieces across 50 distinct stock `part_id`s).
- **Commands executed**:
  - `node tools/inventory.mjs check designs/apex-skid-runner --strict --json` -> **exit code `3`** (`status: "needs_verification"`, `buildable_within_recorded_stock: true`). Output saved byte-for-byte in [inventory-check.json](inventory-check.json).
  - `node tools/inventory.mjs validate` -> verified canonical stock, SHA-256 source hashes, and exact match between `inventory-check.json` and live `checkDesign()` output.
- **Stock audit breakdown (50 unique `part_id` rows)**:
  - `covered_by_recorded_stock`: **14 rows** (`beam-15l-light-gray`, `beam-11l-light-gray`, `beam-9l-dark-gray`, `beam-7l-light-gray`, `beam-5l-gray`, `beam-3l-dark-gray`, `beam-t-3x3-blue`, `beam-l-3x5-black`, `beam-l-2x4-light-gray`, `shock-yellow`, `shock-red`, `connector-h`, `road-wheel-tire`, `connector-short-two`).
  - `needs_verification`: **36 rows** (all mapped to real owned `part_id`s with `known_quantity > 0` and `required <= owned_known`; flagged honestly because source identity is `inferred`, `quantity_basis` is `visual_estimate` on motor-kit units, or axle length comes from a mixed assortment).
  - `shortage`: **0 rows**.
  - Unmapped (`part_id: null`): **0 rows**.
  - Unknown-only stock (`motor-gear-tan`, `motor-pin-red`, `motor-axle-assortment`): **0 used**.

## 2. Phantom-Part Audit

Cross-checked every structural, mechanical, fastener, and electronic noun across [README.md](README.md) (and downstream [instructions.md](instructions.md) / [guide.json](guide.json)) against [parts.json](parts.json):
- **Result**: **PASS (0 phantom parts)**. Every frame (`F57`, `FH11`), panel (`PNL`), straight/bent/L/T beam (`B15`, `B11`, `B9`, `B7`, `B5`, `B3`, `BB11`, `BT3`, `BL35`, `BL24`), suspension arm (`SA`), shock (`SHY`, `SHR`), upright (`CH`), universal joint (`UJ`), wheel (`WHL`), connector (`CP3`, `CP2`, `CS2`), gear (`G12T`, `G20T`, `G20L`, `G12L`, `GRG`, `G12D`), motor/electronic/light/cable unit (`ML`, `MXL`, `BAT`, `RX`, `RC`, `LED`, `EXT`), axle (`ASO`, `ASD`, `ASW`, `AXL`, `AXS`, `AXT`), bush (`BF`, `BH`, `BLG`), and pin (`P2B`, `PBK`, `P3B`, `P2G`, `PA2`, `PRD`, `PBL`) is explicitly budgeted in `parts.json`.
- Unowned AA/AAA batteries and optional spare-stock calibration gear substitutes are explicitly labeled as non-BOM items.

## 3. Assortment, Mechanical & Electrical Realism Audit

- **Mixed axle assortments (PASS)**:
  - `spare-axle-assortment` (`owned_known: 30`): requests only **8 pieces total** (`AXL` x4 at `~7L-8L` + `AXS` x4 at `~2L-3L`), leaving 22 spare axles.
  - `beam-kit-axle-assortment` (`owned_known: 11`): requests **4 pieces** (`AXT` x4 at `~6L`). Across the 41 combined mixed axles from both kits, selecting four short `~2L-3L`, four `~6L`, and four `~7L-8L` shafts is realistic; `+/- 0.5L..1L` length variation can be shimmed with `BF`/`BH`/`BLG` bushes.
  - Dedicated stopped axles (`ASO` x4, `ASD` x4, `ASW` x2) handle all wheel stub, lower swing-arm hinge, and motor input positions.
- **Motor-kit visual estimates (PASS)**: Requests at most `1` each of `motor-l-looking`, `motor-xl-looking`, `battery-large`, `receiver-looking`, `remote-dial`, `led-pair`, and `extension-lead` (each `owned_known: 1`). `led-pair` is treated as a single wired twin-capsule harness, and `road-wheel-tire` (`x4`) is kept as complete wheel-and-tire assemblies.
- **Honesty & claim boundaries (PASS)**: No physical build test, CAD collision simulation, exact molded tooth count, or electrical test is claimed. Schematic diagrams in `diagrams/` are assembly illustrations only.

## 4. Required Physical Checks Before & During Build

1. **Batteries & Electrical Bench Test (`inventory/sources/motor-kit.png`)**:
   - Required AA/AAA cells for `battery-large` (`BAT`) and `remote-dial` (`RC`) are **not recorded in owned inventory**. Inspect battery compartments for voltage/cell type and polarity markings.
   - Before chassis assembly, connect `BAT -> RX`, plug `ML` into Channel A and `MXL` into Channel B, test independent forward/reverse control from `RC`, and confirm `LED` + `EXT` plug stacking.
2. **XL-vs-L Motor Speed-Equalization & Straight-Line Tracking (`inventory/sources/motor-kit.png`, `inventory/sources/spare-parts-kit.png`)**:
   - `ML` (`motor-l-looking`) uses `G20L -> G12L` on a 2-stud center distance while slower, higher-torque `MXL` (`motor-xl-looking`) uses `GRG -> G12D` on a 3-stud center distance.
   - Count actual teeth on `G20L`, `G12L`, `GRG`, `G12D`, `G12T`, and `G20T`, verify smooth mesh without binding on the `BL35` vertical motor plates and `F57` corner pods, and test straight-line tracking on a flat floor. If tracking drifts left or right, swap the primary gear ratio on the multi-hole `BL35` mount using owned spare gears.
3. **Skid-Steer Tire Scrub Friction (`inventory/sources/spare-parts-kit.png`)**:
   - Four-wheel skid turning with rubber `road-wheel-tire` (`WHL` x4) requires lateral tire slip during spin turns. Run zero-radius spins on smooth hard surfaces (tile, wood, laminate); high-pile carpet creates high lateral scrub torque and may stall the geared-up `MXL` or `ML` drivetrains.
4. **Swing-Arm Camber Arc, Plunge & U-Joint Articulation (`inventory/sources/spare-parts-kit.png`, `inventory/sources/beam-frame-kit.jpg`)**:
   - Measure `suspension-arm` (`SA`) pivot-to-pivot length against the `beam-5l-gray` (`B5`) upper camber link and confirm `pin-2l-gray` (`P2G`) acts as a low-friction pivot.
   - Compress and extend all four `SHY` (front) and `SHR` (rear) shocks through full stroke while spinning the wheels by hand to confirm `AXS` remains seated inside both inner and outer `universal-joint` (`UJ`) sockets without bottoming out or pulling free, and confirm `axle-stop-offset-black` (`ASO`) spins freely inside `connector-h` (`CH`).

## 5. PDF Visual QA

- **Rendered output**: [build-guide.pdf](build-guide.pdf) (**21 pages**, A4 portrait) plus **18 matching vector SVG exports** (`diagrams/hero.svg`, `step-01a.svg`, `step-01b.svg`, `step-02a.svg`, `step-02b.svg`, `step-03.svg`, `step-04a.svg`, `step-04b.svg`, `step-05a.svg`, `step-05b.svg`, `step-06.svg`..`step-13.svg`).
- **Renderer & validation commands**:
  - `.venv/bin/python tools/render_guide.py designs/apex-skid-runner --validate-only` -> `Guide source valid` (exact step-to-BOM reconciliation across all 340 pieces / 51 codes + automatic strict inventory check).
  - `.venv/bin/python tools/render_guide.py designs/apex-skid-runner --render-pngs .tmp/qa-apex-skid-runner`
  - **Fonts**: Pure ASCII text across `parts.json`, `guide.json`, and `diagrams/*.json` rendered cleanly with built-in `Helvetica` / `Helvetica-Bold` (zero missing glyphs or tofu boxes on any OS).
- **Page-by-page PNG inspection (`page-01.png` through `page-21.png`)**:
  - **Page 01**: Cover page with teal top accent bar, `APEX SKID-RUNNER / ILLUSTRATED 4X4 RC BUILD GUIDE` kicker, isometric `hero.json` assembly illustration, 13-step summary highlight card, color legend, amber pre-build callout, and honest prototype notice.
  - **Pages 02-06**: Five categorized visual part-sorting pages covering all 51 codes with cropped source photos from `inventory/sources/beam-frame-kit.jpg`, `spare-parts-kit.png`, and `motor-kit.png`, plus a true-scale `1:1` (`1L = 8 mm`) A4 `AxleRuler` on Page 05 for `AXS`, `ASD`, `ASW`, `ASO`, `AXT`, and `AXL`.
  - **Pages 07-19**: Thirteen self-contained single-page assembly steps (`01` through `13`), including multi-panel isometric + `hole_grid` coordinate maps (`Steps 01, 02, 04, 05`), `AxleSequence` stacking strips (`Steps 03, 09`), photo-based wiring schematic + 6-row Skid-Steer Control & Motion Truth Table (`Step 13`, `parts: []`), and amber `Check` cards on every step.
  - **Pages 20-21**: Complete 51-code reconciliation table (`340` total pieces), pre-power-on checklist, honest scope limitations, and source citations (`01 / 21` .. `21 / 21` pagination).
- **Visual defects caught and resolved during QA**:
  1. Added explicit `stroke_width` on all `rect`/`roundrect` primitives so ReportLab never falls back to rectangle width as line thickness.
  2. Shortened step headers (`<= 455pt` at 16pt bold) and `part_visuals` card labels (`<= 65.5pt` at 8pt bold) so narrow 6-column step part trays never clip or overflow.
  3. Compacted `step-03.json` and `step-13.json` vertical heights so all 13 steps fit cleanly at one page per step with zero orphan overflow pages (reducing page count from 23 to 21 crisp pages).
  4. Tightened normalized thumbnail crops on `BB11`, `CH`, `G12L`, `G12D`, `G20T`, `G12T`, `BAT`, `AXL`, `PRD`, `PBL`, and `PBK` to eliminate adjacent part corners and label specks, and trimmed the `Step 12` centerline orange wire rule so it never crosses the `Y=5 OPEN SLOT` label.
- **Cleanup**: Removed temporary `.tmp/qa-apex-skid-runner/` directory after final PNG sign-off.
