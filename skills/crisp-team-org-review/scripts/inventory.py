#!/usr/bin/env python3
"""Multi-agent team config inventory.

Read-only. Scans a repository's role definitions, system md, permission config,
handoff files and output directories, and emits structured JSON plus a
human-readable summary for organization review (crisp-team-org-review).

Design principles:
  1. Read-only: never modifies any scanned file.
  2. Every "finding" carries evidence (file + a re-runnable grep pattern), never an impression.
  3. A missing file is "unknown", not "no problem" — the output separates them with null / missing.

Usage:
    python3 inventory.py <repo-root> [--json out.json] [--lang zh|en]

Standard library only. Python 3.8+.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

# ---------------------------------------------------------------- constants

AGENT_DIRS = [
    ".claude/agents",
    ".cursor/agents",
    ".github/agents",
    "agents",
    ".agents",
]

SYSTEM_MD = [
    "AGENTS.md",
    "CLAUDE.md",
    "AGENT.md",
    ".cursorrules",
]

SETTINGS_FILES = [
    ".claude/settings.json",
    ".claude/settings.local.json",
    ".cursor/mcp.json",
]

HANDOFF_GLOBS = [
    "docs/handoff/*.md",
    "HANDOFF*.md",
    "handoff*.md",
]

# Traces left behind by another stack (observed in practice: a Swift repo
# carrying pnpm / .next / a login flow)
FOREIGN_STACK_TOKENS = {
    "js": [
        "pnpm", "npm install", "yarn", "node_modules", ".next/", ".nuxt/",
        "webpack", "vite", "package.json", "coverage/", "dist/",
    ],
    "python": ["pip install", "poetry", "requirements.txt", "__pycache__", "venv"],
    "go": ["go mod", "go build", "go.sum"],
    "rust": ["cargo build", "Cargo.toml", "target/debug"],
    "swift": ["swift build", "Package.swift", ".build/", "xcodebuild"],
    "java": ["mvn ", "gradle", "pom.xml", "build.gradle"],
}

# A role's text mentioning an action → that role needs the matching tool/command
ACTION_TO_TOOL = {
    "git": ["git"],
    "commit": ["git"],
    "merge": ["git"],
    "worktree": ["git"],
    "build": ["swift", "xcodebuild", "npm", "cargo", "go"],
    "swift build": ["swift"],
    "xcodebuild": ["xcodebuild"],
    "test": ["swift", "npm", "pytest", "go"],
    "guard": ["bash", "sh"],
    "script": ["bash", "sh"],
    "grep": ["grep", "rg"],
}

SECTION_REF_RE = re.compile(r"§\s*([〇一二三四五六七八九十百零\d]+(?:\.\d+)*)")
PATH_REF_RE = re.compile(r"`([\w./\-]+\.(?:md|sh|py|swift|json|yaml|yml|toml))`")


# ---------------------------------------------------------------- helpers

def read_text(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def parse_frontmatter(text: str) -> Dict[str, str]:
    """Minimal YAML frontmatter parser: top-level `key: value` only.

    Enough for our purpose and pulls in no dependency.
    """
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    block = text[3:end]
    out: Dict[str, str] = {}
    cur_key: Optional[str] = None
    for line in block.splitlines():
        if not line.strip():
            continue
        m = re.match(r"^([A-Za-z_][\w\-]*):\s*(.*)$", line)
        if m:
            cur_key = m.group(1)
            out[cur_key] = m.group(2).strip()
        elif cur_key and line.startswith((" ", "\t")):
            out[cur_key] = (out[cur_key] + " " + line.strip()).strip()
    return out


def find_one(root: Path, rel: str) -> Optional[Path]:
    p = root / rel
    return p if p.is_file() else None


def detect_project_stacks(root: Path) -> List[str]:
    """Look for stack markers at the repo root and one level below it.

    Searching only the root misses layouts where the code has been collected
    into a subdirectory (`src/Package.swift`), and a miss there has a direct
    cost: the project's own build command gets reported as template residue.
    """
    markers = {
        "swift": ["Package.swift", "*.xcodeproj", "*.xcworkspace"],
        "js": ["package.json"],
        "python": ["pyproject.toml", "setup.py", "requirements.txt"],
        "go": ["go.mod"],
        "rust": ["Cargo.toml"],
        "java": ["pom.xml", "build.gradle"],
    }
    skip = {".git", ".build", "node_modules", "third_party", "vendor", "dist", ".venv"}
    found = set()
    bases = [root]
    for d in root.iterdir() if root.is_dir() else []:
        if d.is_dir() and d.name not in skip and not d.name.startswith("."):
            bases.append(d)
    for base in bases:
        for stack, pats in markers.items():
            if stack in found:
                continue
            for pat in pats:
                if list(base.glob(pat)):
                    found.add(stack)
                    break
    return sorted(found)


def git(root: Path, *args: str) -> Optional[str]:
    try:
        r = subprocess.run(
            ["git", *args], cwd=str(root), capture_output=True, text=True, timeout=20
        )
        return r.stdout.strip() if r.returncode == 0 else None
    except (OSError, subprocess.SubprocessError):
        return None


# ---------------------------------------------------------------- collection

def collect_roles(root: Path) -> List[Dict[str, Any]]:
    roles = []
    for d in AGENT_DIRS:
        base = root / d
        if not base.is_dir():
            continue
        for f in sorted(base.glob("*.md")):
            text = read_text(f)
            fm = parse_frontmatter(text)
            body = text.split("\n---", 1)[-1] if text.startswith("---") else text
            headings = re.findall(r"^#{1,3}\s+(.+)$", body, re.M)
            roles.append(
                {
                    "file": str(f.relative_to(root)),
                    "dir": d,
                    "name": fm.get("name", f.stem),
                    "name_matches_filename": fm.get("name", f.stem) == f.stem,
                    "description": fm.get("description", "")[:400],
                    "tools": fm.get("tools", ""),
                    "model": fm.get("model", ""),
                    "lines": len(body.splitlines()),
                    "headings": headings[:20],
                    "body": body,
                }
            )
    return roles


def collect_system_md(root: Path) -> List[Dict[str, Any]]:
    out = []
    for name in SYSTEM_MD:
        p = find_one(root, name)
        if not p:
            continue
        text = read_text(p)
        heads = re.findall(r"^(#{1,3})\s+(.+)$", text, re.M)
        out.append(
            {
                "file": name,
                "lines": len(text.splitlines()),
                "headings": [h[1] for h in heads][:60],
                "top_level": [h[1] for h in heads if len(h[0]) == 2][:40],
                "text": text,
            }
        )
    return out


def collect_settings(root: Path) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    for rel in SETTINGS_FILES:
        p = find_one(root, rel)
        if not p:
            continue
        raw = read_text(p)
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as e:
            out[rel] = {"error": f"JSON parse failed: {e}"}
            continue
        perms = data.get("permissions", {}) if isinstance(data, dict) else {}
        out[rel] = {
            "allow": perms.get("allow", []),
            "deny": perms.get("deny", []),
            "keys": sorted(data.keys()) if isinstance(data, dict) else [],
        }
    return out


def collect_handoff(root: Path) -> List[Dict[str, Any]]:
    out = []
    seen = set()
    for pat in HANDOFF_GLOBS:
        for p in root.glob(pat):
            if not p.is_file() or p in seen:
                continue
            seen.add(p)
            text = read_text(p)
            out.append(
                {
                    "file": str(p.relative_to(root)),
                    "lines": len(text.splitlines()),
                    "headings": re.findall(r"^#{1,3}\s+(.+)$", text, re.M)[:30],
                    "tracked": bool(git(root, "ls-files", "--error-unmatch", str(p.relative_to(root)))),
                }
            )
    return out


def collect_output_dirs(root: Path, roles: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Do the directories named in role text exist? Do they exist but sit empty?"""
    candidates: Dict[str, str] = {}
    for r in roles:
        for m in re.finditer(r"`(docs/[\w\-/]+|[\w\-]+-reports?/[\w\-/]*)`", r["body"]):
            p = m.group(1).rstrip("/")
            candidates.setdefault(p, r["name"])
    out = []
    for p, owner in sorted(candidates.items()):
        full = root / p
        if full.is_dir():
            n = len([x for x in full.rglob("*") if x.is_file()])
            state = "empty" if n == 0 else "has_files"
        else:
            n, state = None, "missing"
        out.append({"path": p, "mentioned_by": owner, "state": state, "files": n})
    return out


