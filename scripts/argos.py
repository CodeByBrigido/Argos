#!/usr/bin/env python3
"""Install, update and inspect Argos inside a project. Python 3.8+, standard library only.

    python Argos/scripts/argos.py install <project> [--also CLAUDE.md GEMINI.md] [--no-product] [--dry-run]
    python Argos/scripts/argos.py update  <project> [--force] [--dry-run]
    python Argos/scripts/argos.py status  <project>

What `install` does inside <project> (and nothing else):
  .argos/                  copy of the agents, CONTRACT.md, CHANGELOG.md, VERSION, examples/, templates/,
                           plus manifest.json (versions, dates and file hashes)
  AGENTS.md                a managed block that tells any AI where the agents are and how to run them
                           (existing content is kept; extra pointer files via --also)
  .gitignore               one line, audit/private/, so security findings stay out of version control
  PRODUCT.md               a blank template, only if the file does not exist (skip with --no-product)

It never edits product code. `update` never overwrites a file you changed inside .argos/ unless --force.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent
DEST = ".argos"
START = "<!-- ARGOS:START"
END = "<!-- ARGOS:END -->"
GITIGNORE_LINE = "audit/private/"
H1 = re.compile(r"^# (\d\d) · (.+?) — (.+?)\s*$")
VERSION_ROW = re.compile(r"^\| \*\*Version\*\* \| `(\d+\.\d+\.\d+)`")
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")


# ----------------------------------------------------------------------------- reading the source

class Agent:
    def __init__(self, path: Path):
        self.path = path
        self.file = path.name
        lines = path.read_text(encoding="utf-8").splitlines()
        m = H1.match(lines[0]) if lines else None
        if not m:
            raise ValueError(f"{path.name}: first line must look like '# 02 · Function — Name'")
        self.number, self.function, self.name = m.group(1), m.group(2), m.group(3)
        self.version = next((VERSION_ROW.match(x).group(1) for x in lines[:30] if VERSION_ROW.match(x)), None)
        self.summary = next((x[2:].strip() for x in lines[:8] if x.startswith("> ")), "")


def read_agents(root: Path = SRC):
    return [Agent(p) for p in sorted((root / "agents").glob("[0-9][0-9]-*.md"))]


def argos_version(root: Path = SRC) -> str:
    return (root / "VERSION").read_text(encoding="utf-8").strip()


def roster_table(agents) -> str:
    rows = ["| # | Agent | Function | Version | What it catches |", "|:-:|---|---|:-:|---|"]
    for a in agents:
        rows.append(f"| {a.number} | [**{a.name}**](agents/{a.file}) | {a.function} | `{a.version}` | {a.summary} |")
    return "\n".join(rows)


# ----------------------------------------------------------------------------- files and hashes

def norm(path: Path) -> bytes:
    """File bytes with Windows line endings normalised, so a git checkout on Windows is not 'modified'."""
    return path.read_bytes().replace(b"\r\n", b"\n")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def source_files():
    files = [(f"agents/{a.file}", a.path) for a in read_agents()]
    files.append(("agents/_MASTER.md", SRC / "agents" / "_MASTER.md"))
    for name in ("CONTRACT.md", "CHANGELOG.md", "VERSION"):
        files.append((name, SRC / name))
    files += [(f"examples/{p.name}", p) for p in sorted((SRC / "examples").glob("*.md"))]
    files += [(f"templates/{p.name}", p) for p in sorted((SRC / "templates").glob("*.md"))]
    return files


def write_bytes(path: Path, data: bytes):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(data)


def write_text(path: Path, text: str):
    write_bytes(path, text.encode("utf-8"))


def load_manifest(target: Path) -> dict:
    m = target / DEST / "manifest.json"
    if m.exists():
        try:
            return json.loads(m.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return {}
    return {}


# ----------------------------------------------------------------------------- managed blocks

def build_block(agents, version: str, date: str) -> str:
    rows = "\n".join(
        f"| {a.number} | {a.name} | {a.function} | `{a.version}` | `{DEST}/agents/{a.file}` |" for a in agents
    )
    return f"""{START} managed by Argos {version}; anything between these markers is overwritten on update -->
## Argos audit agents

This project can be audited by the Argos agents in `{DEST}/agents/`. Installed: **Argos {version}**, {date}. The version of each agent is in the table below and in `{DEST}/manifest.json`.

**To run one specialist:** read its file in full and follow it exactly. For a coordinated round, use `{DEST}/agents/_MASTER.md`; it is a separate orchestrator, not an extra auditor. It requires real independent-agent calls and stops if the runtime cannot provide them. The target repo is this repository. The rules every specialist follows are in `{DEST}/CONTRACT.md`.

