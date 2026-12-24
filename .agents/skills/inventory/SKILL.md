---
name: inventory
description: "Query this repository's LEGO-compatible stock and reason about kit components from screenshots or product links. Use when /inventory is invoked, when asking what parts are owned, or when importing explicitly owned parts. Product inspection alone does not add stock."
---

# Inventory

Work relative to the repository root containing `inventory/parts.json`, not this skill directory. Read [component reasoning](references/components.md) when interpreting images or product links and [imports](references/imports.md) before changing stock. Consult `docs/formats.md` at the repository root for the JSON contract.

## Choose the operation from intent

- Bare `/inventory`: run `node tools/inventory.mjs summary --json` and `node tools/inventory.mjs list --json`, then summarize by category with `affordance_warnings`, unknown-only stock, assortment pools, and missing structural categories. Never modify stock.
- A question: inspect the inventory using `summary --json` and `list <query> --json`. Reason across categories when useful; a literal search for "tank" is not a compatibility analysis. Cite local part IDs and distinguish counted, estimated, unknown-only, and mixed-assortment quantities.
- A supplied screenshot or link without explicit ownership or "add": inspect components and compare against stock. No import, acquisition, or receipt.
- "Add", "I own", or "I bought": analyze evidence and import one complete kit unless another quantity was specified. State this assumption in the result. Do not ask for routine reconfirmation.

Think independently. Identify functional groups and likely mechanisms, combine multiple views, reconcile evidence, and offer useful conclusions. Ask one focused question only if an unresolved purchased variant, copy count, or acquisition identity would corrupt stock. Nonblocking unknowns belong in the record.

## Honest and realistic stock conclusions

- Printed counts from a user-confirmed kit are recorded quantities, not a physical inspection. Visual estimates remain estimates. Unknown dimensions or identity remain unresolved even when the quantity is clear.
- Unknown-only lots (`known_quantity: 0`, `quantity: null`) **cannot** be relied on in authored designs until physically counted.
- Mixed-size assortment pools (such as `spare-axle-assortment`, 30 pieces across unknown lengths) **cannot** guarantee arbitrary single-length sub-counts.
- Do not assume unrecorded structural categories exist (for example, straight Technic liftarm beams, standard bricks, or plates). Always surface absent categories via `summary --json`.
- A photo-derived standard equivalent does not establish genuine LEGO branding, tolerances, electrical behavior, or compatibility.

Use the CLI for arithmetic, manifest validation, and writes. Preserve original evidence and references. Report what changed, assumptions, and verification needs; for inspection, explain the component breakdown without claiming an addition.

For design requests, route to the sibling [design orchestrator](../design/SKILL.md) (or [explorer](../explorer/SKILL.md) for concept brainstorming) and pass the stock summary and affordance warnings. Do not turn an inventory query into unsolicited model generation.
