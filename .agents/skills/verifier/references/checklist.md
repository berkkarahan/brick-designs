# Adversarial Verification Checklist

Check every item with fresh eyes — do not rubber-stamp `designer`'s notes.

## 1. Automated Stock & Schema Checks
- `parts.json` has `"schema_version": 1` and `"origin": "authored"` (unless explicitly imported historical PDF).
- `node tools/inventory.mjs check designs/<slug> --strict --json` returned exit code `0` or `3` (`buildable_within_recorded_stock: true`).
- `designs/<slug>/inventory-check.json` matches the live CLI output byte-for-byte (verified by `node tools/inventory.mjs validate`).
- Repeated `part_id`s across multiple codes aggregate within `owned_known`.
- Zero `part_id: null`, zero `unknown_stock_unbacked`, zero `exceeds_recorded_stock`, zero `exceeds_known_stock`.

## 2. Phantom-Part Cross-Check
Scan `README.md` (and `instructions.md`/`guide.json` if present) for nouns describing physical parts:
- Beams, liftarms, plates, bricks, tiles, axles, pins, bushes, frames, brackets, gears, racks, worms, wheels, tires, tracks, chains, shocks, actuators, differentials, motors, receivers, remotes, battery boxes, switches, cables, LEDs.
- Every single referenced part must map to a code in `parts.json` (exception: explicit notes stating "batteries not included/owned" or "optional future upgrade not part of this design").

## 3. Assortment & Physical Realism
- `spare-axle-assortment`: total requested `<= 30`, and implied per-length mix is realistic (note photo shows ~2–6 pieces per step length, not 15 identical 12L axles).
- `motor-kit` counts are `visual_estimate` — confirm at most the recorded estimate is used (1 each of XL/L/M/compact motor, 1 receiver, 1 remote, 1 each battery box).
- `differential-housing`: do not assume internal bevel gears are included unless separately counted and verified.
- `led-pair` is counted as 1 wired pair (2 LED ends on one lead), never 2 independent channels.
- `road-wheel-tire` and `belt-wheel` are kept as complete pictured assemblies unless physically confirmed split.

## 4. Honesty & Documentation Claims
- No wording like "tested and runs smoothly", "guaranteed fit", "verified 24-tooth", or "CAD collision-free" unless backed by recorded physical measurements/tests.
- Clear distinction between `covered_by_recorded_stock` (verified identity + reliable count) and `needs_verification` (fits within recorded ceiling, needs physical check).
- Use `Verdict: PASS` only when every row is `covered_by_recorded_stock` and no physical unknowns remain; otherwise use `PASS_WITH_PHYSICAL_CHECKS` when zero shortages/defects exist, or `FAIL` when any hard gate fails.
