# Kitchen refurbishment

**K05 · 28 December 2026 · Current project record · All lengths in mm**

[Panel schedule](records/panels.md) · [Regalboden shopping list](records/boards.md) · [Separate cross braces](docs/rails.md) · [Print sheets](print/README.md)

An L-shaped kitchen with porcelain-faced cabinetry, a flush timber prep surface at the window and a clear route between the sink, dishwasher and pantry. The [design brief](docs/design.md) records the intended sight lines and the reasons for the layout.

## Current site record

**Keep the cabinet heights.** The owner returned the thinner board and obtained **two long 50 mm SwissporBOARD panels**. Confirm the nominal 2,600 × 600 format on site. Feet 100 including plates + complete body 767 = **867**. Adding 50 backing, an estimated 4 compressed adhesive and 7 porcelain gives **928**. The backing alone reaches 917. No extra underlay or bridge thickness is included.

| Window | Existing sill | Sill to moving lip | Derived lip | Gap at 928 | Gap at 927–929 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Induction | 850 | 85 | 935 | 7 | 6–8 |
| Sink | 860 | 85 | 945 | 17 | 16–18 |

Both sills and rises are owner measurements. The gaps assume a common floor reference. Check the lowest point of each moving window against the dry stack over the entire swing. The 600 dishwasher bay has only 2 above its 865 minimum. A level surface can be too high. [Full calculation and physical check](docs/surfaces.md#worktop-lengths-and-windows)

![Right wall with appliance bays, height and timber joint](drawings/right-wall-K05.svg)

## Next workshop session

| Area | Work reported | Next check |
| --- | --- | --- |
| LeMans | Box assembled, rear aligned. Bottom about 1,073–1,074 wide. **70 front rail fixed** | Check upper pivot and front corners before closing the top. The 120 piece is intended at the rear. |
| R1 slot, R4 induction, R5 flatware | Main panels cut. Hob rail work started. R5 has a shallow side. | Measure actual spans, runners, grooves and hob clearance. Preserve banded fronts. |
| Sink and R7 | Unbuilt. Two shortened sink candidates remain 600 deep. | Test method B with 748 sides standing on full-width 800 and 400 bottoms. Keep existing method A boxes intact. |
| R3 and new stock | 50 divider allowance includes 19 upright and 31 packing. | Check OLD-BIG, SHORT-1 and SHORT-2. Plan **3–6** full-depth boards for these three jobs, plus one only if R5 needs a new side. |
| Worktop | No slab bonding reported. | AKKIT 402 excluded for the strip. Confirm support across appliance openings, seams and cutouts, heat limits, adhesive and fabrication sequence. |

The shop count assumes no other loose stock. Upper panels, braces, packing, finishing work, the undecided sink-wall storage and tall housings remain separate. The [board layout](records/boards.md) preserves the full depth for the R7 bottom.

## Project index

| Question | Record |
| --- | --- |
| Which components are already cut? | [Panel sets](records/panels.md) · [Cut status](records/cuts.csv) · [Physical stock](records/stock.csv) |
| What should I measure before cutting? | [Joint types and front corners](docs/joinery.md) · [Worksheet](records/next-cut.md) · [Yield calculations](records/nesting.csv) |
| Where does each bay start? | [Survey and services](docs/layout.md) · [Coordinates](records/right-wall.csv) |
| What is the height at each surface? | [Stack](records/heights.csv) · [Sash calculations](records/windows.csv) · [Worktop and wall prep](docs/surfaces.md) |
| What needs a template? | [Appliances, fittings and references](docs/appliances.md) · [Rail positions](records/rails.csv) |
| What changed? | [History](docs/history.md) · [Retired source drawings](archive/README.md) · [Handoff rules](AGENTS.md) |

Use K05 for the current plan. Historical documents retain the dimensions of their own revision. Verify actual stock and interfaces against the [worksheet](records/next-cut.md). Run `python3 tools/check.py` from the repository root to verify arithmetic, coverage, links, stock and archive integrity. These checks cannot establish field fit, structural capacity or fabrication readiness.
