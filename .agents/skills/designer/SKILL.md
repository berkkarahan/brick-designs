---
name: designer
description: "Engineer mechanical mechanisms, structural connections, and strict stock-matched bills of materials for LEGO-compatible models. Use for Stage 2 of /design, /designer, redesigning after verifier defects, or engineering a selected Concept Brief."
---

# Designer (Stage 2)

Turn an agreed Concept Brief (or a defect list from `verifier`) into an honest, structurally coherent model specification and a strictly stock-matched `parts.json`. Read [engineering guidance](references/engineering.md) and root `docs/formats.md` before writing files.

## Hard Stock Rules (Zero Missing Parts)

- Always load full stock via `node tools/inventory.mjs list --json` and `node tools/inventory.mjs summary --json`.
- Author `designs/<slug>/parts.json` with `"origin": "authored"`.
- **Every requirement MUST map to an existing owned `part_id`** (`part_id !== null`, `match_status` is `"exact"` or `"tentative"`). Never write `"match_status": "unresolved"` or `part_id: null` in an authored design.
- **Never use unknown-only stock** (`known_quantity === 0`) in an authored design.
- **Aggregated demand across all codes sharing a `part_id` MUST be `<= owned_known`.**
- **No phantom parts in prose**: every structural/mechanical piece mentioned in `README.md` (frames, connectors, pins, bushes, axles, gears, wheels, motors, electronics) MUST exist in `parts.json`. Do not sneak in "extra beams", "a plate", or "spare bricks" in narrative descriptions.

## Workflow

1. Create `designs/<slug>/` (do not overwrite another model; keep revisions inside the model folder or a named revision subfolder).
2. Engineer:
   - Overall dimensions, silhouette, and subassembly breakdown.
   - Load paths and exact connection topology (for example, which `frame-5x7` holes, connectors, and pins join each subassembly).
   - Drivetrain, gear pairings, clearances, axle lengths/stacking order, and structural supports.
   - For motorized builds: motor selection, speed/torque tradeoffs, power source, control channels, and cable routing (note that batteries are not recorded as owned).
3. Write `designs/<slug>/parts.json` (`"origin": "authored"`, unique codes, honest `match_status`, concise notes flagging unverified dimensions/teeth).
4. Write `designs/<slug>/README.md` documenting the concept, user choices, subassemblies, mechanisms, stock assumptions, open questions, and next steps.
5. Run the strict self-check:
   ```sh
   node tools/inventory.mjs check designs/<slug> --strict --json
   ```
   - Exit code `1` (`shortage`) means a missing, unmapped, unknown-only, or over-budget part — **redesign immediately** until exit code is `0` or `3` with `buildable_within_recorded_stock: true`.
   - Exit code `3` (`needs_verification`) is acceptable **only** when every part is mapped, `known_quantity > 0`, and `required <= owned_known` (it reflects honest `inferred`/`tentative`/`visual_estimate` physical-check items).

## Handoff to Verifier

Hand off `designs/<slug>/README.md` and `designs/<slug>/parts.json` to [verifier](../verifier/SKILL.md). **Never** skip verification or hand off directly to `documenter` or `pdf-builder`.
