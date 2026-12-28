"""Offline checks for the handoff. No external packages or network required."""
from decimal import Decimal
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree
import csv
import hashlib
import re

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise SystemExit("ERROR " + message)


def table(name, key):
    with (ROOT / name).open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    require(rows and all(None not in row and None not in row.values() for row in rows),
            f"Malformed rows in {name}")
    index = {row[key]: row for row in rows}
    require(len(index) == len(rows) and "" not in index, f"Duplicate or empty {key} in {name}")
    return index


def check_heights(heights, windows, readme, layout):
    """Rebuild the stack, then derive each clearance from the two survey readings."""
    expected = {"Floor": 0, "Feet": 100, "Body": 767, "Extra": 0,
                "SwissporBOARD": 50, "Adhesive": 4, "Porcelain": 7}
    require(list(heights) == list(expected), "Stack order or layers changed")
    levels = {}
    total = 0
    for layer, thickness in expected.items():
        total += thickness
        row = heights[layer]
        require(int(row["thickness_mm"]) == thickness and int(row["cumulative_mm"]) == total,
                f"Check thickness or elevation at {layer}")
        levels[layer] = total
    require(levels["Body"] - 865 == 2, "Dishwasher minimum clearance changed")
    surfaces = (ROOT / "docs/surfaces.md").read_text(encoding="utf-8")
    require(f"| SwissporBOARD | 50 | {levels['SwissporBOARD']} |" in surfaces and
            f"| Porcelain slab | 7 | **{total}** |" in surfaces, "Check surface section")
    require(set(windows) == {"Right", "Sink"}, "Expected both windows")
    for wall, label, sill in [("Right", "Induction", 850), ("Sink", "Sink", 860)]:
        row = windows[wall]
        lip = sill + 85
        above = lip - levels["SwissporBOARD"]
        gap = lip - total
        require((int(row["sill_mm"]), int(row["sill_to_lip_mm"])) == (sill, 85) and
                int(row["derived_lip_mm"]) == lip and int(row["above_board_mm"]) == above,
                f"Check reported heights at {wall} window")
        for top in range(total - 1, total + 2):
            require(int(row[f"gap_at_{top}_mm"]) == lip - top,
                    f"Check {wall} window gap at {top}")
        require(row["minimum_swing_gap_measured_mm"] == "",
                f"Record any measured swing at {wall} in a new revision")
        span = f"{gap - 1}–{gap + 1}"
        require(f"| {label} | {sill} | 85 | {lip} | {gap} | {span} |" in readme and
                f"| {sill} | 85 | {lip} | {above} | {total - sill} | **{gap}** | {span} |" in surfaces,
                f"Check {wall} window summary")
    for key in ("sill_mm", "sill_to_lip_mm", "derived_lip_mm", f"gap_at_{total}_mm"):
        require(f"| {windows['Sink'][key]} | {windows['Right'][key]} |" in layout,
                f"Missing window data in layout for {key}")
    return levels


def check_nesting(nesting, run, levels):
    """Estimate only. A second full-depth part comes from the crosscut tail."""
    side = levels["Body"] - levels["Feet"] - 19
    targets = {
        "P1": ("Sink", 800, 600, 0), "P2": ("R7", side, 579, int(run["R7"]["width_mm"])),
        "P3": ("R7", side, 579, 0), "P4": ("Sink", side, 579, 0),
        "P5": ("Sink", side, 579, 0), "P6": ("R3", levels["Body"], 579, 0),
        "P7A": ("R5", side + 19, 579, 0), "P7B": ("R5", side, 579, 0),
    }
    require(set(nesting) == set(targets), "Missing or unexpected shopping slot")
    for slot, row in nesting.items():
        length, depth, thickness, kerf = (Decimal(row[k]) for k in
            ("blank_length_mm", "blank_depth_mm", "thickness_mm", "kerf_mm"))
        require((length, depth, thickness, kerf) == (1200, 600, 19, Decimal("2.6")),
                f"Check board size or nominal kerf at {slot}")
        first, front, second = (Decimal(row[k]) for k in
            ("first_length_mm", "first_depth_mm", "second_length_mm"))
        require((row["module"], first, front, second) == targets[slot],
                f"Wrong module, side or bottom at {slot}")
        tail = length - first - kerf - (second + kerf if second else 0)
        rear = depth - front - kerf if front < depth else 0
        require(tail >= 0 and rear >= 0 and Decimal(row["remainder_length_mm"]) == tail
                and Decimal(row["rear_strip_width_mm"]) == rear,
                f"Check crosscut tail and rear strip at {slot}")
    for slot, stock_id in [("P4", "SHORT-1"), ("P5", "SHORT-2"), ("P6", "OLD-BIG")]:
        require(stock_id in nesting[slot]["condition"], f"Check stock condition at {slot}")
    boards = (ROOT / "records/boards.md").read_text(encoding="utf-8")
    require("P7A" in nesting["P7B"]["condition"], "R5 replacements must be alternatives")
    for usable in (0, 1, 2):
        needed = 3 + (2 - usable)
        require(f"| {usable} | **{needed} boards** | **{needed + 1} boards** |" in boards,
                f"Check shopping quantity with {usable} reused sink sides")


