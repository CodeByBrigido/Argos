#!/usr/bin/env python3
"""Keep the Argos agent files consistent and the repo free of personal data.

    python scripts/check_protocol.py          # check only (used by CI)
    python scripts/check_protocol.py --fix    # rewrite every protocol block from agents/_PROTOCOL.md

Checks
  1. Every agents/NN-*.md has a PROTOCOL block identical to agents/_PROTOCOL.md.
  2. The roster has at most MAX_AGENTS agents, numbered without gaps.
  3. Every agent file has the required headings.
  4. No e-mail addresses (except noreply / example.*) and no local absolute paths.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AGENTS = ROOT / "agents"
START, END = "<!-- PROTOCOL:START -->", "<!-- PROTOCOL:END -->"
MAX_AGENTS = 12
REQUIRED = ["## Description", "## Responsibilities", "## Skills", "## Method", "## Checklist",
            "## Severity calibration", "## Outputs", "### Done when", "## Hard rules"]
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
EMAIL_OK = ("noreply", "example.")
LOCAL_PATH = re.compile(r"(/Users/|/home/(?!claude)|[A-Za-z]:\\Users\\)")


def protocol_block() -> str:
    body = (AGENTS / "_PROTOCOL.md").read_text(encoding="utf-8").strip()
    return f"{START}\n{body}\n{END}"


def split(text: str):
    a, b = text.find(START), text.find(END)
    if a == -1 or b == -1 or b < a:
        return None
    return text[:a], text[a:b + len(END)], text[b + len(END):]


def main() -> int:
    fix = "--fix" in sys.argv
    errors = []
    block = protocol_block()
    files = sorted(p for p in AGENTS.glob("[0-9][0-9]-*.md"))

    if len(files) > MAX_AGENTS:
        errors.append(f"roster has {len(files)} agents; the cap is {MAX_AGENTS}")
    numbers = [int(p.name[:2]) for p in files]
    if numbers != list(range(1, len(files) + 1)):
        errors.append(f"agent numbers must run 01..{len(files):02d} without gaps; found {numbers}")

    for path in files:
        text = path.read_text(encoding="utf-8")
        parts = split(text)
        if parts is None:
            errors.append(f"{path.name}: missing PROTOCOL markers")
            continue
        before, current, after = parts
        if current != block:
            if fix:
                path.write_text(before + block + after, encoding="utf-8")
                print(f"fixed  {path.name}")
            else:
                errors.append(f"{path.name}: protocol block is out of date (run with --fix)")
        for heading in REQUIRED:
            if heading not in before:
                errors.append(f"{path.name}: missing heading '{heading}'")

    for path in ROOT.rglob("*"):
        if (not path.is_file() or ".git" in path.parts
                or path.suffix not in {".md", ".yml", ".yaml", ".py", ".svg", ".txt"}):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for m in EMAIL.finditer(text):
            if not any(ok in m.group(0).lower() for ok in EMAIL_OK):
                errors.append(f"{path.relative_to(ROOT)}: e-mail address '{m.group(0)}'")
        if path.name != "check_protocol.py" and LOCAL_PATH.search(text):
            errors.append(f"{path.relative_to(ROOT)}: local absolute path")

    if errors:
        print("\n".join(f"error  {e}" for e in errors))
        return 1
    print(f"ok     {len(files)} agents, protocol in sync, no personal data found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
