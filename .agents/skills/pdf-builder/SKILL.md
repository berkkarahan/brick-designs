---
name: pdf-builder
description: "Create a presentable, explicit, publication-grade assembly guide PDF with visual part cards, cropped stock photos, 1:1 axle rulers, vector step diagrams, and visual QA. Use for Stage 5 of /design, /pdf-builder, or generating/polishing build-guide.pdf."
---

# PDF Builder (Stage 5)

Produce a **presentable, explicit, publication-grade assembly PDF** (`designs/<slug>/build-guide.pdf`) and matching editable `diagrams/*.svg` exports. Treat [Mini_Palet_R1_Yapim_Plani.pdf](../../../designs/mini-palet-r1/Mini_Palet_R1_Yapim_Plani.pdf) as the visual quality benchmark. Read [PDF design standards](references/pdf-design.md) before rendering.

## Pre-flight Gate

1. Confirm `designs/<slug>/VERIFICATION.md` records `Verdict: PASS` or `Verdict: PASS_WITH_PHYSICAL_CHECKS`.
2. Confirm `designs/<slug>/parts.json`, `guide.json`, and `diagrams/*.json` exist and pass:
   - `node tools/inventory.mjs check designs/<slug> --strict --json` (exit `0` or `3`, zero shortages)
   - `python3 tools/render_guide.py designs/<slug> --validate-only`
3. **Never overwrite** an imported original PDF (such as `designs/mini-palet-r1/Mini_Palet_R1_Yapim_Plani.pdf`).
4. If inventory compliance fails or `guide.json` disagrees with `parts.json`, **stop** and route back to [documenter](../documenter/SKILL.md) or [designer](../designer/SKILL.md) -> [verifier](../verifier/SKILL.md).

## Build Workflow

1. **Enrich `guide.json` to publication standard** (without altering verified part codes or totals):
   - Add cover framing (`kicker`, `workflow_steps`, `hero_diagram`, `hero_badge`, `hero_caption`, `summary_highlights`, `how_to_read`, `before_starting`, `disclaimer`).
   - Add `part_groups` (categorized visual sorting pages) and `part_visuals` with accurate cropped thumbnails (`src` + normalized `[x, y, w, h]` `crop`) from `inventory/sources/*.png` so builders recognize every real piece.
   - Add `axle_ruler` entries (`1L = 8 mm` true-scale A4 strip) whenever axles are used.
   - Verify every step has a visual parts-added tray, explicit `axle_sequence` strip for multi-part shafts, crisp color-coded vector/multi-panel diagrams (`polygon`, `ellipse`, `hole_grid`, `badge`, `image`), numbered circular-badge `instructions`, control/motion `table` where relevant, and amber `Check` callout.
   - Include `final_summary` reconciliation table, `pre_run_check`, `limitations`, and `references`.
2. **Render PDF, SVGs, and QA PNGs**:
   ```sh
   python3 tools/render_guide.py designs/<slug> --render-pngs .tmp/qa-<slug>
   ```
   For non-ASCII/Unicode text (for example Turkish), pass covering TrueType fonts with `--font <regular.ttf> --bold-font <bold.ttf>` (e.g. DejaVu Sans or Arial).
   If the Python environment lacks `reportlab`/`pypdf`/`pymupdf`, install `requirements-guide.txt` / `requirements-dev.txt` in a local `.venv` or report the missing dependency clearly — never claim PDF QA without rendering.
3. **Visual QA (Inspect Every Rendered Page)**:
   - Open every rendered PNG in `.tmp/qa-<slug>/` and verify:
     - Zero text clipping, overlapping labels, overflow outside rounded cards, or broken arrows.
     - Legible thumbnails/crops matching the right part codes.
     - Clean contrast (muted prior parts vs. accented new parts), consistent `01 / NN` pagination, and complete Unicode glyph coverage.
   - Fix any visual defect in `guide.json` or `diagrams/*.json`, re-render, and re-inspect.
4. **Clean Up & Record QA**:
   - Remove temporary `.tmp/qa-<slug>/` renders when done.
   - Update the `PDF Visual QA` section in `designs/<slug>/VERIFICATION.md` with exact pages inspected, fonts used, renderer command, and remaining honest limitations.
   - Link `build-guide.pdf` and `diagrams/*.svg` in `designs/<slug>/README.md`.
