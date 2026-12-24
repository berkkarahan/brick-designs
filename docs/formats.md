# Data contracts (schema version 1)

All paths below are relative to the repository root. CLI commands require Node.js >=20. JSON uses positive integer piece counts or null for unknown stock; design requirements must have positive integer counts.

## Canonical inventory
`inventory/parts.json` contains:
- `schema_version`: 1
- `sources`: unique `{id, label, kind, path?, url?, sha256?, notes?}`. `kind` is `image`, `pdf`, `product`, or `user`. Local paths stay inside the repo; optional SHA-256 is verified.
- `parts`: unique `{id, name, category, identity_status, notes, lots}`. `identity_status` is `identified` (descriptive identity established), `inferred` (candidate identity), or `unknown`. It never means mechanically tested.
- `lots`: `{import_id, quantity, quantity_basis, source_id, location, notes}`. `quantity` is the total acquired, already multiplied by copies. `quantity_basis` is `printed`, `visual_estimate`, `user_confirmed`, `measured`, or `unknown`; `unknown` requires `quantity: null`.
- `imports`: canonical receipts `{id, manifest_hash, copies, created_at, source_ids, notes, changes:[{part_id,quantity}]}`.

IDs use lowercase letters/digits separated by hyphens. Receipts and lots must agree. Query totals are computed from lots; no second editable total exists.

## Inventory summary (`summary [--json]`)
`node tools/inventory.mjs summary --json` returns:
- `total_part_types`, `total_known_pieces`, `total_reliable_pieces`
- `categories`: sorted array of `{category, part_types, known_pieces, reliable_pieces, inferred_parts, unknown_quantity_parts, part_ids}`
- `unknown_only_parts`: part IDs with `known_quantity === 0 && has_unknown_quantity`
- `affordance_warnings`: actionable warnings covering unknown-only lots, mixed-size assortment pools, absent structural categories (straight liftarm beams, bricks, plates), and low frame counts.

## Import manifest
`inventory/imports/<id>.json`:
```json
{
  "schema_version": 1,
  "id": "purchase-example",
  "copies": 1,
  "sources": [
    {
      "id": "example-evidence",
      "label": "User counted pins",
      "kind": "user",
      "notes": "Example only"
    }
  ],
  "notes": "Example shape; not owned stock.",
  "items": [
    {
      "part_id": "example-pin",
      "part": {
        "name": "Example measured pin",
        "category": "pins",
        "identity_status": "identified",
        "notes": "A new descriptive part"
      },
      "quantity": 4,
      "quantity_basis": "user_confirmed",
      "source_id": "example-evidence",
      "location": "User message: four pins"
    }
  ]
}
```

Use `part` metadata only for new IDs; existing IDs use `part_id` alone. Quantities are per kit and `copies` multiplies them. Merge evidence about the same unit before importing. A different import ID denotes another acquisition, not another photo.

## Design parts list
`designs/<slug>/parts.json` contains `schema_version`, optional `origin` (`"authored"` default or `"imported"`), `name`, `status`, `notes`, and `requirements`.
Each requirement has `code`, `description`, `quantity`, `part_id`, `match_status`, `notes`, and optional `candidates`.
- `exact`: the requirement refers to the established descriptive stock identity.
- `tentative`: a candidate stock ID may match a more specific requirement.
- `unresolved`: `part_id` is `null`; `candidates` may list known stock IDs that need inspection. Permitted only in historical `"origin": "imported"` designs; rejected as `shortage` (`unmapped_missing_part`) in `"authored"` or `--strict` checks.

Codes are unique. Repeated stock IDs across different codes are aggregated before comparison.

## Stock results, ceilings, and exit codes
`check <design-folder> [--strict] [--json]` emits `design`, `origin`, `strict`, `status`, `buildable_within_recorded_stock`, `rows`, and `stock_reserved: false`. Each row includes `codes`, `required`, `owned_known`, `has_unknown_quantity`, `missing`, `status`, optional `reason`, `notes`, and `candidates`.
- `covered_by_recorded_stock`: verified `exact` + `identified` match with `reliable_quantity >= required`.
- `shortage`:
  - **Hard ceiling (all designs & all parts, including `inferred`, `tentative`, `visual_estimate`)**: `!has_unknown_quantity && required > owned_known` (`exceeds_recorded_stock`).
  - **Strict / `"authored"` mode**:
    - `part_id: null` (`unmapped_missing_part`)
    - `owned_known === 0` (`unknown_stock_unbacked`)
    - `required > owned_known` even when unknown lots exist (`exceeds_known_stock`)
  - **Non-strict / `"imported"` candidate pool**: unresolved rows sharing a candidate set whose candidates all have known counts fail if combined `required > poolKnown` (`exceeds_candidate_pool`).