def collect_template_residue(root: Path, roles, sysmd, settings) -> List[Dict[str, Any]]:
    stacks = detect_project_stacks(root)
    findings = []
    corpus = []
    for r in roles:
        corpus.append((r["file"], r["body"]))
    for s in sysmd:
        corpus.append((s["file"], s["text"]))
    for rel, cfg in settings.items():
        blob = json.dumps(cfg, ensure_ascii=False)
        corpus.append((rel, blob))

    for stack, tokens in FOREIGN_STACK_TOKENS.items():
        if stack in stacks:
            continue
        for token in tokens:
            hits = [f for f, txt in corpus if token in txt]
            if hits:
                findings.append(
                    {
                        "token": token,
                        "belongs_to_stack": stack,
                        "project_stacks": stacks or ["unknown"],
                        "found_in": hits[:8],
                        "note": "this repo has no marker file for that stack; the token is likely template residue",
                    }
                )
    return findings


def check_tool_gaps(roles, settings) -> List[Dict[str, Any]]:
    """Role text mentions an action, but no available command/tool can perform it
    → following the text will stall.

    The verdict must be "nothing at all is available": as long as any candidate
    command for that action is in allow, or the role already declares the matching
    tool (Grep / Glob and other non-bash tools), it is not a gap. The opposite
    rule (report on any single miss) turns the script into a false-positive machine,
    and a rule that misfires gets skipped wholesale by its executors.
    """
    allow_blob = ""
    for cfg in settings.values():
        if isinstance(cfg, dict):
            allow_blob += " " + " ".join(cfg.get("allow", []))
    gaps = []
    for r in roles:
        body = r["body"]
        declared = r.get("tools", "") or ""
        for action, tools in ACTION_TO_TOOL.items():
            if action not in body:
                continue
            # any candidate command already allowed → not a gap
            if any(t in allow_blob for t in tools):
                continue
            # the role already declares a non-bash tool (Grep/Glob/Read …) → not a gap
            if any(re.search(rf"\b{t}\b", declared) for t in ("Grep", "Glob", "Read", "WebFetch")):
                if action in ("grep", "search"):
                    continue
            gaps.append(
                {
                    "role": r["name"],
                    "action": action,
                    "needed_any_of": tools,
                    "why": f"role text mentions '{action}' but settings.allow has no usable "
                           f"command ({', '.join(tools)}); declared tools: `{declared or '—'}`",
                    "severity": "P0-candidate",
                }
            )
    return gaps


