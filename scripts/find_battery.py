#!/usr/bin/env python3
"""Filter and rank 3.7V LiPo pouch batteries by enclosure dimensions, capacity, and certifications.

Examples:
  python3 scripts/find_battery.py --max-t 5.5 --max-w 35 --max-l 55 --min-mah 900
  python3 scripts/find_battery.py --max-t 6.0 --max-w 35 --max-l 55 --swelling-pct 10 --certified
  python3 scripts/find_battery.py --step-only --format markdown
  python3 scripts/find_battery.py --model 502030 --format json
"""

import argparse
import csv
import json
import os
import sys

DATA_CSV = os.path.normpath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "lipo-cells.csv")
)


def load_cells(csv_path: str):
    """Load battery cell rows from lipo-cells.csv."""
    with open(csv_path, "r", encoding="utf-8", newline="") as f:
        rows = []
        for raw in csv.DictReader(f):
            t = float(raw["thickness_mm"])
            w = float(raw["width_mm"])
            l = float(raw["length_mm"])
            rows.append(
                {
                    "model": raw["model"],
                    "voltage_v": float(raw["voltage_v"]),
                    "capacity_mah": int(raw["capacity_mah"]),
                    "energy_wh": float(raw["energy_wh"]),
                    "thickness_mm": t,
                    "width_mm": w,
                    "length_mm": l,
                    "volume_cm3": round((t * w * l) / 1000.0, 2),
                    "certified": raw["certified"].lower() == "true",
                    "safety_standards": raw["safety_standards"],
                    "step_file": raw["step_file"],
                    "product_url": raw["product_url"],
                }
            )
    return rows


def filter_cells(rows, args):
    """Apply dimensional, swelling, capacity, certification, and model filters."""
    eff_max_t = args.max_t
    if eff_max_t is not None:
        eff_max_t = eff_max_t - args.clearance
        if args.swelling_pct > 0:
            eff_max_t = eff_max_t / (1.0 + args.swelling_pct / 100.0)

    out = []
    for r in rows:
        if eff_max_t is not None and r["thickness_mm"] > eff_max_t + 1e-9:
            continue
        if args.min_t is not None and r["thickness_mm"] < args.min_t - 1e-9:
            continue
        if args.max_w is not None and r["width_mm"] > args.max_w + 1e-9:
            continue
        if args.min_w is not None and r["width_mm"] < args.min_w - 1e-9:
            continue
        if args.max_l is not None and r["length_mm"] > args.max_l + 1e-9:
            continue
        if args.min_l is not None and r["length_mm"] < args.min_l - 1e-9:
            continue
        if args.min_mah is not None and r["capacity_mah"] < args.min_mah:
            continue
        if args.max_mah is not None and r["capacity_mah"] > args.max_mah:
            continue
        if args.certified and not r["certified"]:
            continue
        if args.step_only and not r["step_file"]:
            continue
        if args.model and not r["model"].startswith(args.model.strip()):
            continue
        out.append(r)

    key_map = {
        "capacity": lambda x: (-x["capacity_mah"], x["volume_cm3"], x["model"]),
        "energy": lambda x: (-x["energy_wh"], x["volume_cm3"], x["model"]),
        "thickness": lambda x: (x["thickness_mm"], -x["capacity_mah"], x["model"]),
        "volume": lambda x: (x["volume_cm3"], -x["capacity_mah"], x["model"]),
    }
    out.sort(key=key_map[args.sort])
    return out[: args.limit] if args.limit > 0 else out


def format_table(rows):
    if not rows:
        return "No matching cells found."
    headers = ["Model", "mAh", "Wh", "Size (T x W x L mm)", "Cert", "STEP", "Product URL"]
    table_rows = []
    for r in rows:
        size = f"{r['thickness_mm']:g} x {r['width_mm']:g} x {r['length_mm']:g}"
        cert = "Yes" if r["certified"] else "-"
        step = "Yes" if r["step_file"] else "-"
        table_rows.append(
            [r["model"], str(r["capacity_mah"]), f"{r['energy_wh']:.2f}", size, cert, step, r["product_url"]]
        )

    widths = [max(len(h), *(len(row[i]) for row in table_rows)) for i, h in enumerate(headers)]
    lines = [
        "  ".join(h.ljust(widths[i]) for i, h in enumerate(headers)),
        "  ".join("-" * widths[i] for i in range(len(headers))),
    ]
    for row in table_rows:
        lines.append("  ".join(row[i].ljust(widths[i]) for i in range(len(headers))))
    return "\n".join(lines)


def format_markdown(rows):
    if not rows:
        return "No matching cells found."
    lines = [
        "| Model | Capacity | Energy | Dimensions (T x W x L mm) | Certified | STEP | Link |",
        "| --- | ---: | ---: | --- | :---: | :---: | --- |",
    ]
    for r in rows:
        size = f"{r['thickness_mm']:g} x {r['width_mm']:g} x {r['length_mm']:g}"
        cert = "Yes" if r["certified"] else "No"
        step = f"[STEP](../{r['step_file']})" if r["step_file"] else "—"
        lines.append(
            f"| `{r['model']}` | {r['capacity_mah']} mAh | {r['energy_wh']:.2f} Wh | {size} | {cert} | {step} | [Product]({r['product_url']}) |"
        )
    return "\n".join(lines)


def build_parser():
    p = argparse.ArgumentParser(
        description="Search YDL Battery 3.7V LiPo pouch cells by enclosure size, capacity, and certifications.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    p.add_argument("--max-t", type=float, help="Max enclosure thickness in mm")
    p.add_argument("--min-t", type=float, help="Min thickness in mm")
    p.add_argument("--max-w", type=float, help="Max enclosure width in mm")
    p.add_argument("--min-w", type=float, help="Min width in mm")
    p.add_argument("--max-l", type=float, help="Max enclosure length in mm (excluding lead/PCM margin if not added)")
    p.add_argument("--min-l", type=float, help="Min length in mm")
    p.add_argument(
        "--clearance",
        type=float,
        default=0.0,
        help="Fixed thickness clearance in mm subtracted from --max-t (default: 0.0)",
    )
    p.add_argument(
        "--swelling-pct",
        type=float,
        default=0.0,
        help="LiPo thickness swelling allowance percentage, e.g. 10 for 10%% (default: 0.0)",
    )
    p.add_argument("--min-mah", type=int, help="Minimum capacity in mAh")
    p.add_argument("--max-mah", type=int, help="Maximum capacity in mAh")
    p.add_argument("--certified", action="store_true", help="Only show IEC 62133-2 / UL 62133 / UN38.3 indexed models")
    p.add_argument("--step-only", action="store_true", help="Only show models with a bundled STEP file")
    p.add_argument("--model", type=str, help="Filter by model number prefix (e.g. 503450 or 5020)")
    p.add_argument(
        "--sort",
        choices=["capacity", "thickness", "volume", "energy"],
        default="capacity",
        help="Sort order (default: capacity descending)",
    )
    p.add_argument("--limit", type=int, default=20, help="Max rows to output, 0 for unlimited (default: 20)")
    p.add_argument(
        "--format",
        choices=["table", "markdown", "json"],
        default="table",
        help="Output format (default: table)",
    )
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    if not os.path.exists(DATA_CSV):
        print(f"Error: dataset not found at {DATA_CSV}", file=sys.stderr)
        return 1
    rows = load_cells(DATA_CSV)
    matched = filter_cells(rows, args)
    if args.format == "json":
        print(json.dumps(matched, indent=2))
    elif args.format == "markdown":
        print(format_markdown(matched))
    else:
        print(format_table(matched))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