- `needs_verification`: fits within `owned_known` (or imported unresolved within candidate pool), but identity, mapping, or `visual_estimate` / unknown remainder still requires physical check. Never falsely labeled `covered_by_recorded_stock`.

CLI exit codes: `0` success/covered, `1` shortage, `2` invalid input/I/O error, `3` needs verification. `validate` also checks all designs for shortages and verifies that any existing `inventory-check.json` matches the live `checkDesign()` output. `--json` returns JSON; errors go to stderr.

## Guide source (`guide.json`)
`guide.json` requires: `title`, `status`, `introduction`, `verification_notes` (nonempty string array), and `steps`.
Optional publication-grade fields (modeled on `Mini_Palet_R1_Yapim_Plani.pdf`):
- Cover: `subtitle`, `kicker`, `footer_left`, `workflow_steps`, `hero_diagram`, `hero_badge`, `hero_caption`, `summary_highlights: {heading, text}`, `how_to_read`, `before_starting`, `disclaimer`.
- Parts pages: `part_visuals: {<code>: {label?, note?, src?, crop?: [x,y,w,h]}}` (normalized `0..1` or pixel crops inside repo), `part_groups: [{title, subtitle?, codes, axle_ruler?: [{code?, length_l, quantity?, label?}], note?, warning?}]`.
- Steps: each step requires `title`, `check`, `parts: [{code, quantity}]`, either `instruction` or `instructions` (array), and either `diagram` (JSON path) or `diagrams: [{diagram, caption?}]`. Optional: `summary`, `axle_sequence: {from_label, to_label, items: [{index?, code, role}]}`, `callout`, `table: {title?, headers, rows}`.
- Final page: `final_summary: {title?, subtitle?, rows?: [{part, total, distribution}], pre_run_check?, limitations?, references?}`.

The sum of added parts across steps must exactly equal `parts.json` requirements. Reused/adjusted pieces are described in instructions, not added again.

`tools/render_guide.py` automatically validates inventory compliance when rendering inside `designs/<slug>/` (pass `--inventory <path>` to override or `--skip-inventory-check` for isolated fixture tests). Pass `--render-pngs <dir>` to export PNG pages for visual QA via PyMuPDF.

## Diagram JSON (`diagrams/*.json`)
Contains `width`, `height` (within `480 x 280` points), and `primitives`. Coordinates start at top-left. Text is baseline-positioned.
Supported primitives:
- `rect`: `{x, y, width, height, fill?, stroke?, stroke_width?}`
- `roundrect`: `{x, y, width, height, rx?, fill?, stroke?, stroke_width?}`
- `circle`: `{cx, cy, r, fill?, stroke?, stroke_width?}`
- `ellipse`: `{cx, cy, rx, ry, fill?, stroke?, stroke_width?}`
- `line`: `{x1, y1, x2, y2, stroke?, width?, arrow?}`
- `polygon`: `{points: [[x, y], ...], fill?, stroke?, stroke_width?}`
- `polyline`: `{points: [[x, y], ...], stroke?, width?, arrow?}`
- `text`: `{x, y, text, size?, fill?}`
- `badge`: `{x, y, text, fill?, text_color?, size?, padding_x?, padding_y?}`
- `hole_grid`: `{x, y, cols, rows, pitch, border_only?, highlights?: [{col, row, fill?, stroke?}], frame_fill?, frame_stroke?, x_labels?, y_labels?}`
- `image`: `{src, x, y, width, height, crop?: [x, y, w, h]}` (repo-contained path)

All primitives are bounds-checked and exported identically to PDF and matching `.svg` files. Never portray schematic diagrams as CAD fit verification.
