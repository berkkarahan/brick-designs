# Explicit Assembly Documentation & Diagram Authoring

Model the clarity and explicitness of every step after `designs/mini-palet-r1/Mini_Palet_R1_Yapim_Plani.pdf`.

## Step anatomy
Every step must answer four questions without guessing:
1. **What parts are added right now?** Exact `parts.json` codes and quantities (`parts: [{code, quantity}]`). Zero uncounted extras.
2. **Where and in what orientation do they attach?** Cite `(col, row)` coordinates on frames (matching a `hole_grid`), left/right/front/back, and inside-to-outside ordering.
3. **What moves or gets stacked?** For shafts/axles with 3+ parts, provide an `axle_sequence` (`from_label`, `to_label`, `items: [{index, code, role}]`).
4. **How does the builder confirm the step succeeded?** Concrete, observable `check` (free spin, clearance gap, alignment, independent motor direction, cable slack).

## Visual language for `diagrams/*.json`
Keep every canvas within `480 x 280` points and use consistent colors:
- Prior / already-installed parts: muted grays (`#c9d2d8`, `#9aa8b2`, stroke `#647580`).
- Newly added parts in this step: accent teal (`#167c80` / `#e4f1f2`) or warm orange (`#d97724` / `#f5c799`).
- Insertion/motion arrows: `line` or `polyline` with `arrow: true`, crisp stroke (`width: 1.5–2.2`).
- Use `roundrect`, `polygon` (isometric faces), `ellipse` (isometric holes/wheels), `badge` (callouts like `5A · MOTOR + PINS`), `hole_grid` (2D `(x, y)` Technic frame maps), and `image` (repo-contained asset references) to make connections unmistakable.
- Never present schematic vector diagrams as CAD collision checks or exact molded geometry.

## Electrical & control steps
- Separate mechanical assembly from wiring (`parts: []` for cable-connection steps using permanently attached motor/receiver leads).
- Include a wiring diagram panel and a **control/motion truth table** (`table: {title, headers, rows}`) showing requested movement vs. left/right motor or actuator action.
- Remind the builder to power off while wiring and start tests at lowest speed with wheels/tracks lifted.

## Language & typography
Match the user's conversational language across `instructions.md`, `guide.json`, and diagram labels. Flag non-ASCII text (such as Turkish `ş, ğ, ı, İ, ö, ü, ç`) so `pdf-builder` passes covering `--font` and `--bold-font` TTF paths.

## Never touch imported originals
For designs with `"origin": "imported"`, preserve the original PDF byte-for-byte. Save newly authored documentation only in a clearly named revision subfolder if requested.
