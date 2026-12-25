# How to resume this kitchen project

The owner is building the cabinets personally. Be brief and direct. Give finished sizes in mm. Read the current project revision on the default branch before answering. This repo is public. Keep personal details and unrelated chat out of it.

## Read first

1. Start with README.md and its current status. Check the last commit and follow the current links. Check docs/design.md for the intended appearance and how the kitchen is used.
2. Read records/stock.csv and records/cuts.csv before proposing any irreversible work. Read docs/joinery.md for the joint type, available stock and unresolved sink box. Check docs/layout.md for the origin of each dimension. For interfaces use docs/appliances.md and docs/surfaces.md.
3. Check docs/history.md for conflicts and the reason a prior value changed. Files under archive/ are frozen historical sources. Even the newest drawing can predate site changes. Never select by the highest number across different document families.
4. Distinguish field observations, design targets, derived examples, manufacturer references and suggested alternatives. A reported cut does not confirm the finished dimension, assembly, fit, support or commissioning.

## Before giving a cutting instruction

- Account for every piece of the complete cabinet, including both matched sides and the correct bottom. Show the physical source ID, measured usable dimensions and thickness, prior use or reservation, finished dimensions, orientation, kerf and surviving offcut. State what another cabinet loses if stock moves. Do not assign a physical piece twice.
- If a necessary measurement is missing, name it. Offer a reversible check or ask only for that missing value. Do not tell the owner to cut one component of an unverified set. A formula or a catalogue dimension cannot establish that material exists.
- Keep the 100 mm foot assembly as the starting point. Use adjustment only to level uneven floors. The owner wants rails listed separately. Preserve the 600 mm finished worktop depth and the door and plinth lines unless the owner changes them.
- Use the exact appliance suffix, supplied template, measured clearances and verified support details for appliance and slab work. Do not transfer a different manufacturer's system approval to this installation.

## Updating the record

When project information changes, increment the project revision, date it and describe the old and new values, source and reason. Update the active records and linked summaries together. Preserve previous drawings under distinct revision names. Record actual cuts and resulting offcuts only after confirmation. Use Git history to recover past snapshots. Run the repository checks described in README.md before committing changes.
