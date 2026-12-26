"""Offline checks for the handoff. No external packages or network required."""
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


def check():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    rev = re.search(r"\*\*(K\d+)\s", readme).group(1)
    run = table("records/right-wall.csv", "id")
    stock = table("records/stock.csv", "stock_id")
    cuts = table("records/cuts.csv", "id")
    for ledger in (run, stock, cuts):
        require(all(r["revision"] == rev for r in ledger.values()), "Mixed project revisions")

    layout = (ROOT / "docs/layout.md").read_text(encoding="utf-8")
    figure = ElementTree.parse(ROOT / f"drawings/right-wall-{rev}.svg")
    groups = {g.attrib["id"]: g.attrib for g in figure.iter() if "data-start" in g.attrib}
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
            require(row["state"] in {"hold", "pending", "reported-cut"},
                    f"{part} needs an identified source")
            continue
        require(source in stock, f"Unknown stock ID {source}")
        require(source not in assigned, f"{source} used twice. Create a distinct remnant record")
        require(stock[source]["stock_state"] not in
                {"historical", "discarded", "held-group", "unverified", "hold"},
                f"Source {source} is unavailable")
        assigned[source] = part
    if rev == "K01":
        require(cuts["SINK"]["state"] == "hold" and stock["OLD-BIG"]["stock_state"] == "hold",
                "K01 has no verified sink set or unclaimed large base")
        require(all(cuts[k]["state"] == "cut-unmeasured" for k in ("S1", "S2")),
                "Use a new revision to record measured sink sides")

    if rev in {"K03", "K04"}:
        require(stock["AKKIT-402"]["stock_state"] == "hold" and cuts["FINISH"]["state"] == "hold",
                "Check worktop adhesive hold")
    if rev in {"K02", "K03", "K04"}:
        rails = table("records/rails.csv", "id")
        require(stock["OLD-BIG"]["stock_state"] == "hold" and
                cuts["SINK"]["state"] == cuts["END"]["state"] == "hold",
                "Revisit the long board and deferred units in a new revision")
        require(all("600 deep" in stock[k]["last_report"] for k in ("SHORT-1", "SHORT-2")),
                "Keep the last reported panel depths")
        if rev == "K04":
            require("1073-1074" in cuts["COR"]["notes"] and
                    all("1073-1074" in rails[k]["check"] for k in ("COR-F", "COR-R")),
                    "Retain the approximate measured bottom and separate planned sizes")
        require(len(rails) == int(cuts["RAILS"]["qty"]) == 8, "Missing a trial brace")
        for code, width in [("COR", 1111), ("SLOT", int(run["R1"]["width_mm"])),
                            ("HOB", int(run["R4"]["width_mm"])), ("FLAT", int(run["R5"]["width_mm"]))]:
            for pos in ("F", "R"):
                key = f"{code}-{pos}"
                row = rails.get(key)
                require(row and row["revision"] == rev and row["qty"] == "1"
                        and row["state"] == "trial" and row["source_id"] == "UNKNOWN"
                        and row["stock_group"] == "RAIL-LOT" and row["stock_group"] in stock,
                        f"Check trial status of {key}")
                require(int(row["box_example_mm"]) == width
                        and row["thickness_mm"] == "19"
                        and int(row["inside_example_mm"]) == width - 2 * 19
                        and row["orientation"] == ("on edge" if code == "HOB" else "flat")
                        and row["strip_mm"] == ("120" if key == "COR-F" else "70"),
                        f"Check trial geometry of {key}")
        joinery = (ROOT / "docs/joinery.md").read_text(encoding="utf-8")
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
    print("Record consistency only. No physical fit, load, or cut approval.")


if __name__ == "__main__":
    check()
