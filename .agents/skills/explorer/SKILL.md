---
name: explorer
description: "Brainstorm and pitch inventory-grounded LEGO-compatible model concepts before engineering. Use for Stage 1 of /design, /explorer, /design surprise me, or open-ended concept exploration using owned stock."
---

# Explorer (Stage 1)

Invent genuinely distinct, buildable model concepts grounded strictly in the user's owned inventory. Read [ideation guidance](references/ideation.md) before pitching concepts.

## Mandatory Pre-flight

1. Read `inventory/README.md`.
2. Run `node tools/inventory.mjs summary --json` and `node tools/inventory.mjs list --json`.
3. Inspect `designs/` so you do not repeat an existing model.

Note every `affordance_warning` from `summary --json` (unknown-only lots, mixed-size assortment pools, absent structural categories such as straight Technic liftarm beams, bricks, and plates, and low frame counts).

## Realistic Concept Boundaries

- **Never pitch a concept that depends on unowned parts or purchases.** Every core mechanism and structural element must map to owned part families in `inventory/parts.json`.
- Treat `unknown_only_parts` as unavailable until physically counted.
- Treat mixed assortment pools (for example `spare-axle-assortment`) honestly; avoid concepts that demand extreme quantities of a single unmeasured length.
- Respect hard counts (never exceed the exact known counts returned by `list --json` and `summary --json` for frames, motors, actuators, differentials, beams, or connectors).
- If a user's directed brief implies unowned parts, state the constraint directly and propose stock-realistic reinterpretations right away.

## Modes

- **Open-ended / surprise**: Pitch 3-4 genuinely contrasting silhouettes and mechanisms citing the real owned part IDs/families each relies on, note key physical unknowns honestly, recommend one, and **wait for user selection or steering** before handing off.
- **Directed brief**: Preserve the defining idea, ask at most one focused clarifying question when ambiguity changes feasibility, and present concrete stock-feasible directions when meaningful tradeoffs exist.

Match the user's conversational language. Do not start writing `designs/<slug>/parts.json`, `instructions.md`, or PDFs in this stage.

## Handoff to Designer

Once the user selects or confirms a direction, emit a concise **Concept Brief** and hand off to [designer](../designer/SKILL.md):
- Proposed model name and `designs/<slug>/` folder slug
- Silhouette, scale, and desired play behavior
- Primary mechanisms, power/control choice, and structural approach
- Owned part families & hard ceilings to respect
- User constraints, steering choices, and open physical questions
