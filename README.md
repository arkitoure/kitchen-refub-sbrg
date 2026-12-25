# Kitchen refurbishment

**K01 · 25 December 2026 · Current project record · All lengths in mm**

An L-shaped kitchen with porcelain-faced cabinetry, a timber prep counter at the window and a clear route between the sink, dishwasher and pantry. [Design intent](docs/design.md) explains what the room should feel like and why the appliances moved.

> **Resume here. The sink cabinet is on hold.** Two reclaimed panels have already been shortened. Neither finished size has been verified. No complete matching set of sides and bottom has been established. Keep the remaining large base intact. The owner has rejected raising the feet to make up missing height.

## Where work stopped

| Area | Latest report |
| --- | --- |
| Corner, induction, cutting-board slot and flatware | Main panels reported cut. Dimensions in the [cut ledger](records/cuts.csv) are intended sizes unless recorded as measured. Assembly, rails and on-site fit remain unconfirmed. |
| Sink | The 800-wide plan needs different bottom widths depending on the joint. The change to 748 sides assumed an 800-wide bottom that had never been secured. See [the reconciliation](docs/joinery.md#sink-hold). |
| Right wall | The 150 slot precedes the dishwasher. The 50 spacer follows it. The clear opening is 811–1,411. The hob begins at 1,461. See [the dimensioned layout](docs/layout.md). |
| Outstanding | Spacer, rail cuts, last drawer unit, remaining sink-wall storage, final services, supports, surfaces, fronts and upper/tall work. No completed slab installation recorded. |

![K01 right-wall elevation with current bay widths and finish transition](drawings/right-wall-K01.svg)

## First check on return

1. Put the **two shortened pieces**, the **remaining old side** and the **two reported bottoms** side by side. Record actual usable length, depth, thickness and condition against [their separate stock IDs](records/stock.csv). Check identities against earlier reports before counting anything twice.
2. Check the actual corner box and both valve clearances. Reconcile one complete sink box on paper before allocating the large bottom, which was also earmarked for the dishwasher divider. A trial frame is only a proposal.
3. Keep the feet at the measured 100 including the plate, adjusting only for floor variation. Verify the level across both runs. The 30 board, thin porcelain, cutouts, joints and appliance openings still need an independent support solution before loading.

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

**Version rule.** K01 is the project snapshot, including site updates after the PDFs. Document numbers such as RW03, KR06 and AR02 are local to their series. The [archive](archive/README.md) preserves conflicting alternatives for traceability. Its cut lists are retired. If a new site measurement conflicts with a target, record the discrepancy and resolve it before fabrication. Do not silently overwrite the original measurement.

Run `python3 tools/check.py` from the repository root to check recorded arithmetic, version links, archive integrity and stock references. These checks cannot confirm the actual panels, structural support, service clearances or appliance compatibility.
