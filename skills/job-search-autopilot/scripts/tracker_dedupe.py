#!/usr/bin/env python3
"""Read a job-tracker export and check new openings against it.

The tracker is read from either:
  * the JSON a Google Sheets "get values" call returns ({"range": ..., "values": [[...], ...]}),
    saved to a file, or
  * a CSV export with a header row.

Commands
  stats   Row counts by status, category and recent dates, plus the last few rows.
  check   Is this company + role already in the tracker?

Examples
  python3 -I tracker_dedupe.py stats --sheet saved.json
  python3 -I tracker_dedupe.py check --sheet saved.json --company "Acme Studios" --role "Content Lead"
  python3 -I tracker_dedupe.py check --sheet saved.json --candidates candidates.json --json

A candidates file is a JSON list of {"company": ..., "role": ...} objects (extra keys are kept
and echoed back), or a CSV with "company" and "role" columns.

Verdicts
  duplicate     same company and (nearly) the same role: do not apply again
  similar       same company, related role (often another grade of the same job): treat as a
                duplicate unless the postings are clearly different jobs
  same-company  same company, different role: fine to proceed, but worth a glance
  new           not in the tracker

Actions (from the status of the duplicate and similar rows)
  skip    one of them is Applied, Declined or has an unknown status
  resume  one is In progress: read its Notes and finish the missing step
  retry   all are Not applied: try again if what blocked it has changed
  apply   nothing similar in the tracker

Row numbers are 1-based sheet rows (the header is row 1), so they match what you see in the sheet.
Only the Python standard library is used.
"""

from __future__ import annotations

import argparse
import collections
import csv
import json
import re
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

LEGAL_WORDS = {
    "pvt", "private", "ltd", "limited", "llc", "llp", "inc", "incorporated", "corp",
    "corporation", "co", "company", "plc", "gmbh", "ag", "sa", "bv", "fzco", "fze", "fz",
    "fzllc", "pte", "pty", "the", "group", "com", "io",
}
ROLE_STOPWORDS = {"and", "of", "the", "for", "a", "an", "to", "in", "at", "with", "amp"}
SENIORITY = {"senior", "junior", "associate", "assistant", "deputy", "principal", "lead", "head",
             "chief", "executive", "group", "staff", "i", "ii", "iii"}
NON_WORD_RE = re.compile(r"[\W_]+")  # keeps letters and digits of every alphabet
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HYPERLINK_RE = re.compile(r'^=HYPERLINK\(\s*"[^"]*"\s*[,;]\s*"(?P<label>[^"]*)"\s*\)\s*$', re.I)


# ---------------------------------------------------------------- loading

def load_rows(path: Path) -> list[list[str]]:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".csv":
        return [row for row in csv.reader(text.splitlines())]
    data = json.loads(text)
    if isinstance(data, dict) and "values" in data:
        return data["values"]
    if isinstance(data, list):
        return data
    raise SystemExit(f"{path}: expected Sheets get-values JSON, a JSON list of rows, or a CSV")


def find_col(header: list[str], names: tuple[str, ...], default: int | None) -> int | None:
    lowered = [h.strip().lower() for h in header]
    for name in names:
        if name in lowered:
            return lowered.index(name)
    return default


def cell(row: list[str], idx: int | None) -> str:
    if idx is None or idx >= len(row):
        return ""
    value = str(row[idx])
    m = HYPERLINK_RE.match(value)
    return m.group("label") if m else value


# ---------------------------------------------------------------- normalising

# Placeholder employers: two "Confidential (via X)" rows are not the same company.
PLACEHOLDER_RE = re.compile(r"\b(confidential|undisclosed|stealth|anonymous|recruiter|recruitment agency)\b", re.I)
CLIENT_RE = re.compile(r"\bclient\b\s*[:\-]\s*([^)\]]+)", re.I)


def client_name(name: str) -> str:
    """The named client in "Recruiter (client: X)", or "" when there is none."""
    m = CLIENT_RE.search(name)
    if not m or PLACEHOLDER_RE.search(m.group(1)):
        return ""
    return norm_company(m.group(1))


def same_employer(a: str, b: str) -> bool:
    """Compare two raw company cells, allowing for hidden employers and recruiters' clients."""
    ca, cb = client_name(a), client_name(b)
    if ca and cb and not same_company(ca, cb):
        return False
    bare_a, bare_b = (re.sub(r"\(.*?\)|\[.*?\]", " ", x) for x in (a, b))
    if PLACEHOLDER_RE.search(bare_a) or PLACEHOLDER_RE.search(bare_b):
        full_a, full_b = (NON_WORD_RE.sub(" ", fold(x)).strip() for x in (a, b))
        return full_a == full_b
    return same_company(norm_company(a), norm_company(b))


