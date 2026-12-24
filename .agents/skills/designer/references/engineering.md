# Engineering & Strict BOM Design

## Structure without phantom parts
Before drafting a chassis or arm, check `summary --json` for absent structural categories. When straight Technic liftarm beams, standard bricks, and plates are absent:
- Build load-bearing skeletons from owned frames, beams, panels, connectors, and blocks reported by `list --json` and `summary --json` (never exceed exact owned counts).
- Never assume a connection exists across empty air; specify which pin or axle joins each face.
- Account for **both** structural pins and axles in `parts.json` with realistic quantities.

## Assortment honesty
- For `spare-axle-assortment` (30 total mixed pieces across unknown lengths), map axle requirements explicitly to `spare-axle-assortment` with `"match_status": "tentative"` and note the candidate length breakdown needed (for example, "2x short ~3L, 2x medium ~6L-8L") without exceeding 30 total or assuming 10 copies of the longest axle exist.
- For colored pin packs (`pin-red`, `pin-blue`, `pin-black`, `pin-light-gray`, `pin-tan`), mark length/friction assumptions `"match_status": "tentative"` and remind `verifier` and the builder to verify friction vs. free-spin physically.

## Drivetrain, tracks & electronics
- Document every motor's real `part_id` (`motor-xl-looking`, `motor-l-looking`, `motor-m-looking`, `motor-compact`). Do not claim two motors are identical when only one of each is owned; note speed/torque compensation when pairing M and L motors.
- Check whether `differential-housing` internal gears are verified (inventory notes warn not to assume internal gears are included).
- Keep wired assemblies intact (`led-pair` is one pair, motor cables are fixed to their motors).
- Never assume batteries are owned; remind the user to check polarity and battery type on the physical unit.

## Designing for clarity downstream
Record exact hole coordinates (for example `(x, y)` on a 5x7 frame), axle stacking sequences from inside to outside, and observable per-subassembly checks in `README.md`. That makes `verifier`'s audit strict and gives `documenter` and `pdf-builder` explicit, unambiguous build geometry.

## Handling verifier defects
When `verifier` returns `FAIL`:
- Fix every itemized defect (stock shortage, unmapped code, phantom part in prose, unrealistic assortment request, or structural gap).
- Re-run `node tools/inventory.mjs check designs/<slug> --strict --json`.
- If a defect shows the user's brief is impossible with owned stock, escalate back to [explorer](../explorer/SKILL.md) with concrete stock-only alternatives.
