# New design template

Copy this folder into `designs/<new-slug>/` during Stage 2 (`designer`) after the concept is chosen in Stage 1 (`explorer`). Replace the example requirements, diagram, and step; they demonstrate the format and are not an actual buildable model.

Pipeline: `explorer` -> `designer` -> `verifier` -> `documenter` -> `pdf-builder`.

Record:
- Concept, desired play behavior, audience, and important user constraints.
- Chosen mechanisms, structural connections, hole coordinates, and controls.
- Stock assumptions and unresolved dimensions/compatibility (zero missing, unmapped, unknown-only, or over-budget parts in authored designs).
- Conversation decisions, current progress, and next steps.
- Links to `parts.json`, `inventory-check.json`, `instructions.md`, `guide.json`, `diagrams/`, `build-guide.pdf`, and `VERIFICATION.md` when those files exist.

Use `"schema_version": 1`, `"origin": "authored"`, and stock IDs from `inventory/parts.json`. Read `docs/formats.md`. Pass `verifier` (`check --strict` and `validate`), document steps matching `parts.json` exactly, render and visually inspect every PDF page with `pdf-builder`, and never leave template examples in a final design.