def action_for(statuses: list[str]) -> str:
    """What to do about an opening, given the statuses of its duplicate and similar rows."""
    if not statuses:
        return "apply"
    known = {s.strip().lower() for s in statuses}
    if known - {"in progress", "not applied"}:
        return "skip"
    return "resume" if "in progress" in known else "retry"


def fold(text: str) -> str:
    """Lower-case and unify look-alike characters, in any alphabet."""
    return unicodedata.normalize("NFKC", text).casefold()


def norm_company(name: str) -> str:
    name = fold(name)
    name = re.sub(r"\(.*?\)|\[.*?\]", " ", name)  # bracketed notes: "(client confidential)"
    name = NON_WORD_RE.sub(" ", name)
    words = [w for w in name.split() if w not in LEGAL_WORDS]
    return " ".join(words) or name.strip()


def norm_role(title: str) -> str:
    title = fold(title).replace("&", " and ")
    title = re.sub(r"\bsr\b\.?", "senior", title)
    title = re.sub(r"\bjr\b\.?", "junior", title)
    title = re.sub(r"\bmgr\b", "manager", title)
    title = NON_WORD_RE.sub(" ", title)
    return " ".join(w for w in title.split() if w not in ROLE_STOPWORDS)


def ratio(a: str, b: str) -> float:
    return SequenceMatcher(None, a, b).ratio() if a and b else 0.0


def jaccard(a: str, b: str) -> float:
    sa, sb = set(a.split()), set(b.split())
    return len(sa & sb) / len(sa | sb) if sa and sb else 0.0


def same_company(a: str, b: str) -> bool:
    if not a or not b:
        return False
    if a == b:
        return True
    shorter, longer = sorted((a, b), key=len)
    if len(shorter) >= 4 and re.search(rf"\b{re.escape(shorter)}\b", longer):
        return True
    return ratio(a, b) >= 0.9


def role_verdict(a: str, b: str) -> str | None:
    if not a or not b:
        return None
    r, j = ratio(a, b), jaccard(a, b)
    if a == b or r >= 0.9 or j >= 0.8:
        return "duplicate"
    if r >= 0.75 or j >= 0.5:
        return "similar"
    # Same job at another grade ("Senior X" vs "X"), or one title nested in the other
    # ("Creative Strategist" vs "Creative Strategist / Creative Strategy Manager").
    core_a = set(a.split()) - SENIORITY
    core_b = set(b.split()) - SENIORITY
    small, big = sorted((core_a, core_b), key=len)
    if len(small) >= 2 and small <= big:
        return "similar"
    return None


# ---------------------------------------------------------------- commands

