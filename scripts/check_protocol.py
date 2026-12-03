#!/usr/bin/env python3
"""Keep the Argos agent files consistent and the repo free of personal data.

    python scripts/check_protocol.py          # check only (used by CI)
    python scripts/check_protocol.py --fix    # rewrite every protocol block and the README roster

Checks
  1. Every agents/NN-*.md has a PROTOCOL block identical to agents/_PROTOCOL.md.
  2. The roster has at most MAX_AGENTS agents, numbered without gaps.
  3. Every agent file has the required headings and a semantic-version `Version` row.
  4. VERSION is a semantic version; CHANGELOG.md has a section for it and lists every agent at its current version.
  5. The README roster table matches the agent files.
  6. templates/PRODUCT.template.md exists.
  7. No e-mail addresses (except noreply / example.*) and no local absolute paths.
  8. The separate Master has an honest runtime gate and is included in installation.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import argos  # noqa: E402  (same folder)

ROOT = Path(__file__).resolve().parent.parent
AGENTS = ROOT / "agents"
MASTER = AGENTS / "_MASTER.md"
START, END = "<!-- PROTOCOL:START -->", "<!-- PROTOCOL:END -->"
ROSTER_START, ROSTER_END = "<!-- ROSTER:START", "<!-- ROSTER:END -->"
MAX_AGENTS = 12
REQUIRED = ["## Description", "## Responsibilities", "## Skills", "## Method", "## Checklist",
            "## Severity calibration", "## Outputs", "### Done when", "## Hard rules"]
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
EMAIL_OK = ("noreply", "example.")
LOCAL_PATH = re.compile(r"(/Users/|/home/(?!claude)|[A-Za-z]:\\Users\\)")
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
AGENT_AT_VERSION = re.compile(r"\b[a-z]+@\d+\.\d+\.\d+\b")  # e.g. hephaestus@1.0.0 is fine; this is not an e-mail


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

    # The Master is a separate orchestrator, not a thirteenth specialist.
    if not MASTER.is_file():
        errors.append("agents/_MASTER.md is missing")
    else:
        master_text = MASTER.read_text(encoding="utf-8").lower()
        for required in ("runtime capability gate", "independently instructed calls",
                         "no more than four calls active", "do not fabricate agent calls",
                         "02–05", "06–09", "two targeted retries", "completion standard"):
            if required not in master_text:
                errors.append(f"agents/_MASTER.md: missing orchestration requirement '{required}'")

    # 1-3: roster, protocol, headings, versions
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

    try:
        agents = argos.read_agents()
    except ValueError as exc:
        errors.append(str(exc))
        agents = []
    if agents:
        if not any(rel == "agents/_MASTER.md" and path == MASTER for rel, path in argos.source_files()):
            errors.append("scripts/argos.py: agents/_MASTER.md is not included in the install bundle")
        block_text = argos.build_block(agents, argos.argos_version(), "2000-01-01")
        if ".argos/agents/_MASTER.md" not in block_text:
            errors.append("scripts/argos.py: managed AGENTS.md block does not point to the Master")

    for a in agents:
        if not a.version or not SEMVER.match(a.version):
            errors.append(f"{a.file}: missing or invalid `Version` row (expected | **Version** | `1.0.0` ... |)")

    # 4: VERSION and CHANGELOG
    version_file = ROOT / "VERSION"
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8") if (ROOT / "CHANGELOG.md").exists() else ""
    if not version_file.exists() or not SEMVER.match(version_file.read_text(encoding="utf-8").strip()):
        errors.append("VERSION is missing or not a semantic version")
    else:
        v = version_file.read_text(encoding="utf-8").strip()
        m = re.search(r"(?m)^## Argos (\d+\.\d+\.\d+)", changelog)
        if not m or m.group(1) != v:
            errors.append(f"CHANGELOG.md: the newest section must be '## Argos {v}' (found {m.group(1) if m else 'none'})")
        else:
            top = changelog[m.start():]
            nxt = re.search(r"(?m)^## Argos ", top[3:])
            section = top[: nxt.start() + 3] if nxt else top
            for a in agents:
                if a.version and not re.search(rf"\|\s*{re.escape(a.name)}\s*\|\s*{re.escape(a.version)}\s*\|", section):
                    errors.append(f"CHANGELOG.md: section Argos {v} must list '{a.name} | {a.version}'")

    # 5: README roster
    readme = ROOT / "README.md"
    if agents and readme.exists():
        text = readme.read_text(encoding="utf-8")
        a_i, b_i = text.find(ROSTER_START), text.find(ROSTER_END)
        if a_i == -1 or b_i == -1:
            errors.append("README.md: roster markers missing")
        else:
            head_end = text.index("-->", a_i) + 3
            expected = text[a_i:head_end] + "\n" + argos.roster_table(agents) + "\n" + ROSTER_END
            current = text[a_i:b_i + len(ROSTER_END)]
            if current != expected:
                if fix:
                    readme.write_text(text[:a_i] + expected + text[b_i + len(ROSTER_END):], encoding="utf-8")
                    print("fixed  README.md roster")
                else:
                    errors.append("README.md: roster table is out of date (run with --fix)")

    # 6: template
    if not (ROOT / "templates" / "PRODUCT.template.md").exists():
        errors.append("templates/PRODUCT.template.md is missing")

    # 7: personal data
    for path in ROOT.rglob("*"):
        if (not path.is_file() or ".git" in path.parts
                or path.suffix not in {".md", ".yml", ".yaml", ".py", ".svg", ".txt", ".json"}):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for m in EMAIL.finditer(text):
            token = m.group(0)
            if AGENT_AT_VERSION.fullmatch(token) or any(ok in token.lower() for ok in EMAIL_OK):
                continue
            errors.append(f"{path.relative_to(ROOT)}: e-mail address '{token}'")
        if path.name != "check_protocol.py" and LOCAL_PATH.search(text):
            errors.append(f"{path.relative_to(ROOT)}: local absolute path")

    if errors:
        print("\n".join(f"error  {e}" for e in errors))
        return 1
    print(f"ok     {len(files)} agents at versions "
          f"{', '.join(sorted({a.version for a in agents}))}; protocol, changelog and roster in sync; no personal data found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
