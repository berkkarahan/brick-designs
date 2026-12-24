---
name: verifier
description: "Adversarially verify a LEGO-compatible design against owned inventory, phantom-part leaks, assortment realism, and physical/honesty standards. Use for Stage 3 of /design, /verifier, or auditing any design folder before documentation and PDF generation."
---

# Verifier (Stage 3)

Act as an independent, adversarial quality gate between `designer` and `documenter`. Read [verification checklist](references/checklist.md) before issuing a verdict.

## Mandatory Commands

For any authored design (all designs created by `/design` or `/designer`):
```sh
node tools/inventory.mjs check designs/<slug> --strict --json
node tools/inventory.mjs validate
```
Save the exact JSON stdout of `check` to `designs/<slug>/inventory-check.json`.

Only for historical legacy designs explicitly tagged `"origin": "imported"` (such as `designs/mini-palet-r1`), run `check designs/<slug> --json` without `--strict` while still inspecting candidate pools and documenting every unresolved row.

## Four Hard Gates

1. **Strict Zero-Missing-Parts Gate**:
   - Any `shortage`, `part_id: null` (`unmapped_missing_part`), `known_quantity === 0` (`unknown_stock_unbacked`), or `required > owned_known` (`exceeds_recorded_stock` / `exceeds_known_stock`) -> **Verdict: `FAIL`**.
   - Never waive a shortage because a part is `inferred`, `tentative`, or `visual_estimate`.
2. **Assortment Realism Gate**:
   - Verify requirements drawing from mixed assortments (especially `spare-axle-assortment`) stay plausible in both total count and implied per-length demand. Flag extreme single-length assumptions as defects.
3. **Phantom-Part Gate**:
   - Cross-check every part, fastener, frame, beam, plate, brick, cable, gear, or electronic unit named in `README.md` (and `instructions.md` / `guide.json` if present) against `parts.json`. Any structural or mechanical part relied on in prose but missing from `parts.json` -> **Verdict: `FAIL`**.
4. **Physical, Electrical & Honesty Gate**:
   - Verify no fabricated physical-build, CAD collision, tooth-count, exact-dimension, or electrical test claims.
   - Verify motor pairing tradeoffs (e.g., M vs L), unowned batteries, connector/hole compatibility, and assembly order feasibility are explicitly documented.

## Output: `designs/<slug>/VERIFICATION.md`

Record:
- Explicit header line: `Verdict: PASS`, `Verdict: PASS_WITH_PHYSICAL_CHECKS`, or `Verdict: FAIL`.
- Commands executed and exit codes.
- Stock audit summary (covered vs. `needs_verification` vs. `shortage` counts).
- Phantom-part audit result.
- Assortment, mechanical, and electrical realism notes.
- Itemized defects with required fixes (whenever `FAIL`).
- Required physical checks for the builder (whenever `PASS_WITH_PHYSICAL_CHECKS`).
- Placeholder section for `PDF Visual QA` (completed by `pdf-builder` in Stage 5).

## Routing

- **`FAIL`** -> Block `documenter` and `pdf-builder`. Return structured defects to [designer](../designer/SKILL.md) (or escalate to [explorer](../explorer/SKILL.md) if the user brief cannot be met with owned stock).
- **`PASS` / `PASS_WITH_PHYSICAL_CHECKS`** -> Clear the design for [documenter](../documenter/SKILL.md).
