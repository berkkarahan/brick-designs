# Brick Designs

An inventory-strict design notebook with modular conversational skills, publication-grade assembly guides, illustrated model folders, and a dependency-free inventory CLI.

## Start a conversation
- `/inventory` — summarize stock by category with capability warnings (`summary --json`).
- `/inventory what motors and tracks do I have?` — reason about existing parts.
- `/inventory <product URL or screenshot>` — inspect and compare; do not add stock.
- `/inventory add <product URL or screenshot>` — add one owned kit unless you specify more.
- `/design a brick tank with tracks` — orchestrate the full 5-stage pipeline (`explorer` -> `designer` -> `verifier` -> `documenter` -> `pdf-builder`) using owned parts only.
- `/design` or `/design surprise me` — get contrasting inventory-grounded concepts from `explorer`, then choose or steer.
- Direct stage commands: `/explorer`, `/designer`, `/verifier`, `/documenter`, `/pdf-builder`.

These are repository conversational shortcuts routed by [AGENTS.md](AGENTS.md). In clients supporting native local skill discovery, all 7 skills (`design`, `inventory`, `explorer`, `designer`, `verifier`, `documenter`, `pdf-builder`) are discoverable directly. Reload the project/session if newly created local skills are not yet listed.

## Inventory and designs
- [Inventory and evidence](inventory/README.md)
- [Mini Palet R1](designs/mini-palet-r1/README.md) — imported historical guide (`"origin": "imported"`) and extracted parts list. Its PDF is the visual quality benchmark for `pdf-builder`.
- [New-design template](templates/design/README.md)
- [JSON contracts](docs/formats.md)

Authored designs (`"origin": "authored"`, the default) **strictly forbid** missing/unmapped parts (`part_id: null`), unknown-only stock, or quantities exceeding `owned_known`. Unknown dimensions, candidate standard identities, and untested physical fit remain explicit. No inventory comparison certifies that a model will assemble or run. Stock is reusable across all designs.

## CLI
Requires Node.js >=20; no npm packages to install.
```sh
node tools/inventory.mjs summary
node tools/inventory.mjs summary --json
node tools/inventory.mjs list
node tools/inventory.mjs list axles --json
node tools/inventory.mjs validate
node tools/inventory.mjs check designs/mini-palet-r1 --json
node tools/inventory.mjs check designs/mini-palet-r1 --strict --json
node tools/inventory.mjs import inventory/imports/initial-motor-kit.json --dry-run --json
npm test
npm run skills:validate
```

`check` exits `0` for covered stock, `1` for shortage/missing parts, `2` for input errors, and `3` for `needs_verification`. `validate` checks inventory integrity, source hashes, live design stock compliance (failing on any shortage), and `inventory-check.json` freshness. Initial imports are already applied; repeating them is a no-op.

## Illustrated PDF guides
The original Mini Palet R1 PDF is preserved byte-for-byte. Its source artwork was not supplied.

New designs retain `guide.json`, `diagrams/*.json`, matching generated SVGs, and `build-guide.pdf`. The upgraded PDF renderer (`tools/render_guide.py`) enforces inventory compliance, verifies step-to-BOM totals, supports rich vector/photo primitives (`roundrect`, `polygon`, `polyline`, `ellipse`, `badge`, `hole_grid`, `image`), visual part-sorting cards, 1:1 true-scale A4 axle rulers, `axle_sequence` strips, multi-panel step diagrams, control tables, and `01 / NN` pagination. Requires Python >=3.10 and `requirements-guide.txt`:
```sh
python3 -m venv .venv
# Activate the environment using your shell, then:
python3 -m pip install -r requirements-guide.txt
python3 tools/render_guide.py designs/<slug> --font <regular.ttf> --bold-font <bold.ttf> --render-pngs .tmp/qa-<slug>
```

For ASCII text, the renderer can use built-in fonts. Unicode text requires a font that covers it (e.g., DejaVu Sans or Arial for Turkish). Review rendered PNG pages before marking a guide complete.

## Development verification
Install `requirements-dev.txt` in the local Python environment to run the complete suite (including PDF tests), then run `npm test`. See [verification results](docs/verification.md) and the [manual skill workflow review](docs/skill-evaluations.md).

## Provenance
The requested [shared conversation](https://chatgpt.com/share/6af41900-d034-83ed-8602-5bbe56e03aa8) returned a preview without conversation content. Inventory and the first design therefore come from the two supplied screenshots and the supplied PDF. No unavailable conversation content was reconstructed.

## License
Original code, skills, templates, data structures and documentation are [MIT licensed](LICENSE). See [asset and trademark notices](NOTICE.md) for the supplied screenshots and PDF.
