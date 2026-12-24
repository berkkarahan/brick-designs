# Brick Designs

## Repository commands and local skills

Interpret these as conversational commands, not terminal commands:
- `/design [brief]`, `/design surprise me`: read [.agents/skills/design/SKILL.md](.agents/skills/design/SKILL.md) and orchestrate the 5-stage pipeline (`explorer` -> `designer` -> `verifier` -> `documenter` -> `pdf-builder`) using owned stock only.
- `/explorer`: read [.agents/skills/explorer/SKILL.md](.agents/skills/explorer/SKILL.md) (Stage 1 — inventory-grounded concept ideation).
- `/designer`: read [.agents/skills/designer/SKILL.md](.agents/skills/designer/SKILL.md) (Stage 2 — mechanical/structural engineering & strict stock-matched BOM).
- `/verifier`: read [.agents/skills/verifier/SKILL.md](.agents/skills/verifier/SKILL.md) (Stage 3 — adversarial strict stock, phantom-part, and realism verification gate).
- `/documenter`: read [.agents/skills/documenter/SKILL.md](.agents/skills/documenter/SKILL.md) (Stage 4 — explicit instructions, `guide.json`, and editable vector diagrams).
- `/pdf-builder`: read [.agents/skills/pdf-builder/SKILL.md](.agents/skills/pdf-builder/SKILL.md) (Stage 5 — publication-grade `build-guide.pdf` modeled on `Mini_Palet_R1_Yapim_Plani.pdf` + visual QA).
- `/inventory [query]`, `/inventory add [evidence]`: read [.agents/skills/inventory/SKILL.md](.agents/skills/inventory/SKILL.md) and follow it.

Use these skills for equivalent natural-language requests too. They are also discoverable by skill name in skill-aware clients. Slash routing here does not require a client-side slash-command plugin.

Read `inventory/parts.json` and `inventory/README.md` before making stock claims. Query and validate with `tools/inventory.mjs` (`summary`, `list`, `check`, `validate`, `import`). Stock is reusable across designs; a saved design does not consume parts. Keep each model in `designs/<slug>/`, revisions within that folder, and shared stock only in `inventory/`.

**Strict inventory policy**: No authored design (`"origin": "authored"`, the default) may request a missing/unmapped part (`part_id: null`), an unknown-only lot (`known_quantity: 0`), or more pieces than `owned_known`. Do not invoke `documenter` or `pdf-builder` until `verifier` passes. Never silently add extra parts or bypass shortages.

Maximize creativity in concepts, mechanisms, and play within owned stock. Preserve user constraints and accept steering. Ask only questions that affect the outcome; do not repeat choices already made. Ground exact quantities and compatibility claims in evidence. Never present inferred geometry, product marketing, or schematic drawings as physical/CAD verification.

Preserve source assets. Use the validated importer for acquisitions; never edit receipts or lots to bypass its checks. Evidence corrections must reconcile the original lot and receipt together and pass `validate`. To correct verified inventory data, document the user's physical count and reconcile the original manifest rather than silently adding a replacement acquisition. Do not acquire extra parts unless requested.

## Verification
- Node.js >=20; no npm dependencies. Run `npm test`, `npm run validate`, `npm run skills:validate`.
- PDF tooling: `python3 -m pip install -r requirements-guide.txt`; `python3 tools/render_guide.py <design-folder>`.
- Keep tests in `tests/`, temporary evaluation data in `.tmp/`. Do not put test models into `designs/`.
- Read `docs/formats.md` before authoring JSON. Use the design template as a shape, not as a finished model.
- Preserve source citations and unresolved questions in each design's `VERIFICATION.md`.

<!-- CODEGRAPH_START -->
## CodeGraph
If a .codegraph/ directory exists at the repo root, use CodeGraph before grep/find or reading code to understand or locate implementation. Do not initialize an index automatically. Without that directory, skip CodeGraph.
<!-- CODEGRAPH_END -->
