# Adversarial Verification Report — Rock Mantis 4x4

Verdict: PASS_WITH_PHYSICAL_CHECKS

## 1. Commands Executed & Automated Gate Results

- `node tools/inventory.mjs check designs/rock-mantis-4x4 --strict --json`
  - **Exit code**: `3` (`needs_verification`)
  - **`origin`**: `"authored"`, **`strict`**: `true`
  - **`buildable_within_recorded_stock`**: `true`
  - **Saved byte-for-byte to**: [inventory-check.json](inventory-check.json)
- **Stock Row Breakdown (46 requirement codes -> 43 distinct inventory `part_id`s, 262 total pieces)**:
  - `covered_by_recorded_stock`: **13** part IDs (`beam-15l-light-gray`, `beam-9l-dark-gray`, `beam-7l-light-gray`, `beam-5l-gray`, `beam-3l-dark-gray`, `beam-2l-dark-gray`, `beam-l-3x5-black`, `beam-l-2x4-light-gray`, `beam-t-3x3-blue`, `shock-yellow`, `shock-red`, `connector-h`, `road-wheel-tire`).
  - `needs_verification`: **30** part IDs (all mapped with `part_id !== null`, `owned_known > 0`, and `required <= owned_known`; flagged honestly for candidate dimensions, tooth counts, assortment length selection, pin friction type, or visual-estimate motor-kit electronics).
  - `shortage`: **0** (`0` unmapped/null parts, `0` unknown-only stock lots, `0` over-ceiling counts).
  - Unknown-only lots (`motor-gear-tan`, `motor-pin-red`, `motor-axle-assortment`) are **strictly excluded** (`0` used).

## 2. Assortment Realism Audit

- **`spare-axle-assortment` (`5` requested / `30` owned)**:
  - `AX3` (candidate 3L, qty 1), `AX4` (candidate 4L, qty 2), `AX8` (candidate 8L, qty 1), `AX10` (candidate 10L, qty 1).
  - Requesting 5 axles spread across 4 length tiers (max 2 of any single length) matches the 8-tier stepped distribution shown in `inventory/sources/spare-parts-kit.png`.
- **`beam-kit-axle-assortment` (`1` requested / `11` owned)**:
  - `AX12` (candidate 12L = 96 mm long white axle, qty 1) corresponds to the single longest white axle at the base of the `1set/11pcs` bundle in `inventory/sources/beam-frame-kit.jpg`.
  - **Fallback documented**: If the physical long white axle measures `11L` (`88 mm`) instead of `12L` (`96 mm`), omit the two outboard `0.5L` half-bushes (`BH`) on the rear hubs so full `1.0L` wheel-hub engagement is preserved.
- **Pin & Bush Ceilings**:
  - `pin-2l-black` (`46 / 50`), `pin-2l-gray` (`31 / 50`), `pin-axle-2l-black` (`24 / 50`), `pin-3l-black` (`22 / 50`), `bush-light-gray` (`12 / 50`), `bush-half` (`6 / 10`), `bush-full` (`2 / 10`) all remain within recorded counts with spare margin.

## 3. Phantom-Part Cross-Check

- Audited every structural, mechanical, and electrical noun in `README.md` (and verified step-by-step against `parts.json`, `instructions.md`, and `guide.json`):
  - Every frame (`CF1`, `F57`), panel (`PNL`), straight/bent/L/T liftarm (`B15`, `B9`, `B7`, `B5`, `B3`, `B2`, `BB11`, `BL35`, `BL24`, `BT3`), suspension arm (`SA`), shock (`SY`, `SR`), actuator (`LA`), universal joint (`UJ`), connector (`CH`, `CP2`, `CP3P`, `CP3C`), gear (`KGT`, `G8`, `G24`, `G24S`), wheel (`WHL`), axle (`ASD4`, `ASO5`, `AX3`, `AX4`, `AX8`, `AX10`, `AX12`), bush (`BF`, `BH`, `BLG`), fastener (`P2G`, `P2B`, `P3B`, `PA2B`), motor (`MXL`, `ML`), and control unit (`BAT`, `RX`, `RC`) maps 1-to-1 to a counted requirement in `parts.json`.
  - `differential-housing` is **not used**, avoiding any unverified assumption that internal bevel spider gears are included.
  - `road-wheel-tire` (x4) and motor leads are kept intact as complete assemblies.
  - Zero phantom bricks, plates, ball joints, or uncounted fasteners appear anywhere in prose or diagrams.

## 4. Physical, Mechanical & Electrical Honesty Audit

