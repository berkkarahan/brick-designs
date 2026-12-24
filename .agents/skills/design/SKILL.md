---
name: design
description: "Orchestrate the 5-stage inventory-strict brick design pipeline (explorer, designer, verifier, documenter, pdf-builder) using owned parts only. Use for /design, /design surprise me, or any directed brick model brief and revision."
---

# Design (Orchestrator)

Coordinate the repository's specialized skills to invent, engineer, strictly verify, document, and publish an explicit assembly PDF using **owned stock only**. Never bypass stage gates or author a design with missing parts. Read [orchestration protocol](references/orchestration.md) for handoff contracts, redesign loops, and steering re-entry rules.

## Pipeline Skills

0. **[inventory](../inventory/SKILL.md)** — Query real stock capabilities via `node tools/inventory.mjs summary --json` and `list --json` (and handle explicit new stock acquisitions when requested).
1. **[explorer](../explorer/SKILL.md)** — Inventory-grounded ideation, concept pitches, clarifying consequential ambiguity, and user selection/steering. Produces a **Concept Brief**.
2. **[designer](../designer/SKILL.md)** — Mechanical/structural engineering and strict `"origin": "authored"` BOM (`parts.json` + `README.md`) with zero missing, unmapped, unknown-only, or over-budget parts.
3. **[verifier](../verifier/SKILL.md)** — Adversarial audit (`check --strict`, `validate`, phantom-part check, assortment realism, physical/electrical honesty). Produces `inventory-check.json` and `VERIFICATION.md` (`PASS` / `PASS_WITH_PHYSICAL_CHECKS` / `FAIL`).
4. **[documenter](../documenter/SKILL.md)** — Explicit step-by-step `instructions.md`, structured `guide.json`, editable `diagrams/*.json`, and exact step-to-BOM reconciliation.
5. **[pdf-builder](../pdf-builder/SKILL.md)** — Publication-grade `build-guide.pdf` modeled on [Mini_Palet_R1_Yapim_Plani.pdf](../../../designs/mini-palet-r1/Mini_Palet_R1_Yapim_Plani.pdf) (visual part cards, cropped stock thumbnails, 1:1 axle ruler, multi-panel/hole-grid/axle-sequence diagrams, control tables, final summary) plus matching `diagrams/*.svg` and visual QA.

## Non-Negotiable Orchestration Invariants

- **Zero missing parts**: No authored design may request an unmapped part (`part_id: null`), unknown-only lot (`known_quantity: 0`), or quantity exceeding `owned_known`.
- **Mandatory user collaboration in Stage 1**: For `/design` or `/design surprise me`, pause after `explorer` pitches concepts and let the user select or steer before invoking `designer`.
- **Mandatory verification gate**: Never invoke `documenter` or `pdf-builder` until `verifier` records `PASS` or `PASS_WITH_PHYSICAL_CHECKS`. On `FAIL`, loop defects back to `designer` (or `explorer` if the brief is impossible with owned stock).
- **Escape hatches**: If `documenter` or `pdf-builder` discovers a missing part or impossible step, halt publication and re-enter at `designer` -> `verifier`.
- **Stock preservation & model isolation**: Saved designs do not reserve stock; never overwrite another design or imported original PDFs (`designs/mini-palet-r1/Mini_Palet_R1_Yapim_Plani.pdf`). Match the user's conversational language throughout.
