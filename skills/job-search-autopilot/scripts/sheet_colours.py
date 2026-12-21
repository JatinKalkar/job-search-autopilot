#!/usr/bin/env python3
"""Build Google Sheets batchUpdate requests that colour freshly appended tracker rows.

Give it the updatedRange from the append result and, for each appended row, its Category (and
optionally its Status). It prints {"requests": [...]} ready to pass to spreadsheets.batchUpdate.

Default colours (RGB on a 0-1 scale):
  Government Job, Government Tender  yellow  (1, 0.95, 0.4)
  International                      green   (0.72, 0.88, 0.72)
  National / anything else           no fill (no request is generated, existing look is kept)
  Status "Declined" (any category)   red     (0.96, 0.60, 0.60), overrides the category colour

Examples
  python3 -I sheet_colours.py --sheet-id 123456789 \\
      --updated-range "'Applications'!A606:J609" \\
      --categories "International,National,Government Job,International"

  python3 -I sheet_colours.py --sheet-id 123456789 \\
      --updated-range "'Applications'!A610:J611" --status Declined

  # per-row statuses, for a mixed block
  python3 -I sheet_colours.py --sheet-id 123456789 --updated-range "'Applications'!A612:J613" \\
      --categories "International,National" --statuses "Applied,Declined"

  # your own palette
  python3 -I sheet_colours.py ... --palette palette.json
  where palette.json looks like {"International": [0.8, 0.9, 1.0], "Declined": [1, 0.7, 0.7]}

Row indexes in the requests are 0-based and end-exclusive, as the Sheets API expects; this is
the part that is easy to get wrong by hand. Only the Python standard library is used.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

DEFAULT_PALETTE = {
    "Government Job": (1.0, 0.95, 0.4),
    "Government Tender": (1.0, 0.95, 0.4),
    "International": (0.72, 0.88, 0.72),
    "Declined": (0.96, 0.60, 0.60),  # keyed by status, wins over category
}
RANGE_RE = re.compile(r"(?:^|!)\$?([A-Za-z]+)\$?(\d+)(?::\$?([A-Za-z]+)\$?(\d+))?$")


def col_to_index(col: str) -> int:
    idx = 0
    for ch in col.upper():
        idx = idx * 26 + (ord(ch) - 64)
    return idx - 1


def parse_range(a1: str) -> tuple[int, int, int, int]:
    """Return (start_row, end_row_exclusive, start_col, end_col_exclusive), all 0-based."""
    m = RANGE_RE.search(a1.strip())
    if not m:
        raise SystemExit(f"Can't read the range {a1!r}; expected something like 'Tab'!A606:J610")
    c1, r1, c2, r2 = m.group(1), int(m.group(2)), m.group(3) or m.group(1), int(m.group(4) or m.group(2))
    if r2 < r1:
        r1, r2 = r2, r1
    return r1 - 1, r2, col_to_index(c1), col_to_index(c2) + 1


def split_list(value: str | None) -> list[str]:
    return [v.strip() for v in value.split(",")] if value else []


def load_palette(path: Path | None) -> dict[str, tuple[float, float, float]]:
    palette = dict(DEFAULT_PALETTE)
    if path:
        for key, rgb in json.loads(path.read_text(encoding="utf-8")).items():
            if len(rgb) != 3 or not all(0 <= float(x) <= 1 for x in rgb):
                raise SystemExit(f"Palette colour for {key!r} must be three numbers between 0 and 1")
            palette[key] = tuple(float(x) for x in rgb)
    return palette


def colour_for(category: str, status: str, palette: dict) -> tuple[float, float, float] | None:
    """A palette key matching the row's Status wins (e.g. Declined); otherwise match Category."""
    by_name = {k.strip().lower(): v for k, v in palette.items()}
    if status.strip().lower() in by_name:
        return by_name[status.strip().lower()]
    return by_name.get(category.strip().lower())


def build_requests(sheet_id: int, a1: str, categories: list[str], statuses: list[str],
                   palette: dict) -> list[dict]:
    start_row, end_row, start_col, end_col = parse_range(a1)
    n_rows = end_row - start_row
    given_categories, given_statuses = len(categories), len(statuses)
    if len(categories) == 1 and n_rows > 1:
        categories = categories * n_rows
    if len(statuses) == 1 and n_rows > 1:
        statuses = statuses * n_rows
    if not categories:
        categories = [""] * n_rows
    if not statuses:
        statuses = [""] * n_rows
    if len(categories) != n_rows or len(statuses) != n_rows:
        raise SystemExit(
            f"The range covers {n_rows} rows but got {given_categories} categories and "
            f"{given_statuses} statuses. Give one value per row, or one value for all rows."
        )

    colours = [colour_for(c, s, palette) for c, s in zip(categories, statuses)]

    requests, i = [], 0
    while i < n_rows:  # merge runs of identical colour into one request each
        j = i
        while j + 1 < n_rows and colours[j + 1] == colours[i]:
            j += 1
        if colours[i] is not None:
            red, green, blue = colours[i]
            requests.append({
                "repeatCell": {
                    "range": {
                        "sheetId": sheet_id,
                        "startRowIndex": start_row + i,
                        "endRowIndex": start_row + j + 1,
                        "startColumnIndex": start_col,
                        "endColumnIndex": end_col,
                    },
                    "cell": {"userEnteredFormat": {"backgroundColor": {"red": red, "green": green, "blue": blue}}},
                    "fields": "userEnteredFormat.backgroundColor",
                }
            })
        i = j + 1
    return requests


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--sheet-id", required=True, type=int, help="the tab's numeric sheetId (gid)")
    parser.add_argument("--updated-range", required=True, help="updatedRange from the append result")
    parser.add_argument("--categories", help="comma-separated Category per row, or one for all rows")
    parser.add_argument("--category", help="one Category for all rows")
    parser.add_argument("--statuses", help="comma-separated Status per row")
    parser.add_argument("--status", help="one Status for all rows, e.g. Declined")
    parser.add_argument("--palette", type=Path, help="JSON file overriding colours")
    args = parser.parse_args(argv)

    categories = split_list(args.categories) or split_list(args.category)
    statuses = split_list(args.statuses) or split_list(args.status)
    if not categories and not statuses:
        parser.error("give --categories/--category and/or --statuses/--status")

    requests = build_requests(args.sheet_id, args.updated_range, categories, statuses,
                              load_palette(args.palette))
    print(json.dumps({"requests": requests}, indent=2))
    if not requests:
        print("No coloured rows (all rows use the default no-fill).", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