class Tracker:
    def __init__(self, rows: list[list[str]]):
        if not rows:
            raise SystemExit("The tracker is empty.")
        self.header = rows[0]
        self.rows = rows[1:]
        h = self.header
        self.c_company = find_col(h, ("company", "employer", "organisation", "organization"), 0)
        self.c_role = find_col(h, ("role", "job title", "title", "position"), 1)
        self.c_category = find_col(h, ("category", "type"), None)
        self.c_status = find_col(h, ("status",), None)
        self.c_date = find_col(h, ("applied on", "date", "applied"), None)
        self.c_platform = find_col(h, ("platform", "source"), None)
        self.index = [
            (i + 2, norm_role(cell(r, self.c_role)), r)
            for i, r in enumerate(self.rows)
            if cell(r, self.c_company).strip() or cell(r, self.c_role).strip()
        ]

    def describe(self, sheet_row: int, row: list[str]) -> dict:
        return {
            "row": sheet_row,
            "company": cell(row, self.c_company),
            "role": cell(row, self.c_role),
            "status": cell(row, self.c_status),
            "applied_on": cell(row, self.c_date),
            "platform": cell(row, self.c_platform),
        }

    def check(self, company: str, role: str) -> dict:
        nr = norm_role(role)
        rank = {"duplicate": 3, "similar": 2, "same-company": 1}
        matches = []
        for sheet_row, rr, raw in self.index:
            if not same_employer(company, cell(raw, self.c_company)):
                continue
            kind = role_verdict(nr, rr) or "same-company"
            matches.append((rank[kind], kind, self.describe(sheet_row, raw)))
        matches.sort(key=lambda m: (-m[0], m[2]["row"]))
        verdict = matches[0][1] if matches else "new"
        return {
            "company": company,
            "role": role,
            "verdict": verdict,
            "action": action_for([m[2]["status"] for m in matches if m[0] >= 2]),
            "matches": [dict(m[2], match=m[1]) for m in matches[:8]],
        }

    def stats(self, recent: int) -> dict:
        statuses = collections.Counter(cell(r, self.c_status) or "(blank)" for r in self.rows)
        categories = collections.Counter(cell(r, self.c_category) or "(blank)" for r in self.rows)
        raw_dates = [cell(r, self.c_date).strip() for r in self.rows if cell(r, self.c_date).strip()]
        dates = collections.Counter(d for d in raw_dates if ISO_DATE_RE.match(d))
        latest = sorted(dates.items(), key=lambda kv: kv[0], reverse=True)[:7]
        non_iso = len(raw_dates) - sum(dates.values())
        return {
            "header": self.header,
            "data_rows": len(self.rows),
            "last_sheet_row": len(self.rows) + 1,
            "by_status": dict(statuses.most_common()),
            "by_category": dict(categories.most_common()),
            "rows_per_recent_date": dict(latest),
            "rows_with_non_iso_date": non_iso,
            "last_rows": [self.describe(len(self.rows) + 1 - k, self.rows[-1 - k])
                          for k in range(min(recent, len(self.rows)))][::-1],
        }


def load_candidates(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".csv":
        reader = csv.DictReader(text.splitlines())
        items = [{(k or "").strip().lower(): v for k, v in row.items()} for row in reader]
    else:
        items = json.loads(text)
    if not isinstance(items, list):
        raise SystemExit("A candidates file must be a JSON list or a CSV.")
    for item in items:
        if "company" not in item or "role" not in item:
            raise SystemExit(f"Each candidate needs 'company' and 'role': {item}")
    return items


def print_text_check(results: list[dict]) -> None:
    for res in results:
        print(f"[{res['verdict'].upper()} -> {res['action']}] {res['company']} | {res['role']}")
        for m in res["matches"]:
            print(f"    row {m['row']} ({m['match']}): {m['company']} | {m['role']} | "
                  f"{m['status']} | {m['applied_on']}")
    counts = collections.Counter(r["verdict"] for r in results)
    print("Summary: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    p_stats = sub.add_parser("stats", help="summarise the tracker")
    p_stats.add_argument("--sheet", required=True, type=Path)
    p_stats.add_argument("--recent", type=int, default=5, help="how many last rows to show")
    p_stats.add_argument("--json", action="store_true")

    p_check = sub.add_parser("check", help="check openings against the tracker")
    p_check.add_argument("--sheet", required=True, type=Path)
    p_check.add_argument("--company")
    p_check.add_argument("--role")
    p_check.add_argument("--candidates", type=Path)
    p_check.add_argument("--json", action="store_true")

    args = parser.parse_args(argv)
    tracker = Tracker(load_rows(args.sheet))

    if args.command == "stats":
        result = tracker.stats(args.recent)
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print(f"Header: {result['header']}")
            print(f"Data rows: {result['data_rows']} (last sheet row {result['last_sheet_row']})")
            print(f"By status: {result['by_status']}")
            print(f"By category: {result['by_category']}")
            print(f"Rows per recent date: {result['rows_per_recent_date']}")
            if result["rows_with_non_iso_date"]:
                print(f"Rows whose date is not YYYY-MM-DD: {result['rows_with_non_iso_date']}")
            print("Last rows:")
            for r in result["last_rows"]:
                print(f"    row {r['row']}: {r['company']} | {r['role']} | {r['status']} | {r['applied_on']}")
        return 0

    if args.candidates:
        candidates = load_candidates(args.candidates)
    elif args.company and args.role:
        candidates = [{"company": args.company, "role": args.role}]
    else:
        parser.error("check needs --company and --role, or --candidates")

    results = []
    for cand in candidates:
        res = tracker.check(str(cand["company"]), str(cand["role"]))
        extras = {k: v for k, v in cand.items() if k not in ("company", "role")}
        if extras:
            res["input"] = extras
        results.append(res)

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        print_text_check(results)
    return 0


if __name__ == "__main__":
    sys.exit(main())
