#!/usr/bin/env python3
"""Validate the skill folder before a release.

Checks:
  * SKILL.md has YAML frontmatter with a kebab-case name (max 64 chars) and a description of at
    most 1024 characters without angle brackets; only known frontmatter keys are used
  * exactly one SKILL.md in the skill folder
  * every references/, templates/ and scripts/ path mentioned in the skill's Markdown exists
  * Python scripts compile
  * no obvious personal data slipped into the published files (emails, phone numbers)

Usage:  python3 tools/validate_skill.py [skills/job-search-autopilot]
Needs PyYAML (pip install pyyaml).
"""

from __future__ import annotations

import py_compile
import re
import sys
from pathlib import Path

import yaml

ALLOWED_KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
PATH_RE = re.compile(r"`((?:references|templates|scripts)/[A-Za-z0-9_.\-/]+)`")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"\+\d{1,3}[\s-]?\d{4,5}[\s-]?\d{5,6}")
ALLOWED_EMAIL_DOMAINS = {"example.com", "anthropic.com"}


def fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def main(argv: list[str]) -> int:
    root = Path(argv[1] if len(argv) > 1 else "skills/job-search-autopilot").resolve()
    errors: list[str] = []

    skill_md = root / "SKILL.md"
    if not skill_md.exists():
        print(f"FAIL: {skill_md} not found")
        return 1

    found = [p for p in root.rglob("SKILL.md") if "evals" not in p.relative_to(root).parts[:1]]
    if len(found) != 1:
        fail(errors, f"expected exactly one SKILL.md, found {len(found)}")

    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        fail(errors, "SKILL.md has no YAML frontmatter")
    else:
        fm = yaml.safe_load(m.group(1)) or {}
        extra = set(fm) - ALLOWED_KEYS
        if extra:
            fail(errors, f"unknown frontmatter keys: {sorted(extra)}")
        name = str(fm.get("name", ""))
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
            fail(errors, f"name {name!r} must be kebab-case, at most 64 characters")
        if name != root.name:
            fail(errors, f"name {name!r} should match the folder name {root.name!r}")
        desc = str(fm.get("description", "")).strip()
        if not desc:
            fail(errors, "description is missing")
        if len(desc) > 1024:
            fail(errors, f"description is {len(desc)} characters; the limit is 1024")
        if "<" in desc or ">" in desc:
            fail(errors, "description must not contain angle brackets")
        body_lines = text[m.end():].count("\n")
        if body_lines > 500:
            fail(errors, f"SKILL.md body is {body_lines} lines; keep it under 500")

    for md in root.rglob("*.md"):
        for ref in PATH_RE.findall(md.read_text(encoding="utf-8")):
            if not (root / ref).exists():
                fail(errors, f"{md.relative_to(root)} mentions {ref}, which does not exist")

    for py in root.rglob("*.py"):
        try:
            py_compile.compile(str(py), doraise=True)
        except py_compile.PyCompileError as exc:
            fail(errors, f"{py.relative_to(root)} does not compile: {exc.msg}")

    for f in root.rglob("*"):
        if not f.is_file() or f.suffix not in {".md", ".py", ".js", ".csv", ".json"}:
            continue
        content = f.read_text(encoding="utf-8", errors="ignore")
        for email in EMAIL_RE.findall(content):
            domain = email.split("@", 1)[1].lower()
            if domain not in ALLOWED_EMAIL_DOMAINS and not domain.endswith(".example"):
                fail(errors, f"{f.relative_to(root)} contains an email address: {email}")
        for phone in PHONE_RE.findall(content):
            fail(errors, f"{f.relative_to(root)} contains what looks like a phone number: {phone}")

    if errors:
        print("FAIL")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"OK: {root.name} is valid")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
