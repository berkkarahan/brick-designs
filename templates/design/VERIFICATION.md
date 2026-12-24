# Verification

Verdict: FAIL (concept-template, not a model)

## Commands Run
- Replace with exact `node tools/inventory.mjs check designs/<slug> --strict --json`, `node tools/inventory.mjs validate`, and `python3 tools/render_guide.py` commands and exit codes.

## Stock Audit
- Summarize `covered_by_recorded_stock`, `needs_verification`, and `shortage` counts from `inventory-check.json`.

## Phantom-Part Audit
- Confirm every part/fastener referenced in `README.md`, `instructions.md`, and `guide.json` maps to `parts.json`.

## Assortment, Physical & Electrical Checks
- Record assortment plausibility, motor/battery assumptions, compatibility checks, and unresolved measurements separately. Do not claim testing from a stock comparison or schematic drawing.

## PDF Visual QA
- Populated by `pdf-builder` in Stage 5: rendered page count, fonts used, visual inspection findings, and remaining limitations.
