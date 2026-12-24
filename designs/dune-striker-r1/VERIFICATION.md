# Adversarial Verification — Dune Striker R1

Verdict: PASS_WITH_PHYSICAL_CHECKS

## 1. Commands Executed & Automated Gate Results

- `node tools/inventory.mjs check designs/dune-striker-r1 --strict --json` -> **Exit code `3`** (`status: "needs_verification"`, `buildable_within_recorded_stock: true`).
- Exact stdout saved to [inventory-check.json](inventory-check.json).
- Schema check: `parts.json` uses `"schema_version": 1` and `"origin": "authored"`.

### Stock Audit Summary
- **Total requirement lines**: 46 unique part codes mapping 1-to-1 to 46 distinct inventory `part_id`s (232 total pieces).
- **`covered_by_recorded_stock`**: 14 rows (`BL15`, `BW13`, `BD9`, `BL7`, `BG5`, `BD3`, `BL35`, `BL24`, `BT33`, `SYEL`, `SRED`, `CH`, `CS3`, `WHL`).
- **`needs_verification`**: 32 rows (all within recorded `owned_known` ceilings; flagged honestly for physical verification of inferred dimensions, gear tooth counts, assortment sub-lengths, pin friction, or visual-estimate motor-kit electronics).
- **`shortage`**: **0 rows** (zero `unmapped_missing_part`, zero `unknown_stock_unbacked`, zero `exceeds_recorded_stock`, zero `exceeds_known_stock`).
- **Unknown-only lots avoided**: `motor-gear-tan`, `motor-pin-red`, and `motor-axle-assortment` (`known_quantity: 0`) are excluded completely.

## 2. Assortment Realism Audit

- **`spare-axle-assortment` (`AXS`)**: Requests **4 of 30** pieces (`13.3%` of pool), distributed across **4 distinct length classes** (`1x ~5L` rear bevel input, `1x ~6L` front worm shaft, `1x ~7L` rear transverse countershaft, `1x ~11L` solid rear live axle). Does not hoard any single axle length; product image [inventory/sources/spare-parts-kit.png](../../inventory/sources/spare-parts-kit.png) shows 8 distinct step-length bundles totaling 30 axles.
- **`beam-kit-axle-assortment` (`AXB`)**: Requests **2 of 11** pieces (`1x ~8L` main coaxial rear swing-arm pivot axle and `1x ~7L` lower trailing-arm cross-axle). Product image [inventory/sources/beam-frame-kit.jpg](../../inventory/sources/beam-frame-kit.jpg) shows 11 axles across 8 graduated lengths including multiple medium-long 7L-11L bars.
- **Dedicated stop-axles**: Front wheel stubs use `axle-stop-offset-black` (`ASO`, 2 of 4 owned) and the front vertical steering shaft uses `axle-stop-dark-gray` (`ASD`, 1 of 4 owned), keeping mixed assortment demand minimal.
- **Fastener pools**: Structural friction pins split cleanly across `pin-2l-black` (`P2B`, 42 of 50 from beam/frame kit) and `pin-black` (`PBK`, 34 of 50 from spare-parts kit), leaving generous spare margin in both kits alongside `pin-2l-gray` (`P2G`, 20 of 50), `pin-3l-black` (`P3B`, 6 of 50), and `pin-axle-2l-black` (`PA2`, 16 of 50).

## 3. Phantom-Part Cross-Check

Every structural, mechanical, fastener, wheel, shock, gear, cable, light, and electronic part referenced in [README.md](README.md) (and subsequently verified across [instructions.md](instructions.md), [guide.json](guide.json), and `diagrams/*.json`) maps explicitly to a counted requirement code in [parts.json](parts.json):
- Zero uncounted beams, bricks, plates, extra bushes, loose pins, or spare cables.
- `road-wheel-tire` (`WHL` x4) is used strictly as 4 complete rim-and-tire assemblies.
- `led-pair` (`LED` x1) is treated strictly as 1 wired Y-pair with two light ends, not two independent channels.
- `motor-xl-looking` (`MXL` x1) and `motor-m-looking` (`MM` x1) rely on their permanently attached leads plus the single counted `extension-lead` (`EXT` x1) for front suspension slack.
- `differential-housing` is intentionally **not** used in the build so propulsion never depends on unverified internal spider bevel gears.
- AA/AAA cells are explicitly disclosed as user-supplied consumables not recorded in `inventory/parts.json`.

## 4. Physical, Mechanical & Electrical Honesty Audit

No physical build, CAD fit simulation, or live electrical bench test is claimed. Builders must perform the following **Required Physical Checks** before full-speed operation:

