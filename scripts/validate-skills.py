#!/usr/bin/env python3
"""validate-skills.py — the release gate for this repository.

Checks every skill against the contract described in CONTRIBUTING.md:

  1. Frontmatter completeness and consistency (name / description / version / license)
  2. Frontmatter parses as YAML on a strict reader, not just this script's lenient one
  3. Skill directory name matches the frontmatter `name`
  4. Structural minimum (a body, and enough headings to be a real procedure)
  5. Internal links resolve
  6. Scripts import only the standard library
  7. No leaked internals (product names, absolute user paths, private ticket ids)

Exit codes: 0 = all checks passed, 1 = at least one failure, 2 = nothing to check.

Usage:
    python3 scripts/validate-skills.py
    python3 scripts/validate-skills.py --root . --quiet
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED_KEYS = ("name", "description", "version", "license")
MIN_DESCRIPTION_CHARS = 40
MIN_HEADINGS = 3

# Strings that must never appear in a published skill. The list is deliberately short:
# it catches the leaks we actually had, not every conceivable one. Add a pattern here
# whenever a leak slips through review.
FORBIDDEN_PATTERNS = [
    (r"\bDiskSteward\b", "internal product name"),
    (r"\bmacdiskpilot\b", "internal repository name"),
    (r"\bCodeBuddy\b", "vendor runtime name"),
    (r"\bWorkBuddy\b", "vendor runtime name"),
    (r"CODEBUDDY", "vendor charter filename"),
    (r"\.codebuddy/", "vendor config path"),
    (r"\.workbuddy-ai/", "vendor config path"),
    (r"/Users/[A-Za-z0-9._-]+/", "absolute path containing a username"),
    (r"/home/[A-Za-z0-9._-]+/", "absolute path containing a username"),
    (r"\bCEO\b", "internal role label (use 'Owner')"),
    (r"\bM\d+-\d+-C-\d+\b", "internal ticket id"),
    (r"\bUX-\d{2}-\d{2}\b", "internal document id"),
]

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
IMPORT_RE = re.compile(r"^\s*(?:import|from)\s+([A-Za-z_][\w.]*)", re.MULTILINE)


class Result:
    def __init__(self, skill: str) -> None:
        self.skill = skill
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    @property
    def ok(self) -> bool:
        return not self.errors


def parse_frontmatter(text: str) -> dict[str, str]:
    """Minimal frontmatter reader. Stdlib only, so no PyYAML dependency."""
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    block = text[3:end]
    fields: dict[str, str] = {}
    key = None
    buf: list[str] = []
    for line in block.splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            if key is not None:
                fields[key] = " ".join(buf).strip()
            key, value = m.group(1), m.group(2).strip()
            buf = [value] if value not in (">", "|", ">-", "|-") else []
        elif key is not None:
            buf.append(line.strip())
    if key is not None:
        fields[key] = " ".join(buf).strip()
    return fields


BLOCK_INDICATORS = (">", "|", ">-", "|-", ">+", "|+")


def check_yaml_safety(text: str, res: Result) -> None:
    """Reject frontmatter that GitHub's YAML parser will refuse.

    The reader above is deliberately lenient: it strips `key: ` and joins the
    remainder, so `Triggers: a, b` sitting inside an unquoted `description` is
    absorbed without complaint. GitHub's parser is not lenient — it reads that
    second `: ` as the start of a nested mapping and renders the file behind a
    red "mapping values are not allowed in this context" banner. A validator
    that parses more loosely than its consumer certifies exactly the files the
    consumer rejects, which is worse than having no validator at all: it makes
    the failure look like someone else's problem.
    """
    if not text.startswith("---"):
        return
    end = text.find("\n---", 3)
    if end == -1:
        return
    for offset, line in enumerate(text[3:end].lstrip("\n").splitlines(), start=2):
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not m:
            continue
        key, value = m.group(1), m.group(2)
        if not value or value[0] in "\"'":
            continue
        if value in BLOCK_INDICATORS or value[0] in "[]{}":
            continue
        if ": " in value or value.endswith(":"):
            res.error(
                f"frontmatter line {offset} `{key}` has an unquoted `: ` — "
                "YAML reads it as a nested mapping; wrap the whole value in quotes"
            )
        if " #" in value:
            res.error(
                f"frontmatter line {offset} `{key}` has an unquoted ` #` — "
                "YAML reads the rest as a comment"
            )


def check_frontmatter(skill_dir: Path, text: str, res: Result) -> None:
    fm = parse_frontmatter(text)
    if not fm:
        res.error("SKILL.md has no YAML frontmatter")
        return
    for key in REQUIRED_KEYS:
        if not fm.get(key):
            res.error(f"frontmatter missing `{key}`")
    name = fm.get("name", "")
    if name and name != skill_dir.name:
        res.error(f"frontmatter name `{name}` != directory `{skill_dir.name}`")
    desc = fm.get("description", "")
    if desc and len(desc) < MIN_DESCRIPTION_CHARS:
        res.error(f"description is {len(desc)} chars, minimum is {MIN_DESCRIPTION_CHARS}")
    if fm.get("license") and fm["license"].upper() != "MIT":
        res.warn(f"license is `{fm['license']}`, repository is MIT")
    if "Triggers:" not in desc and "triggers:" not in desc:
        res.warn("description has no `Triggers:` list — the skill may never be matched")


def check_structure(text: str, res: Result) -> None:
    body = text.split("\n---", 1)[-1]
    headings = re.findall(r"^##\s+\S", body, re.MULTILINE)
    if len(headings) < MIN_HEADINGS:
        res.error(f"body has {len(headings)} level-2 headings, minimum is {MIN_HEADINGS}")
    if not re.search(r"^#\s+\S", text, re.MULTILINE):
        res.warn("no level-1 title")


def check_links(md_file: Path, text: str, root: Path, res: Result) -> None:
    for raw in LINK_RE.findall(text):
        target = raw.split("#", 1)[0].strip()
        if not target or target.startswith(("http://", "https://", "mailto:", "tel:")):
            continue
        resolved = (md_file.parent / target).resolve()
        if not resolved.exists():
            try:
                shown = resolved.relative_to(root)
            except ValueError:
                shown = resolved
            res.error(f"{md_file.relative_to(root)}: broken link -> {shown}")


def check_imports(py_file: Path, root: Path, res: Result) -> None:
    try:
        text = py_file.read_text(encoding="utf-8")
    except OSError as exc:
        res.error(f"{py_file.name}: unreadable ({exc})")
        return
    allowed = set(getattr(sys, "stdlib_module_names", ()))
    if not allowed:  # Python < 3.10
        allowed = {
            "argparse", "collections", "dataclasses", "datetime", "hashlib", "io",
            "itertools", "json", "math", "os", "pathlib", "re", "shutil", "subprocess",
            "sys", "tempfile", "textwrap", "time", "typing", "unicodedata", "uuid",
        }
    for module in IMPORT_RE.findall(text):
        top = module.split(".", 1)[0]
        if top and top not in allowed and top != "__future__":
            res.error(f"{py_file.name}: non-stdlib import `{top}`")


def check_leaks(md_file: Path, text: str, root: Path, res: Result) -> None:
    # Case-insensitive on purpose. The first version matched case-sensitively and
    # therefore missed `MacDiskPilot` — the exact form the name takes in prose —
    # while catching `DiskSteward`. A leak scan that only catches the spelling you
    # happened to type is a scan that certifies the leaks you did not type.
    for pattern, label in FORBIDDEN_PATTERNS:
        for m in re.finditer(pattern, text, re.IGNORECASE):
            line = text.count("\n", 0, m.start()) + 1
            res.error(f"{md_file.relative_to(root)}:{line}: leaked {label} -> `{m.group(0)}`")


def validate_skill(skill_dir: Path, root: Path) -> Result:
    res = Result(skill_dir.name)
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        res.error("SKILL.md missing")
        return res

    text = skill_md.read_text(encoding="utf-8")
    check_frontmatter(skill_dir, text, res)
    check_yaml_safety(text, res)
    check_structure(text, res)

    for md_file in sorted(skill_dir.rglob("*.md")):
        body = md_file.read_text(encoding="utf-8")
        check_links(md_file, body, root, res)
        check_leaks(md_file, body, root, res)

    for py_file in sorted(skill_dir.rglob("*.py")):
        check_imports(py_file, root, res)
        check_leaks(py_file, py_file.read_text(encoding="utf-8"), root, res)

    return res


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate every skill in this repository.")
    ap.add_argument("--root", default=None, help="repository root (default: script's parent)")
    ap.add_argument("--quiet", action="store_true", help="only print failures and the summary")
    args = ap.parse_args()

    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parent.parent
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        print(f"error: no skills/ directory under {root}", file=sys.stderr)
        return 2

    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir() and not p.name.startswith("."))
    if not skill_dirs:
        print(f"error: no skills found under {skills_dir}", file=sys.stderr)
        return 2

    results = [validate_skill(d, root) for d in skill_dirs]

    # The repository's own documents are part of the release surface: their links have to
    # resolve and they must not leak either. Skills are already covered above.
    skip = ("skills/", "crisp-agent-handoff/", "experience-extractor/", "project-engineer/")
    doc_res = Result("repository docs")
    for md_file in sorted(root.rglob("*.md")):
        rel = str(md_file.relative_to(root))
        if any(rel.startswith(s) for s in skip):
            continue
        body = md_file.read_text(encoding="utf-8")
        check_links(md_file, body, root, doc_res)
        check_leaks(md_file, body, root, doc_res)
    results.append(doc_res)

    for res in results:
        if res.ok and args.quiet and not res.warnings:
            continue
        status = "PASS" if res.ok else "FAIL"
        print(f"[{status}] {res.skill}")
        for msg in res.errors:
            print(f"    error: {msg}")
        for msg in res.warnings:
            print(f"    warn : {msg}")

    failed = [r for r in results if not r.ok]
    warned = [r for r in results if r.warnings]
    errors = sum(len(r.errors) for r in results)
    warnings = sum(len(r.warnings) for r in results)

    print()
    print(f"{len(skill_dirs)} skills + {len(results) - len(skill_dirs)} doc set(s) · "
          f"{errors} errors · {warnings} warnings")
    if failed:
        print(f"FAILED: {', '.join(r.skill for r in failed)}")
        return 1
    print("PASSED — every skill satisfies the release contract.")
    if warned:
        print(f"({len(warned)} skill(s) with warnings — not blocking)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