def check_profile(figure, levels):
    """The drawing uses a 54 px left origin, 560 px floor and 0.4 px/mm."""
    def rectangle(node):
        return tuple(round(float(node.get(k)), 3) for k in ("x", "y", "width", "height"))

    def profile(x, width, bottom, top, inset=0):
        return tuple(round(value, 3) for value in (54 + .4*x + inset, 560 - .4*top + inset,
                     .4*width - 2*inset, .4*(top - bottom) - 2*inset))

    rects = {rectangle(node) for node in figure.getroot().findall("{*}rect")}
    for a, b in [("Extra", "SwissporBOARD"), ("SwissporBOARD", "Adhesive"),
                 ("Adhesive", "Porcelain")]:
        require(profile(11, 2600, levels[a], levels[b]) in rects, f"Drawing layer mismatch at {b}")
    require(profile(2611, 3380 - 2611, levels["Body"], levels["Porcelain"]) in rects and
            profile(0, 3380, 0, levels["Body"]) in rects, "Dishwasher line or timber level differs")
    for group in figure.iter():
        if "data-start" in group.attrib:
            x, end = int(group.get("data-start")), int(group.get("data-end"))
            require(rectangle(group.find("{*}rect")) ==
                    profile(x, end - x, levels["Feet"], levels["Body"], inset=1),
                    f"Visible bay differs from coordinates at {group.get('id')}")