1. **AA/AAA Batteries & Polarity**: Batteries for `battery-large` (`BAT`) and `remote-dial` (`RC`) are not owned in stock. Inspect molded voltage/cell markings and polarity inside both battery compartments before inserting cells.
2. **Electronic Bench Test & Plug Compatibility**: Before enclosing `BAT` inside the white side pods, bench-test `BAT` + `receiver-looking` (`RX`) + `remote-dial` (`RC`) + `MXL` + `MM` + `EXT` + `LED`. Confirm independent two-channel control and verify whether `LED` stacks onto `BAT` or shares a receiver output header.
3. **Worm-Steering End-of-Travel Stall Discipline**: `worm-small-gray` (`GWM`) driving `upper-gear-light-gray` (`GUG`) slows down bang-bang remote inputs and resists bump kickback, but lacks an internal slip clutch. Pulse steering inputs briefly and release immediately before `gear-rack-black` (`GRK`) reaches its mechanical travel stops so `motor-m-looking` (`MM`) never stalls under power.
4. **Unverified Gear Teeth & Center-Distance Tuning**: Tooth counts and pitch diameters of `GWM`, `GUG`, `GSD`, `GRK`, `GBT`, `GDG`, and `GLRG` are inferred from kit photos ([inventory/sources/spare-parts-kit.png](../../inventory/sources/spare-parts-kit.png)). During Step 09, pin the four `beam-l-2x4-light-gray` (`BL24`) vertical gearbox side plates into the hole pair that yields smooth, non-binding tooth engagement between `GDG` and `GLRG`.
5. **Frame, Panel, Suspension Arm & Axle Verification**: Physically confirm `frame-5x11-dark-gray` (`F511`) and `frame-5x7` (`F57`) hole counts, `panel-5x11-white` (`PNL11`) corner hole alignment, `suspension-arm` (`SARM`) hole-to-hole span (aligning lower rear `F57` pin row to match), `shock-yellow` (`SYEL`) vs `shock-red` (`SRED`) free length/rate, and exact lengths of `AXS`/`AXB`/`ASO`/`ASD` against the 1:1 A4 axle ruler.
6. **Pivot Friction Check**: Confirm `pin-2l-gray` (`P2G`) rotates freely without friction ridges at the 4-bar front links, tie-rods, and shock eyes, and confirm `pin-black` (`PBK`) acts as a 2L structural pin. If `pin-3l-black` (`P3B`) introduces excess steering kingpin drag in Step 04, substitute two spare `pin-2l-gray` pins per knuckle.

## 5. PDF Visual QA

- **Renderer command**: `.venv/bin/python tools/render_guide.py designs/dune-striker-r1 --render-pngs .tmp/qa-dune-striker-r1/pages` (validated via `--validate-only` and live strict inventory compliance check).
- **Typography & character set**: Built-in `Helvetica` / `Helvetica-Bold` with 100% pure-ASCII text coverage verified across `parts.json`, `guide.json`, and all 18 `diagrams/*.json` / `diagrams/*.svg` files (zero missing glyphs or tofu boxes on any OS).
- **Final page count & structure**: **21 pages** (`01 / 21` through `21 / 21`, A4 portrait):
  - **Page 01**: Cover page with teal top accent bar, kicker, workflow strip, 3/4 isometric `diagrams/hero.json` schematic card, 14-step/232-piece highlight card, color legend, amber pre-build battery/bench-test/worm-care callout, and honest prototype disclaimer.
  - **Pages 02-05**: Four categorized visual part-sorting pages (`Part Group 1` through `Part Group 4`, covering all 46 codes / 232 pieces) with verified normalized `[x, y, w, h]` crops from `inventory/sources/beam-frame-kit.jpg`, `inventory/sources/spare-parts-kit.png`, and `inventory/sources/motor-kit.png`, plus a true-scale 1:1 A4 Axle Ruler (`1L = 8 mm` across `4L, 5L, 6L, 7L, 8L, 11L`) on Page 05.
  - **Pages 06-19**: Fourteen 1-page-per-step assembly and RC testing pages (Steps `01` through `14`), including horizontal visual parts-added trays (`<= 5` codes per step so zero card labels or notes truncate), `axle_sequence` directional stacking strips (Steps `06`, `09`, `11`), side-by-side isometric + 2D `(col, row)` `hole_grid` panels (Steps `01`, `03`, `05`, `08`), photo-assisted RC wiring topology + 5-row Control & Worm-Safety Truth Table (Step `14`, Page `19`), and bottom amber `Check` callouts on every step.
  - **Pages 20-21**: Final 46-row BOM reconciliation table (`Part / code`, `Total`, `Distribution`), pre-power-on checklist card, honest validation scope statement, and source asset citations.
- **Visual QA defects caught & resolved before sign-off**:
  1. Added explicit `stroke_width` on all `rect`/`roundrect`/`circle`/`ellipse` diagram primitives after first-pass PNG inspection caught ReportLab falling back to `rect["width"]` as border thickness on Step 11 (`step-11.json`) and Step 12 (`step-12.json`).
  2. Adjusted `hole_grid` pitch/offset in `step-01b.json`, arrow/label coordinates in `step-03a.json`, `step-06.json`, `step-08a.json`, `step-12.json`, and `hero.json` to eliminate every label/border collision.
  3. Tightened normalized crops on `CH`, `AXS`, and `AXB` to remove adjacent red `xN` count artifacts from neighboring kit items.
  4. Tuned `step-14.json` height (`148pt`) and truth-table cell lengths so Step 14's table and `Check` card fit cleanly together on Page 19 (`21` balanced pages total, zero sparse orphan page).
- **Cleanup**: Temporary `.tmp/qa-dune-striker-r1/` render directory deleted after all 21 rendered PNG pages passed visual inspection.

