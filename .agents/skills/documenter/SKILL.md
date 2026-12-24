---
name: documenter
description: "Author explicit step-by-step brick assembly instructions, structured guide.json, and editable vector diagram sources from a verified design. Use for Stage 4 of /design, /documenter, or writing/revising assembly documentation before PDF generation."
---

# Documenter (Stage 4)

Convert a **verified** design into complete, unambiguous assembly documentation, structured `guide.json`, and editable `diagrams/*.json` data sources ready for `pdf-builder`. Read [documentation guidance](references/documentation.md) and root `docs/formats.md` before authoring files.

## Pre-flight Gate (Refuse Without Verification)

1. Confirm `designs/<slug>/VERIFICATION.md` exists and declares `Verdict: PASS` or `Verdict: PASS_WITH_PHYSICAL_CHECKS`.
2. Confirm `node tools/inventory.mjs check designs/<slug> --strict --json` exits `0` or `3` with `buildable_within_recorded_stock: true` (zero shortages/missing parts).
3. If verification is missing, stale, or `FAIL`, **stop immediately** and route back to [verifier](../verifier/SKILL.md) or [designer](../designer/SKILL.md).

## Deliverables

1. **`designs/<slug>/instructions.md`**: numbered human-readable build steps with exact part codes, quantities, hole coordinates, axle stacking sequences, orientations, cable routing, control/motion tables, and an observable check per step.
2. **`designs/<slug>/guide.json`**: structured build source containing:
   - Cover metadata (`kicker`, `title`, `subtitle`, `workflow_steps`, `status`, `introduction`, `how_to_read`, `before_starting`, `verification_notes`, `disclaimer`)
   - Optional `hero_diagram` pointing to `diagrams/hero.json`
   - Optional `part_groups` (categorized sorting pages) and `axle_ruler` entries when axles are used
   - `steps` array where each step includes `title`, `summary`, `parts`, `instructions` (array of crisp numbered actions), optional `axle_sequence`, `diagram` or multi-panel `diagrams`, optional `callout`, optional `table` (e.g., wiring/control truth table), and `check`
   - `final_summary` reconciliation table (part/code, total, distribution), `pre_run_check`, `limitations`, and `references`
3. **`designs/<slug>/diagrams/*.json`**: editable diagram primitives (within `480 x 280` points) using muted gray for prior parts, warm orange (`#d97724`) or teal (`#167c80`) for newly added parts, insertion arrows, `hole_grid` `(x, y)` face maps where applicable, and BOM-matching labels.
4. **Updated `designs/<slug>/README.md`**: links to `parts.json`, `inventory-check.json`, `instructions.md`, `guide.json`, `diagrams/`, `VERIFICATION.md`, and session decisions/next steps.

## Reconciliation & Escape Hatch

- Every newly added part across `guide.json` steps **must sum identically** to `designs/<slug>/parts.json`. Reused/adjusted pieces are described in instructions with `"parts": []` or omitted from additions — never double-counted.
- Validate before handing off:
  ```sh
  python3 tools/render_guide.py designs/<slug> --validate-only
  ```
- If authoring reveals a missing part, impossible step sequence, or unverified extra fastener, **do NOT silently add parts** — stop and bounce back to [designer](../designer/SKILL.md) -> [verifier](../verifier/SKILL.md).

## Handoff to PDF Builder

Hand off the complete verified documentation package to [pdf-builder](../pdf-builder/SKILL.md) for visual enrichment, cropped source thumbnails, PDF/SVG rendering, and visual QA.