def check():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    rev = re.search(r"\*\*(K\d+)\s", readme).group(1)
    run = table("records/right-wall.csv", "id")
    stock = table("records/stock.csv", "stock_id")
    cuts = table("records/cuts.csv", "id")
    require(rev == "K05", "Review the revision-specific checks when advancing from K05")
    rails = table("records/rails.csv", "id")
    heights = table("records/heights.csv", "layer")
    windows = table("records/windows.csv", "wall")
    nesting = table("records/nesting.csv", "slot")
    for ledger in (run, stock, cuts, rails, heights, windows, nesting):
        require(all(r["revision"] == rev for r in ledger.values()), "Mixed project revisions")

    layout = (ROOT / "docs/layout.md").read_text(encoding="utf-8")
    levels = check_heights(heights, windows, readme, layout)
    check_nesting(nesting, run, levels)
    figure = ElementTree.parse(ROOT / f"drawings/right-wall-{rev}.svg")
    check_profile(figure, levels)
    groups = {g.attrib["id"]: g.attrib for g in figure.iter() if "data-start" in g.attrib}
    require(list(run) == [f"R{i}" for i in range(9)] and len(groups) ==
            sum("data-start" in g.attrib for g in figure.iter()), "Missing or duplicate bay")
    require(set(run) == set(groups), "Drawing and schedule have different bays")
    last = 0
    for part, row in run.items():
        a, b, w = (int(row[k]) for k in ("start_mm", "end_mm", "width_mm"))
        require(a == last and b - a == w and w > 0, f"Gap, overlap or width error at {part}")
        require(groups[part]["data-start"] == str(a) and groups[part]["data-end"] == str(b),
                f"Drawing and schedule differ at {part}")
        line = next((t for t in layout.splitlines() if t.startswith(f"| {part} |")), "")
        require(f"| {a:,} | {b:,} | {w:,} |" in line, f"Layout text differs at {part}")
        last = b
    require(last == 3380, "Room length mismatch")
    for key, width in [("R2", 600), ("R6", 300)]:
        require(run[key]["kind"] == "clear" and int(run[key]["width_mm"]) == width,
                f"Appliance opening changed at {key}")
    require((int(run["R4"]["start_mm"]) + int(run["R4"]["end_mm"])) / 2 == 1861,
            "Hob centre mismatch")
    require(int(run["R5"]["end_mm"]) - (11 + 2600) == 50, "Check the assumed timber joint")
    require(int(run["R3"]["width_mm"]) == 19 + 31, "Divider allowance mismatch")

    assigned = {}
    for part, row in cuts.items():
        source = row["source_id"]
        if source == "UNKNOWN":
            require(row["state"] in {"hold", "pending", "reported-cut", "assembled", "in-progress"},
                    f"{part} needs an identified source")
            continue
        require(source in stock, f"Unknown stock ID {source}")
        require(source not in assigned, f"{source} used twice. Create a distinct remnant record")
        require(stock[source]["stock_state"] not in
                {"historical", "discarded", "held-group", "unverified", "hold", "part-used", "returned"},
                f"Source {source} is unavailable")
        assigned[source] = part
    require(assigned == {"SHORT-1": "S1", "SHORT-2": "S2"}, "Recheck the measured stock assignments")
    for item in assigned:
        require(stock[item]["stock_state"] == cuts[assigned[item]]["state"] == "cut-unmeasured"
                and "600 deep" in stock[item]["last_report"], f"Check sink candidate {item}")
    for item, state in {"AKKIT-402": "hold", "OLD-BIG": "hold", "RAIL-LOT": "part-used",
                        "BOARD-30": "returned", "BOARD-50": "purchased", "UPPER-LOT": "held-group",
                        "HOB-REM": "unverified", "CORNER-REM": "unverified"}.items():
        require(stock[item]["stock_state"] == state, f"Check stock state of {item}")
    require("2 long boards" in stock["BOARD-50"]["last_report"] and
            "2600 x 600 x 50" in stock["BOARD-50"]["last_report"], "Check new backing stock")
    states = {"assembled": ("COR",), "reported-cut": ("SLOT", "HOB", "FLAT"),
              "in-progress": ("RAILS",), "hold": ("SINK", "END", "SPACER", "FINISH"),
              "pending": ("STORAGE", "FRIDGE")}
    for state, keys in states.items():
        for key in keys:
            require(cuts[key]["state"] == state, f"Check cut state of {key}")
    require("1073-1074" in cuts["COR"]["notes"] and
            all("1073-1074" in rails[k]["check"] for k in ("COR-F", "COR-R")),
            "Retain the approximate measured bottom and separate planned sizes")
    require(len(rails) == int(cuts["RAILS"]["qty"]) == 8, "Missing a brace position")
    rail_states = {"COR-F": "fixed", "COR-R": "planned-rear",
                   "HOB-F": "check-blank", "HOB-R": "check-blank"}
    rail_doc = (ROOT / "docs/rails.md").read_text(encoding="utf-8")
    joinery = (ROOT / "docs/joinery.md").read_text(encoding="utf-8")
    for code, width in [("COR", 1111), ("SLOT", int(run["R1"]["width_mm"])),
                        ("HOB", int(run["R4"]["width_mm"])), ("FLAT", int(run["R5"]["width_mm"]))]:
        clear = width - 2 * 19
        require(f"| {width:,} | {clear:,} | {width:,} | {clear:,} |" in joinery,
                f"Check A and B widths for {code}")
        pair = []
        for pos in ("F", "R"):
            key = f"{code}-{pos}"
            row = rails.get(key)
            require(row and row["qty"] == "1" and row["state"] == rail_states.get(key, "trial")
                    and row["source_id"] == "UNKNOWN" and row["stock_group"] == "RAIL-LOT",
                    f"Check status of {key}")
            require(int(row["box_example_mm"]) == width
                    and row["thickness_mm"] == "19"
                    and int(row["inside_example_mm"]) == clear
                    and row["orientation"] == ("on edge" if code == "HOB" else "flat")
                    and row["strip_mm"] == ("120" if key == "COR-R" else "70"),
                    f"Check geometry of {key}")
            span = "≈1,073–1,074" if code == "COR" else str(clear)
            pair.append(f"{span} × {row['strip_mm']} × 19")
        require(" | ".join(pair) in rail_doc, f"Brace summary differs at {code}")
    for width in (800, 762):
        require(f"| {width} × 600 | 748 × 579 | {width} × {748 + 19} | "
                f"{width - 2 * 19} | {100 + 748 + 19} |" in joinery, "Check saved sink options")

    manifest = table("archive/manifest.csv", "id")
    index = (ROOT / "archive/README.md").read_text(encoding="utf-8")
    require(len({r["sha256"] for r in manifest.values()}) == len(manifest), "Duplicate archive bytes")
    archived = set()
    for doc, row in manifest.items():
        path = ROOT / row["path"]
        require(path.is_file() and path.name.startswith(doc + "-"), f"Missing archive file {doc}")
        require(f"({path.relative_to(ROOT / 'archive').as_posix()})" in index, f"Missing index link {doc}")
        data = path.read_bytes()
        require(hashlib.sha256(data).hexdigest() == row["sha256"] and len(data) == int(row["bytes"]),
                f"Archive changed for {doc}")
        archived.add(path)
    require(archived == {p for p in (ROOT / "archive").glob("*/*") if p.is_file()},
            "Unlisted archive file")

    print_index = (ROOT / "print/README.md").read_text(encoding="utf-8")
    sheets = re.findall(r"\]\(([^)]+\.pdf)\)", print_index)
    require(len(set(sheets)) == len(sheets) == 6 and rev in print_index, "Check current print index")
    for name in sheets:
        path = ROOT / "print" / name
        require(path.is_file() and path.read_bytes().startswith(b"%PDF-"), f"Missing PDF {name}")

    for path in ROOT.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if link.startswith(("https://", "http://")):
                continue
            name, _, fragment = unquote(link).partition("#")
            target = (path.parent / name).resolve() if name else path
            require(ROOT in target.parents and target.is_file(), f"{path.name} has broken link {link}")
            if fragment:
                headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                require(fragment in [h.lower().replace(" ", "-") for h in headings],
                        f"Unknown section {link}")
    print(f"{rev} OK | {len(run)} contiguous bays, {last} mm | {len(stock)} stock records | "
          f"{len(cuts)} cut entries | {len(manifest)} archived documents | local links checked")
    print(f"{len(rails)} braces | {levels['Porcelain']} mm nominal top | both windows checked | "
          f"{len(nesting)} yield scenarios | {len(sheets)} print sheets")
    print("Record consistency only. No physical fit, load, or cut approval.")


if __name__ == "__main__":
    check()
