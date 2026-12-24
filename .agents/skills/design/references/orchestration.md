# Pipeline Orchestration Protocol

## Stage Sequence & Handoff Contracts

| Stage | Skill | Inputs | Outputs | Gate to Next Stage |
| --- | --- | --- | --- | --- |
| 0 | `inventory` | User request + `inventory/parts.json` | `summary --json` (categories, warnings, absent structural types) + `list --json` | Validated inventory (`node tools/inventory.mjs validate`) |
| 1 | `explorer` | Stage 0 summary + existing `designs/` | **Concept Brief** (slug, silhouette, play, mechanisms, owned part families, open questions) | User confirms / selects / steers concept |
| 2 | `designer` | Concept Brief (or `verifier` defect list) + `list --json` | `designs/<slug>/README.md` + `designs/<slug>/parts.json` (`origin: "authored"`) | Self-check `check --strict` exits `0` or `3` (`buildable_within_recorded_stock: true`) |
| 3 | `verifier` | `designs/<slug>/README.md` + `parts.json` | `designs/<slug>/inventory-check.json` + `VERIFICATION.md` | `Verdict: PASS` or `PASS_WITH_PHYSICAL_CHECKS` (else loop back!) |
| 4 | `documenter` | Verified design folder | `instructions.md`, `guide.json`, `diagrams/*.json`, updated `README.md` | `render_guide.py --validate-only` passes (exact step-to-BOM match) |
| 5 | `pdf-builder` | Documented verified design folder | `build-guide.pdf`, `diagrams/*.svg`, updated `VERIFICATION.md` (`PDF Visual QA`) | All rendered PNG pages visually inspected and defect-free |

## Automatic Redesign Loop on Verification Failure
- When `verifier` returns `Verdict: FAIL`:
  1. Do **not** proceed to `documenter` or `pdf-builder`.
  2. Pass the itemized defect list back to `designer`.
  3. Redesign mechanisms, swap to owned equivalents, remove phantom parts, and re-run `verifier`.
  4. If the same brief fails because owned stock fundamentally cannot realize a core user requirement, route back to `explorer` to present stock-only alternatives and get user steering (never plan purchases without explicit user approval).
  5. Stop looping and escalate to the user if two consecutive redesign passes hit the same structural blocker.

## Steering Re-entry Matrix
When the user steers an active or saved design, re-enter at the minimal affected stage and run forward through all downstream stages:
- **New theme / completely different model / "surprise me again"** -> `explorer` (confirm whether to create a new `designs/<new-slug>/` folder; never overwrite silently).
- **Change size, motor, mechanism, or structural layout** -> `designer` -> `verifier` -> `documenter` -> `pdf-builder`.
- **Add new owned kit or record a physical count correction** -> `inventory` -> `verifier` -> `documenter` (if part codes/steps change) -> `pdf-builder`.
- **Rewrite instructions or adjust step breakdown (same `parts.json`)** -> `documenter` -> `pdf-builder`.
- **Fix diagram layout, cropped thumbnail, font, or PDF styling** -> `pdf-builder`.

## Direct Stage Invocation
Users may also invoke any stage directly (`/explorer`, `/designer`, `/verifier`, `/documenter`, `/pdf-builder`, `/inventory`). Each skill enforces its own pre-flight gate so skipping verification or strict stock checks is still impossible.