def resolve_path(root: Path, role_file: str, ref: str) -> Dict[str, Any]:
    """Three-state resolution: exactly where pointed / somewhere else / nowhere.

    A binary check (present → X, absent → Y) misses the middle state,
    "present but not where it was pointed at" — and in this class of problem
    that middle state is usually what a move leaves behind.

    Two kinds of reference must also be told apart:
      - **by-name reference** (`HANDOFF.md`, no `/`): valid as long as it can be
        found anywhere in the repo; it must not be reported as "elsewhere".
        A role writing "write HANDOFF.md" is not giving a path.
      - **by-path reference** (`docs/handoff/HANDOFF.md`): must land exactly where
        pointed at, otherwise it is collateral from a move.
    """
    is_bare_name = "/" not in ref
    if (root / ref).exists():
        return {"state": "exists", "at": ref}
    alt = (root / role_file).parent / ref
    if alt.exists():
        return {"state": "exists", "at": str(alt.relative_to(root))}
    name = Path(ref).name
    skip = {".git", ".build", "node_modules", "third_party", "vendor", "dist"}
    hits = []
    for p in root.rglob(name):
        if any(part in skip for part in p.parts):
            continue
        hits.append(str(p.relative_to(root)))
        if len(hits) >= 5:
            break
    if hits:
        if is_bare_name:
            return {"state": "exists", "at": hits[0], "by_name": True}
        return {"state": "exists_elsewhere", "at": hits[0], "also": hits[1:]}
    return {"state": "not_found", "at": None}