**Rules for every agent**
- Read `PRODUCT.md` (repo root) first. Stop if it is missing or if a required section is empty or only says TODO.
- Write only inside `audit/`. Never edit product source code. Never store credentials, tokens or personal data.
- Master schedule: 01 first; 02–05, then 06–09, then 10, each as independent calls with at most four active; then 11 and 12.
- Put the agent name and version in the report header and in the `Agent` column of `audit/PENDING.md` (`name@version`).

| # | Agent | Function | Version | File |
|:-:|---|---|:-:|---|
{rows}
{END}"""


def upsert_block(path: Path, block: str, dry: bool) -> str:
    if path.exists():
        text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
        a, b = text.find(START), text.find(END)
        if a != -1 and b != -1 and b > a:
            new = text[:a] + block + text[b + len(END):]
            state = "unchanged" if new == text else "updated"
        else:
            new = text.rstrip("\n") + "\n\n" + block + "\n"
            state = "appended"
    else:
        new = f"# Agent instructions\n\n{block}\n"
        state = "created"
    if state != "unchanged" and not dry:
        write_text(path, new)
    return state


def ensure_gitignore(target: Path, dry: bool) -> str:
    path = target / ".gitignore"
    existed = path.exists()
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n") if existed else ""
    if any(line.strip() == GITIGNORE_LINE for line in text.splitlines()):
        return "unchanged"
    addition = f"# Argos: security findings stay out of version control\n{GITIGNORE_LINE}\n"
    new = (text.rstrip("\n") + "\n\n" if text.strip() else "") + addition
    if not dry:
        write_text(path, new)
    return "updated" if existed else "created"


# ----------------------------------------------------------------------------- commands

def check_target(raw: str) -> Path:
    target = Path(raw).expanduser().resolve()
    if not target.is_dir():
        sys.exit(f"error: {target} is not a folder")
    if target == SRC or SRC in target.parents:
        sys.exit("error: the target is inside the Argos repository. Argos never audits or writes to itself; point to your project.")
    return target


def sync(target: Path, mode: str, force: bool, dry: bool, also, no_product: bool):
    dest = target / DEST
    if mode == "install" and dest.exists():
        sys.exit(f"error: {dest} already exists. Run 'update' instead.")
    if mode == "update" and not dest.exists():
        sys.exit(f"error: {dest} does not exist. Run 'install' first.")

    manifest = load_manifest(target)
    old = manifest.get("files", {})
    agents = {a.file: a for a in read_agents()}
    today = datetime.date.today().isoformat()
    new_files, report = {}, []

    for rel, src in source_files():
        data = norm(src)
        h = sha(data)
        meta = {"sha256": h}
        if rel.startswith("agents/"):
            a = agents.get(rel.split("/", 1)[1])
            if a:
                meta.update(name=a.name, version=a.version)
            elif rel != "agents/_MASTER.md":
                raise ValueError(f"unrecognised agent bundle file: {rel}")
        dst = dest / rel
        recorded = old.get(rel, {}).get("sha256")
        if not dst.exists():
            action = "add"
        else:
            cur = sha(norm(dst))
            if cur == h:
                action = "same"
            elif cur != recorded and not force:
                action = "skip"  # changed locally (or unknown history): keep the user's version
            else:
                action = "update"
        if action in ("add", "update"):
            if not dry:
                write_bytes(dst, data)
            new_files[rel] = meta
        elif action == "same":
            new_files[rel] = meta
        else:  # skip: keep the old record so the file stays flagged as modified
            new_files[rel] = old.get(rel, meta)
        report.append((rel, action, old.get(rel, {}).get("version"), meta.get("version")))

    source_rels = {r for r, _ in source_files()}
    for rel, meta in old.items():
        if rel in source_rels:
            continue
        dst = dest / rel
        if dst.exists() and sha(norm(dst)) == meta.get("sha256") or force:
            if dst.exists() and not dry:
                dst.unlink()
            report.append((rel, "remove", meta.get("version"), None))
        else:
            new_files[rel] = meta
            report.append((rel, "keep", meta.get("version"), None))

    version = argos_version()
    manifest = {
        "argos_version": version,
        "installed_at": manifest.get("installed_at", today),
        "updated_at": today,
        "files": dict(sorted(new_files.items())),
    }
    if not dry:
        write_text(dest / "manifest.json", json.dumps(manifest, indent=2) + "\n")

    block = build_block(read_agents(), version, today)
    pointers = {"AGENTS.md": upsert_block(target / "AGENTS.md", block, dry)}
    for name in also or []:
        if Path(name).name != name or not name.endswith(".md"):
            sys.exit(f"error: --also takes plain file names such as CLAUDE.md, not '{name}'")
        pointers[name] = upsert_block(target / name, block, dry)
    gi = ensure_gitignore(target, dry)

    product = "kept"
    if not (target / "PRODUCT.md").exists() and not no_product:
        product = "created from template"
        if not dry:
            write_bytes(target / "PRODUCT.md", norm(SRC / "templates" / "PRODUCT.template.md"))
    elif no_product and not (target / "PRODUCT.md").exists():
        product = "not created (--no-product)"

    print(f"{'DRY RUN: ' if dry else ''}Argos {version} -> {target}")
    print(f"\n{'file':<52} {'action':<8} agent version")
    for rel, action, vold, vnew in report:
        if rel.startswith("agents/") or action in ("skip", "remove", "keep"):
            if action == "skip":
                shown = f"kept {vold or '-'} (available {vnew or '-'})"
            else:
                shown = f"{vold or '-'} -> {vnew or '-'}" if vold != vnew else (vnew or "")
            print(f"{rel:<52} {action:<8} {shown}")
    changed = sum(1 for r in report if r[1] in ("add", "update"))
    print(f"\n{changed} file(s) written, {sum(1 for r in report if r[1] == 'same')} already current, "
          f"{sum(1 for r in report if r[1] == 'skip')} skipped (modified locally; use --force to overwrite).")
    for name, state in pointers.items():
        print(f"{name:<14}{state}")
    print(f".gitignore    {gi} (audit/private/)")
    print(f"PRODUCT.md    {product}")
    if product.startswith("created"):
        print("\nNext: fill in PRODUCT.md. The agents stop while a required section is empty or only says TODO.")


def status(target: Path):
    manifest = load_manifest(target)
    if not manifest:
        sys.exit(f"Argos is not installed in {target}. Run: python {Path(__file__).name} install <project>")
    src_agents = {a.file: a for a in read_agents()}
    files = manifest.get("files", {})
    print(f"Installed: Argos {manifest.get('argos_version')} (installed {manifest.get('installed_at')}, "
          f"last updated {manifest.get('updated_at')})")
    print(f"Available: Argos {argos_version()}\n")
    print(f"{'#':<3} {'agent':<13} {'installed':<10} {'available':<10} state")
    outdated = modified = 0
    for rel, meta in files.items():
        if not rel.startswith("agents/"):
            continue
        file = rel.split("/", 1)[1]
        dst = target / DEST / rel
        if file == "_MASTER.md":
            state = "up to date"
            if not dst.exists():
                state = "MISSING"
            elif sha(norm(dst)) != meta.get("sha256"):
                state = "modified locally"
            print(f"{'—':<3} {'Master':<13} {'—':<10} {'—':<10} {state}")
            continue
        a = src_agents.get(file)
        state = "up to date"
        if not dst.exists():
            state = "MISSING"
        elif sha(norm(dst)) != meta.get("sha256"):
            state, modified = "modified locally", modified + 1
        elif a and sha(norm(a.path)) != meta.get("sha256"):
            state, outdated = "update available", outdated + 1
        print(f"{file[:2]:<3} {meta.get('name', '?'):<13} {meta.get('version', '?'):<10} "
              f"{(a.version if a else '-'):<10} {state}")
    ag = target / "AGENTS.md"
    block = ag.exists() and START in ag.read_text(encoding="utf-8")
    print(f"\nAGENTS.md block: {'present' if block else 'MISSING'}")
    print(f"PRODUCT.md:      {'present' if (target / 'PRODUCT.md').exists() else 'MISSING'}")
    if outdated or modified or manifest.get("argos_version") != argos_version():
        print("\nRun 'update' to bring the installed copy up to date.")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(prog="argos.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("install", "update"):
        p = sub.add_parser(name)
        p.add_argument("project")
        p.add_argument("--dry-run", action="store_true", help="show what would happen, write nothing")
        p.add_argument("--also", nargs="*", default=[], metavar="FILE", help="extra pointer files, for example CLAUDE.md GEMINI.md")
        p.add_argument("--no-product", action="store_true", help="do not create PRODUCT.md from the template")
        if name == "update":
            p.add_argument("--force", action="store_true", help="overwrite files you changed inside .argos/")
    sub.add_parser("status").add_argument("project")
    args = ap.parse_args()
    target = check_target(args.project)
    if args.cmd == "status":
        status(target)
    else:
        sync(target, args.cmd, getattr(args, "force", False), args.dry_run, args.also, args.no_product)


if __name__ == "__main__":
    main()
