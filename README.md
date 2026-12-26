# Kitchen refurbishment

**K04 · 26 December 2026 · Current project record · All lengths in mm**

An L-shaped kitchen with porcelain-faced cabinetry, a timber prep counter at the window and a clear route between the sink, dishwasher and pantry. [Design intent](docs/design.md) explains what the room should feel like and why the appliances moved.

> **Corner base measured at approximately 1,073–1,074 mm.** The full corner plan is confirmed. Use the existing bottom between the sides as the length template for both [corner rails](docs/rails.md). No second deduction for side thickness.

> **Keep AKKIT 402 off the worktop.** Its maximum tile size is 600 × 600. The proposed strip is 600 × 2,600. No substitute, support detail or time for cutting a bonded slab is confirmed. [Adhesive hold](docs/surfaces.md#worktop-adhesive-hold)

> **Prioritise the [eight trial top rails](docs/rails.md) and the 50 mm divider.** The owner deferred the sink and the last drawer cabinet beyond the wine cooler. No new cuts were reported. Preserve the intact long panel until the dishwasher divider has a confirmed source.

## Where work stopped

| Area | Latest report |
| --- | --- |
| Corner, induction, cutting-board slot and flatware | Main panels reported cut. One flatware side is shallower. Confirm the clear width at each rail and check the actual Blum runner before changing that side. [Rail schedule](records/rails.csv) |
| Right wall | Slot 150, dishwasher 600 clear, divider 50, hob 800 and flatware 400. R7 under timber remains in the final layout. [Right wall](docs/layout.md) |
| Sink | Deferred until after the gathering. Both shortened panels still have their full 600 depth. [Saved dimensions for sides on the base](docs/joinery.md#sink-hold). No verified set or material allocation. |
| Outstanding | Rail stock, pivot jig, spacer fixing, runners, supports, appliance fit, services, remaining units, slabs and fronts. No installation or commissioning reported. |

![K04 right-wall elevation with current bay widths and finish transition](drawings/right-wall-K04.svg)

## First check on return

1. Keep the cut corner bottom intact. Clamp each cabinet square and compare the actual inside spans with the [rail plan](docs/rails.md). Keep rails separate from stock reserved for cabinet panels.
2. Keep the 600 dishwasher bay clear. The 19 upright and 31 packing belong inside the separate 50. The large reclaimed bottom cannot serve the divider, the flatware side and the sink at once. Check [physical stock](records/stock.csv) first.
3. Keep the feet at the measured 100 including the plate, adjusting only for floor variation. Verify independent support for the thin worktop across the machine, around the hob, at the exposed end and under both sides of the timber joint before loading.

## How to read this repository

| Question | Current source |
| --- | --- |
| How should it look and work? | [Design brief](docs/design.md) |
| What was measured and where is zero? | [Room, layout, windows, plumbing and upper cabinets](docs/layout.md) · [Right-wall coordinates](records/right-wall.csv) |
| What was cut and what remains? | [Joinery, spacer, rails and lighting](docs/joinery.md) · [Stock](records/stock.csv) · [Cut status](records/cuts.csv) · [Next-cut worksheet](records/next-cut.md) |
| Which equipment and clearances? | [Appliances, fittings and manufacturer links](docs/appliances.md) |
| What happened to the walls, slab and fronts? | [Surface preparation and worked sections](docs/surfaces.md) |
| Which earlier measurement changed? | [Decision history and supersession table](docs/history.md) · [Versioned source archive](archive/README.md) |
| Starting another assistant session? | [Handoff rules](AGENTS.md) |

**Version rule.** K04 is the project snapshot, including site updates after the PDFs. Document numbers such as RW03, KR06 and AR02 are local to their series. The [archive](archive/README.md) preserves conflicting alternatives for traceability. Its cut lists are retired. If a new site measurement conflicts with a target, record the discrepancy and resolve it before fabrication. Do not silently overwrite the original measurement.

Run `python3 tools/check.py` from the repository root to check recorded arithmetic, version links, archive integrity and stock references. These checks cannot confirm the actual panels, structural support, service clearances or appliance compatibility.