def check_cross_refs(root: Path, roles, sysmd) -> List[Dict[str, Any]]:
    """Do the §sections and paths cited by role files really exist? And where?"""
    sys_heads = " ".join(h for s in sysmd for h in s["headings"])
    issues = []
    for r in roles:
        for ref in sorted(set(SECTION_REF_RE.findall(r["body"]))):
            num = ref.split(".")[0]
            if not re.search(rf"(§\s*{re.escape(num)}|^|\s){re.escape(num)}[、.．\s]", sys_heads):
                issues.append(
                    {"role": r["name"], "kind": "section_ref", "ref": f"§{ref}",
                     "state": "not_found",
                     "note": "that section number is not in any system md heading; "
                             "sections may have been renumbered without updating the reference"}
                )
        for p in sorted(set(PATH_REF_RE.findall(r["body"]))):
            if any(ch in p for ch in "*?") or p.startswith(("http", "~/", "$")):
                continue
            res = resolve_path(root, r["file"], p)
            if res["state"] == "exists":
                continue
            note = (
                "the cited path is not at that location; it actually lives elsewhere "
                "(collateral from a move/rename)"
                if res["state"] == "exists_elsewhere"
                else "path not found anywhere in the repo: either a dead link, or a planned "
                     "artifact not yet created — needs a human to decide which"
            )
            issues.append(
                {"role": r["name"], "kind": "path_ref", "ref": p,
                 "state": res["state"], "found_at": res.get("at"), "note": note}
            )
    return issues


def check_duplication(roles) -> List[Dict[str, Any]]:
    """The same paragraph in several role files → multiple sites; change one, five remain.

    The output must carry the original snippet: some duplication is **deliberate**
    (e.g. "never `git add -A`" has to be written once in every role that can
    commit), and only the original text tells repetition from necessary redundancy.
    """
    import hashlib

    buckets: Dict[str, Dict[str, Any]] = {}
    for r in roles:
        for line in r["body"].splitlines():
            s = line.strip()
            if len(s) < 30 or s.startswith(("|", "#", "---", ">")):
                continue
            h = hashlib.sha1(s.encode("utf-8")).hexdigest()[:12]
            b = buckets.setdefault(h, {"text": s[:160], "roles": []})
            b["roles"].append(r["name"])
    dups = []
    for h, b in buckets.items():
        uniq = sorted(set(b["roles"]))
        if len(uniq) >= 2:
            dups.append(
                {
                    "line_hash": h,
                    "roles": uniq,
                    "count": len(uniq),
                    "text": b["text"],
                    "verdict": "needs human judgement: necessary redundancy (every path must be "
                               "self-contained) or should converge to one place",
                }
            )
    return sorted(dups, key=lambda x: -x["count"])


def check_state_sources(root: Path, handoff) -> List[Dict[str, Any]]:
    """Are there two state sources (handoff file + a cache/summary)? That is where forks start."""
    suspicious = []
    for pat in ["**/last-session-summary.md", "**/*-summary.md", "**/CURRENT_STATE*", "**/STATE.md"]:
        for p in root.glob(pat):
            rel = str(p.relative_to(root))
            if rel.startswith((".git/", "node_modules/", "src/third_party/")):
                continue
            suspicious.append(
                {"file": rel, "note": "possible second state source; if it coexists with the "
                                      "handoff file, the two will diverge"}
            )
    return suspicious


# ---------------------------------------------------------------- main flow

