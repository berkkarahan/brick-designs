# Publication-Grade Assembly PDF Standards

Benchmark: `designs/mini-palet-r1/Mini_Palet_R1_Yapim_Plani.pdf` (19 pages, A4 portrait).

## Page-by-Page Structure
1. **Cover Page**:
   - Teal 5pt top accent bar + uppercase kicker (`MODEL NAME / ILLUSTRATED BUILD GUIDE`).
   - Bold title, concise subtitle, workflow strip (`FIND PARTS -> FOLLOW STEPS -> CHECK`).
   - Hero isometric assembly card (`hero_diagram`) with badge and honest schematic caption.
   - Step-count summary card, **How to read** color legend (gray = prior, orange/teal = newly added, arrows = insertion direction), amber **Before building** callout, and prototype disclaimer.
2. **Visual Part-Sorting Pages (`part_groups` + `part_visuals`)**:
   - Split cleanly by function: mechanical parts, motors/electronics, pins/bushes/axles.
   - Each card shows teal code pill (`F1`, `T1`, ...), bold `xN` count, cropped real product photo from `inventory/sources/*.png`, concise title, and disambiguation note.
   - Add an amber pre-build callout (bench-test motors/receiver/remote before assembly; verify unmeasured sizes).
   - Include `axle_ruler` (`1L = 8 mm`, print at 100%) whenever axles appear in `parts.json`.
3. **Assembly Step Pages**:
   - Teal rounded step-number pill (`01`, `02`, ...) + imperative title + 1-line summary.
   - Horizontal **PARTS ADDED IN THIS STEP** visual card tray (empty/omitted note for wiring-only steps).
   - Optional `axle_sequence` directional `1 -> N` stacking strip (`INSIDE -> OUTSIDE`) for complex shafts.
   - Single large diagram or side-by-side multi-panel `diagrams` row combining:
     - Isometric view (`polygon` + `ellipse` + `line`/`polyline` arrows), muted gray prior vs. orange/teal new parts.
     - 2D `(x, y)` `hole_grid` face map highlighting exact attachment holes.
     - Photo-based `image` wiring diagram for electronics steps.
   - Numbered circular-badge `instructions` (short, imperative, concrete).
   - Optional `table` for motion/control mappings (e.g., left/right track vs. remote input).
   - Bottom amber **`Check`** callout card with an observable success criterion.
4. **Final Reconciliation & Provenance Page (`final_summary`)**:
   - Full parts summary table (`Part / code`, `Total`, `Distribution`).
   - Pre-power-on checklist card.
   - Honest scope/limitations statement and source/reference citations.

## Palette & Typography
- Primary Accent: `#167c80` (soft fill `#e4f1f2`)
- Secondary New-Part Accent: `#d97724` (orange)
- Primary Ink: `#183447`
- Muted Gray (prior parts / captions): `#647580` (card bg `#f4f7f9`, border `#d7e2e8`)
- Amber Callouts: bg `#fdf4e7`, border `#efd6b1`, ink `#6e4b1c`
- Footer: horizontal rule + left status note + `01 / NN` right-aligned page count.

## Supported `render_guide.py` Features
- Core primitives: `rect`, `circle`, `line` (`arrow`), `text`.
- Rich primitives: `roundrect`, `polygon`, `polyline` (`arrow`), `ellipse`, `badge`, `hole_grid`, `image` (with optional `crop: [x, y, w, h]`, normalized `0..1` or pixels).
- Renderer flags: `--font`, `--bold-font`, `--inventory`, `--render-pngs <dir>`, `--validate-only`.
- Safety: renderer automatically enforces inventory compliance (no unmapped/over-budget parts in authored designs) and exact step-to-BOM totals before writing `build-guide.pdf` and matching `diagrams/*.svg`.

## Visual QA Defects to Catch
- Truncated `PartCard` titles or notes — shorten `part_visuals[code].label` / `note` so nothing cuts off mid-word.
- Overlapping text/arrows inside `diagrams/*.json` — reposition coordinates cleanly and re-validate.
- Wrong `image` crop box showing neighboring parts — inspect the cropped thumbnail visually and tighten `[x, y, w, h]`.
- Missing Unicode glyphs (boxes/tofu) — supply a covering TTF pair via `--font` and `--bold-font`.
- Sparse or overly cramped step pages — split multi-operation steps into `5A` / `5B` sub-panels or separate steps.
