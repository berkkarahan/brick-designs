# Implementation verification

## Automated suite
Run `npm test` (`node tests/run.mjs`). It runs:
- **Node inventory & skill tests (`tests/inventory.test.mjs`)**: unit, integration, and executable CLI E2E cases covering aggregation, uncertainty + hard ceiling shortages on `inferred`/`tentative`/`visual_estimate`, strict authored vs. imported rules, candidate-pool ceilings, `summary --json` affordance warnings, stale `inventory-check.json` and shortage rejection in `validate`, atomic imports, source integrity/path containment, locking, real repository assets (`mini-palet-r1`), and 7-skill validation (`tools/validate-skills.mjs`).
- **Python guide tests (`tests/test_guide.py`)**: PDF/SVG output and text bounds, parts-total validation, diagram bounds (core + rich primitives: `roundrect`, `polygon`, `polyline`, `ellipse`, `badge`, `hole_grid`, `image` crop & containment), path containment, Unicode/Turkish font rendering, inventory compliance gate, and rich publication-grade PDF layout (cover hero, visual part cards, 1:1 axle ruler, `axle_sequence`, multi-panel diagrams, numbered instructions, control table, `final_summary`, `01 / NN` pagination).
- **Local skill validator (`tools/validate-skills.mjs`)**: verifies all 7 required skills (`design`, `inventory`, `explorer`, `designer`, `verifier`, `documenter`, `pdf-builder`), frontmatter rules, size limits, linked references, cross-skill links, and `design` orchestrator wiring.

Install `requirements-dev.txt` in a local Python environment (`.venv`) before running the full PDF test suite. `tests/run.mjs` chooses `PYTHON` if set, then `.venv`, then `python3`, then `python`. Node-only tests run via `node tests/inventory.test.mjs`.

## Source and visual boundaries
All four supplied assets (`inventory/sources/motor-kit.png`, `inventory/sources/spare-parts-kit.png`, `inventory/sources/beam-frame-kit.jpg`, `designs/mini-palet-r1/Mini_Palet_R1_Yapim_Plani.pdf`) remain preserved byte-for-byte with verified SHA-256 hashes. `designs/mini-palet-r1` is tagged `"origin": "imported"` so its 17 transcribed requirements (97 pieces) remain honest without fabricating measurements, while `--strict` blocks its 5 unmapped `part_id: null` rows as missing parts.

No real model was assembled or electrically tested, and no CAD simulation was performed. See [skill-evaluations.md](skill-evaluations.md) for the workflow review.