def main() -> int:
    ap = argparse.ArgumentParser(description="Multi-agent team config inventory (read-only)")
    ap.add_argument("root", help="repository root")
    ap.add_argument("--json", help="write the full result to this path")
    ap.add_argument("--lang", default="zh", choices=["zh", "en"])
    args = ap.parse_args()

    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        print(f"not a directory: {root}", file=sys.stderr)
        return 2

    roles = collect_roles(root)
    sysmd = collect_system_md(root)
    settings = collect_settings(root)
    handoff = collect_handoff(root)
    stacks = detect_project_stacks(root)

    result = {
        "root": str(root),
        "project_stacks": stacks,
        "git": {
            "head": git(root, "rev-parse", "--short", "HEAD"),
            "branch": git(root, "rev-parse", "--abbrev-ref", "HEAD"),
            "dirty": bool(git(root, "status", "--porcelain")),
        },
        "roles": [{k: v for k, v in r.items() if k != "body"} for r in roles],
        "system_md": [{k: v for k, v in s.items() if k != "text"} for s in sysmd],
        "settings": settings,
        "handoff": handoff,
        "output_dirs": collect_output_dirs(root, roles),
        "findings": {
            "template_residue": collect_template_residue(root, roles, sysmd, settings),
            "tool_gaps": check_tool_gaps(roles, settings),
            "cross_ref_issues": check_cross_refs(root, roles, sysmd),
            "duplication": check_duplication(roles),
            "state_sources": check_state_sources(root, handoff),
        },
    }

    # ---- human-readable summary
    print(f"Repo: {root}")
    print(f"Stack markers: {', '.join(stacks) or 'unrecognized'}")
    if result["git"]["head"]:
        print(f"HEAD: {result['git']['head']}  branch: {result['git']['branch']}  "
              f"worktree: {'has uncommitted changes' if result['git']['dirty'] else 'clean'}")
    else:
        # When unavailable, say "unknown" — never "clean", which turns a missing
        # fact into a conclusion.
        print("git: unavailable (not a git repo, or no commits) — worktree state unknown, not 'clean'")
    print()

    print(f"Role definitions: {len(roles)}")
    for r in roles:
        flag = "" if r["name_matches_filename"] else f"  ⚠ name≠filename({r['name']})"
        print(f"  - {r['file']:<42} {r['lines']:>4} lines  tools={r['tools'] or '—'}{flag}")
    if not roles:
        print("  (none found; check whether AGENT_DIRS covers this project's conventions)")
    print()

    print(f"System md: {len(sysmd)}")
    for s in sysmd:
        print(f"  - {s['file']:<24} {s['lines']:>4} lines  {len(s['top_level'])} top-level sections")
    print()

    print(f"Permission configs: {len(settings)}")
    for rel, cfg in settings.items():
        if "error" in cfg:
            print(f"  - {rel}: {cfg['error']}")
        else:
            print(f"  - {rel}: allow {len(cfg['allow'])} / deny {len(cfg['deny'])}")
    print()

    print(f"Handoff files: {len(handoff)}")
    for h in handoff:
        print(f"  - {h['file']:<40} {h['lines']:>4} lines  tracked={'yes' if h['tracked'] else 'no'}")
    print()

    f = result["findings"]
    print(f"Template residue: {len(f['template_residue'])}")
    for x in f["template_residue"][:12]:
        print(f"  - `{x['token']}` (belongs to {x['belongs_to_stack']}) appears in {', '.join(x['found_in'][:3])}")
    print()

    print(f"Tool gaps (P0 candidates): {len(f['tool_gaps'])}")
    for x in f["tool_gaps"][:15]:
        print(f"  - {x['role']}: mentions '{x['action']}' but allow has no candidate "
              f"({', '.join(x['needed_any_of'])})")
    print()

    print(f"Cross-reference issues: {len(f['cross_ref_issues'])}")
    for x in f["cross_ref_issues"][:20]:
        if x["state"] == "exists_elsewhere":
            print(f"  - {x['role']} → {x['ref']}: **elsewhere** (actually at {x['found_at']})")
        else:
            print(f"  - {x['role']} → {x['ref']}: not found ({x['note']})")
    print()

    print(f"Duplicated paragraphs (across roles): {len(f['duplication'])}")
    for x in f["duplication"][:10]:
        print(f"  - [{x['count']} roles] {x['text'][:70]}…")
        print(f"    appears in {', '.join(x['roles'])}")
    print()

    print(f"Possible second state sources: {len(f['state_sources'])}")
    for x in f["state_sources"][:10]:
        print(f"  - {x['file']}")
    print()

    print("Note: everything above is a 'config-layer fact', not a defect verdict. To decide")
    print("      whether it is a defect, go back to the six defect classes in")
    print("      crisp-team-org-review and do the dry-run walkthrough.")

    if args.json:
        Path(args.json).write_text(
            json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print(f"\nFull result: {args.json}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
