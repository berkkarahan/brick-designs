# Skill workflow review

Manual review of the 7-skill modular architecture (`inventory`, `explorer`, `designer`, `verifier`, `documenter`, `pdf-builder`, and the `design` orchestrator). Automated stock/CLI/PDF/validator tests live in `tests/`. No evaluation acquisition was added to real stock and no test model was saved in `designs/`.

| Request / Scenario | Skill(s) Involved | Expected Behavior & Guardrails |
| --- | --- | --- |
| `/inventory` | `inventory` | Runs `summary --json` and `list --json`; dynamically reports categories, known/reliable totals, unknown-only assortments, mixed-size pools, and absent structural categories. No writes. |
| `/inventory what can drive tracks?` | `inventory` | Reasons across motors, tracks, wheels, gears, power, and controls; preserves `visual_estimate` and tooth-count uncertainty. |
| `/inventory add this kit, two copies` | `inventory` | Multiplies per-kit counts by two, dry-runs, commits once, validates all saved designs afterward. |
| `/design` or `/design surprise me` | `design` -> `inventory` -> `explorer` | Pitches 3-4 distinct silhouettes strictly grounded in owned part families; waits for user selection before calling `designer`. |
| `/design` requesting unowned parts (e.g. 4 XL motors, long liftarms) | `design` -> `explorer` | Flags missing parts immediately using `summary --json`; proposes stock-only reinterpretations; never plans purchases or writes a short BOM. |
| Engineering a model with >2 frames or unknown-only stock | `designer` -> `verifier` | `check --strict` exits `1` (`shortage`); `verifier` returns `Verdict: FAIL` and routes defects back to `designer`, blocking `documenter` and `pdf-builder`. |
| Prose mentions "add two beams" not in `parts.json` | `verifier` | Phantom-part gate returns `Verdict: FAIL` and routes back to `designer`. |
| Authoring step instructions & vector diagrams | `documenter` | Pre-flight requires `verifier` pass; step part totals match `parts.json` exactly (`render_guide.py --validate-only`). |
| Producing assembly PDF modeled on `Mini_Palet_R1_Yapim_Plani.pdf` | `pdf-builder` | Pre-flight checks `VERIFICATION.md` + strict stock + exact totals; enriches cover, part cards, cropped stock thumbnails, 1:1 axle ruler, multi-panel/hole-grid/axle-sequence diagrams, control tables, and final summary; inspects rendered PNGs; never overwrites imported originals. |
| Steering ("make it smaller" / "fix diagram crop") | `design` | Re-enters at minimal affected stage (`designer` for size/mechanism; `pdf-builder` for layout/crop) and runs downstream gates forward. |

No physical build, CAD collision test, motor-control test, or independent multi-agent conversation run was performed.