- No physical build test, CAD collision simulation, guaranteed mold tolerance, or verified gear tooth count is claimed.
- **Required Physical Checks Before & During Build**:
  1. **Unowned Batteries & Polarity**: AA/AAA cells for `battery-large` (`BAT`) and `remote-dial` (`RC`) are not recorded in owned inventory. Inspect battery compartment markings for cell size, voltage, and polarity before inserting cells.
  2. **Bench-Test Electronics & Motor Shafts First**: Pair `RC` and `RX` on the bench before Step 02. Verify independent two-channel reversible control of `MXL` (Channel A) and `ML` (Channel B), and check whether the black cross-axles visible on `MXL` and `ML` in `inventory/sources/motor-kit.png` are permanently fixed male shafts or removable starter axles in female sockets.
  3. **Linear-Actuator Stroke & Internal Slip Clutch (`LA`)**: Before pinning the steering tie-rod in Step 08, drive `LA` briefly via the `3:1` `G8 -> G24S` gear pair at low dial input to measure total extension stroke (`~2L-3L`) and confirm whether `LA` contains an internal end-of-travel slip clutch. Center the piston at mid-stroke prior to pinning `ASO5`, and release the steering dial immediately at left/right steering lock if no slip clutch clicks.
  4. **Universal-Joint Phasing & Articulation Angle (`UJ` x6)**: Align the inner yokes of both `UJ` joints on the rear propshaft (`Step 05`) and front propshaft (`Step 09`) in the **same plane** (in-phase) to prevent rotational speed pulsing. Verify that combined 4-link suspension droop plus front steering lock does not push any `UJ` past its physical binding limit (`~30-35 deg`).
  5. **Locked-Spool Solid-Axle Scrub Radius**: Front and rear `knob-gear-tan` (`KGT`) right-angle drives act as locked 4WD spools without differential slip. This maximizes rock-climbing traction when one wheel lifts, but produces tire scrub and wider turning circles on high-grip flat floors; test on low-to-medium friction indoor obstacles.
  6. **Gear Teeth, Frame Holes & Pin Friction**: Count teeth on `G8` (candidate 8T) and `G24`/`G24S` (candidate 24T) to confirm smooth `2L` (`16 mm`) center mesh, verify hole layouts on `CF1` (`5 x 11` H-frame) and `F57` (`5 x 7` frame), and confirm `P2G` gray pins rotate freely in suspension/kingpin joints while `P2B`/`P3B` black pins hold structurally.

## 5. Source Provenance

- `inventory/sources/spare-parts-kit.png` (`initial-spare-kit` manifest)
- `inventory/sources/motor-kit.png` (`initial-motor-kit` manifest)
- `inventory/sources/beam-frame-kit.jpg` (`beam-frame-kit` manifest)
- Canonical stock ledger: `inventory/parts.json`

## 6. PDF Visual QA

- **Renderer command**: `.venv/bin/python tools/render_guide.py designs/rock-mantis-4x4 --render-pngs .tmp/qa-rock-mantis-4x4`
- **Fonts**: Built-in PDF `Helvetica` / `Helvetica-Bold` (100% pure-ASCII source across `parts.json`, `guide.json`, `instructions.md`, and `diagrams/*.json` — portable across all operating systems without external font dependencies).
- **Output artifacts**: `designs/rock-mantis-4x4/build-guide.pdf` (**18 pages**, A4 portrait) and **17** matching editable vector exports in `designs/rock-mantis-4x4/diagrams/*.svg` (`hero.svg`, `step-01a.svg`, `step-01b.svg`, `step-02.svg`, `step-03a.svg`, `step-03b.svg`, `step-04.svg`, `step-05.svg`, `step-06a.svg`, `step-06b.svg`, `step-07.svg`, `step-08.svg`, `step-09.svg`, `step-10.svg`, `step-11.svg`, `step-12.svg`, `step-13.svg`).
- **Page-by-page PNG inspection (`page-01.png` through `page-18.png` at 130 DPI)**:
  - **Page 01**: Cover page with teal top bar, workflow strip, `hero.json` crawler obstacle-climbing diagram, 13-step/46-code/262-piece summary card, color legend, single-prefix `Before building` amber callout, and honest prototype disclaimer.
  - **Pages 02-04**: Three categorized visual part-sorting pages covering all 46 part codes with tightened normalized `[x, y, w, h]` product crops from `beam-frame-kit.jpg`, `spare-parts-kit.png`, and `motor-kit.png`, plus a 5-bar true-scale `1:1` (`1L = 8 mm`) A4 axle ruler on Page 04.
  - **Pages 05-17**: Thirteen single-page assembly steps (`01` through `13`), each fitting cleanly on one A4 page with visual parts-added trays (`parts: []` / `Add: No new parts` on Step 13), `axle_sequence` shaft stacking strips (Steps 01, 03, 07), side-by-side isometric + `hole_grid` coordinate panels (Steps 01, 03, 06), photo-embedded RC wiring diagram + 2-channel control truth table (Step 13), and bottom amber `Check` cards.
  - **Page 18**: Final parts reconciliation table (`262` total pieces across Steps 01-13), pre-power-on checklist, scope/honesty limits, and source citations.
- **Visual defects caught & resolved during QA iterations**:
  - Shortened all 46 `part_visuals` labels to `<= 14` chars and notes to `<= 28` chars so narrow 6-column step-tray `PartCard`s never overflow or clip at card borders.
  - Eliminated 3 trailing card page-spills (Group 3 note, Step 01 `Check`, Step 07 `Check`) by tightening diagram heights and consolidating Group 3's assortment note, bringing the manual from 21 pages to 18 crisp full pages.
  - Tightened normalized crop boxes on `BB11`, `SA`, `SY`, `SR`, `CH`, `G8`, `AX3`, and `BH` to remove adjacent red `xN` labels and neighbor part edges, and repositioned labels in `hero.json`, `step-02.json`, `step-03b.json`, `step-05.json`, `step-06b.json`, `step-08.json`, `step-09.json`, `step-11.json`, and `step-13.json` for zero text/line overlap.
- **Cleanup**: Removed temporary `.tmp/qa-rock-mantis-4x4/` PNG renders after final inspection passed.
- **Remaining physical limitations**: Schematic vector diagrams and cropped kit thumbnails aid part recognition and assembly topology only; physical fit, gear tooth counts, linear-actuator end-stop clutch behavior, U-joint angle limits, and user-supplied battery compatibility still require physical verification during build.
