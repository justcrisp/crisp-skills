#!/usr/bin/env python3
"""Process-improvement signal collector for multi-agent teams.

Read-only. Extracts **process signals** from work records (daily notes, handoff
decisions, ruling log, git log): reverted decisions, rework, contradictions,
staleness, duplication, lessons. Used by crisp-team-process-improve.

Why a script:
  Reading logs by hand remembers "the tasks that went smoothly", while almost all
  of the value in process improvement sits in **the part that did not**. The script
  scans by signal type, which avoids the "I only remember the successes" bias.

Why not plain keyword matching:
  The same word means opposite things in different projects. In this class of
  project "revoke" is a product feature (revoking an archive) and "rewrite" often
  means rewriting git history. A single-word hit would report hundreds of lines of
  ordinary technical description as "reverted decisions", and a rule that misfires
  gets skipped wholesale — precision beats recall: **better to miss than to nag**.

  So a weak word only counts together with its object:
      "revoke the ruling"      → counts;  "no revoke here"        → does not
      "rewrite the report"     → counts;  "rewrite the git history" → does not

Judgement discipline:
  A single signal = an incident; ≥2 of the same class = a pattern. The script only
  counts and excerpts; "is this the same pattern" must be judged by a human — the
  script prints the context along with each hit.

Usage:
    python3 collect_signals.py <repo-root> [--memory <dir>] [--since YYYY-MM-DD] [--json out.json]

Standard library only. Python 3.8+.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# ---------------------------------------------------------------- signal lexicon
# strong: unambiguous phrase, counts on sight
# weak  : ambiguous word + a required object (one of `obj` must appear within 8
#         characters after `word`); both must occur together to count

Signal = Dict[str, Any]

SIGNALS: Dict[str, Signal] = {
    "reverted": {
        "label": "Reverted decisions",
        "why": "The most valuable signal. A decision overturned means the premises behind it were misjudged — that is a process problem, not a personal mistake.",
        "strong": ["withdrawn", "voided", "overruled", "overturned", "no longer applies",
                   "invalidated", "changed our mind", "rescinded", "explicitly revoked",
                   "reversed"],
        "weak": [
            ("revoke", r"(ruling|decision|conclusion|instruction|policy|plan|approach|proposal|recommendation|rule|clause|feature)"),
            ("withdraw", r"(ruling|decision|conclusion|instruction|policy|plan|approach|proposal|recommendation|claim|causal)"),
            ("take back", r"(instruction|ruling|claim|recommendation|decision)"),
            ("cancel", r"(ruling|decision|plan|approach|proposal|design|re-root)"),
        ],
    },
    "rework": {
        "label": "Rework",
        "why": "Rework = the same thing done twice. The root cause usually lands on 'unclear criterion', 'insufficient input' or 'distorted handoff'.",
        "strong": ["rework", "redo", "redone", "wasted work", "started over", "changed a second time",
                   "changed it again", "duplicated effort", "torn down and rebuilt",
                   "rebuilt from scratch"],
        "weak": [
            ("rewrite", r"(report|doc|implementation|code|criterion|conclusion|plan|section|test|screenshot|role|rule)"),
            ("rerun", r"(verification|test|guard|baseline|script|report|task|check)"),
            ("retake", r"(screenshot|baseline)"),
            ("change again", r"(wording|criterion|plan|implementation|report|rule|policy)"),
            ("changed again", r"(wording|criterion|plan|implementation|report|rule|policy)"),
        ],
    },
    "contradiction": {
        "label": "Contradictions",
        "why": "Two rules that negate each other make the executor follow the wrong one, and be marked wrong even when doing it right.",
        "strong": ["self-contradictory", "mutually negate", "negate each other", "two rules conflict",
                   "internally inconsistent", "does not match", "at odds with",
                   "contradicts itself"],
        "weak": [
            ("contradiction", r"(rule|policy|claim|record|doc|definition|criterion|clause|description)"),
            ("conflict", r"(rule|policy|clause|criterion|instruction|definition)"),
            ("mismatch", r"(policy|claim|record|definition|count|number|id|description)"),
        ],
    },
    "stale": {
        "label": "Staleness",
        "why": "The fact changed but the text did not. If a rule's justification depends on a fact that changes, the rule becomes false the moment it does.",
        "strong": ["out of date", "stale sentence", "no longer true", "expired and unfixed",
                   "no longer holds", "stale without anyone noticing"],
        "weak": [
            ("outdated", r"(baseline|screenshot|number|record|criterion|hash|count|value|claim)"),
            ("not synced", r"(reference|site|section|doc|id|path)"),
            ("still says", r"(undecided|pending|forbidden|temporary|closed)"),
            ("still reads", r"(undecided|pending|forbidden|temporary)"),
        ],
    },
    "duplication": {
        "label": "Duplicate sites",
        "why": "The same sentence in several places; change one and five remain. That is the main cause of 'I thought I changed it but I changed it wrong'.",
        "strong": ["second copy", "two state sources", "two data sources", "change one place",
                   "forked", "multiple sites", "sibling sites", "duplicate sites"],
        "weak": [
            ("duplicate", r"(site|content|definition|implementation|judgement|entry|wording)"),
            ("multiple places", r"(site|reference|record|definition|wording)"),
            ("two copies", r"(file|state|report|record)"),
            ("both places", r"(still|remain|coexist|have)"),
        ],
    },
    "lesson": {
        "label": "Lessons",
        "why": "Someone has already worked out the root cause. These entries should be turned straight into a rule or a criterion, not summarised again.",
        "strong": ["lesson", "root cause", "misjudged", "wrong call", "counter-example", "pitfall",
                   "stepped on", "why it went wrong", "same class of error", "post-mortem"],
        "weak": [
            ("mistake", r"(judgement|execution|operation)"),
            ("mistook", r"(for|as)"),
        ],
    },
    "unverified": {
        "label": "Unmeasured claims",
        "why": "A judgement marked unmeasured cannot be used as a conclusion. A high count means verification capacity is short or verification was skipped.",
        "strong": ["not measured", "not re-checked", "per report", "to be measured", "unverified",
                   "inferred (not measured)", "not independently re-run", "not re-verified"],
        "weak": [
            ("inferred", r"(feasible|can|will|holds)"),
            ("never verified", r""),
        ],
    },
    "structural": {
        "label": "Structural change",
        "why": "Add / subtract / replace actions on roles and rules. The ratio shows whether the team is expanding or converging.",
        "strong": ["new role", "split into", "merged into", "renamed to", "single producer",
                   "revoked ruling", "single source", "downgraded to", "moved to archive"],
        "weak": [
            ("delete", r"(role|rule|clause|file|paragraph|section|copy)"),
            ("disable", r"(mechanism|flow|feature|role|worktree)"),
            ("add", r"(role|rule|criterion|section|file|entry|mechanism)"),
        ],
    },
    "stop": {
        "label": "Stopping / escalation",
        "why": "Stopping correctly means the boundary works; stopping when it should not means the criterion is too strict.",
        "strong": ["stopped here", "halted", "cannot continue", "cannot proceed",
                   "awaiting a ruling", "suspended", "blocker", "escalate to the Owner"],
        "weak": [
            ("escalate", r"(owner|lead|ruling|board)"),
            ("blocked", r"(item|on|by)"),
        ],
    },
}

SKIP_DIRS = {".git", ".build", "node_modules", "third_party", "vendor", "dist", ".venv"}


def read_text(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def git(root: Path, *args: str) -> Optional[str]:
    try:
        r = subprocess.run(["git", *args], cwd=str(root), capture_output=True, text=True, timeout=30)
        return r.stdout.strip() if r.returncode == 0 else None
    except (OSError, subprocess.SubprocessError):
        return None


def norm(s: str) -> str:
    """Normalisation used for de-duplication: strip digits, punctuation and whitespace."""
    return re.sub(r"[^\w\u4e00-\u9fff]", "", s)[:80]


def gather_files(root: Path, memory_dir: Optional[Path], since: Optional[str]) -> List[Path]:
    files: List[Path] = []
    if memory_dir and memory_dir.is_dir():
        files += [p for p in memory_dir.glob("**/*.md") if p.is_file()]
    for pat in ["docs/handoff/*.md", "docs/governance/*.md", "docs/milestones/*.md",
                "docs/retrospectives/*.md", "*.md"]:
        for p in root.glob(pat):
            if p.is_file() and p not in files:
                files.append(p)
    if since:
        keep = []
        for p in files:
            m = re.search(r"(\d{4}-\d{2}-\d{2})", p.name)
            if m and m.group(1) < since:
                continue
            keep.append(p)
        files = keep
    return sorted(set(files))


def hit(line: str, spec: Signal) -> Optional[str]:
    """Return the word that matched (to explain why it counts); None if no match."""
    for w in spec["strong"]:
        if w in line:
            return w
    for w, obj in spec["weak"]:
        if w not in line:
            continue
        if not obj:
            return w
        if re.search(re.escape(w) + r"[^.;,]{0,8}?" + obj, line):
            return w
    return None


def scan(files: List[Path], root: Path) -> Dict[str, List[Dict[str, Any]]]:
    hits: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    seen: Dict[str, set] = defaultdict(set)
    for p in files:
        text = read_text(p)
        try:
            rel = str(p.relative_to(root))
        except ValueError:
            rel = str(p)
        for i, line in enumerate(text.splitlines(), 1):
            s = line.strip()
            if len(s) < 8:
                continue
            for key, spec in SIGNALS.items():
                w = hit(s, spec)
                if not w:
                    continue
                k = norm(s)
                if k in seen[key]:
                    continue
                seen[key].add(k)
                hits[key].append({"file": rel, "line": i, "text": s[:220], "word": w})
    return hits


def git_signals(root: Path, limit: int = 300) -> Dict[str, Any]:
    log = git(root, "log", f"-{limit}", "--pretty=format:%h|%ad|%s", "--date=short")
    if not log:
        return {"available": False}
    commits = []
    for row in log.splitlines():
        parts = row.split("|", 2)
        if len(parts) == 3:
            commits.append({"hash": parts[0], "date": parts[1], "subject": parts[2]})

    # Only "correction-like" subjects count as rework; a bare "fix" is too broad,
    # so it needs a qualifying form (correct / amend / roll back / follow-up fix …)
    rework_pat = r"(correct|rollback|revert|amend|redo|hotfix|rework|fix[- ]up|follow-up fix)"
    rework = [c for c in commits if re.search(rework_pat, c["subject"], re.I)]
    return {
        "available": True,
        "total": len(commits),
        "rework_like": len(rework),
        "rework_ratio": round(len(rework) / max(len(commits), 1), 3),
        "rework_samples": rework[:15],
        "docs_only": sum(1 for c in commits if c["subject"].startswith("docs")),
        "chore_only": sum(1 for c in commits if c["subject"].startswith("chore")),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Process-improvement signal collection (read-only)")
    ap.add_argument("root")
    ap.add_argument("--memory", help="directory of work records, e.g. memory")
    ap.add_argument("--since", help="only scan file names dated >= this day (YYYY-MM-DD)")
    ap.add_argument("--json")
    args = ap.parse_args()

    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        print(f"not a directory: {root}", file=sys.stderr)
        return 2
    mem = None
    if args.memory:
        mem = (root / args.memory).resolve()
        if not mem.is_dir():
            print(f"⚠ work-records directory does not exist: {mem} (continuing, scanning docs only)",
                  file=sys.stderr)

    files = gather_files(root, mem, args.since)
    hits = scan(files, root)
    g = git_signals(root)

    print(f"Repo: {root}")
    print(f"Files scanned: {len(files)}" + (f" (since {args.since})" if args.since else ""))
    print("Rule: strong words count on sight; weak words need their object "
          "(e.g. 'revoke the ruling' counts, 'no revoke here' does not); normalised and de-duplicated")
    print()

    print(f"{'Type':<26}{'Count':<8}{'Verdict'}")
    for key, spec in SIGNALS.items():
        n = len(hits.get(key, []))
        verdict = "pattern candidate (>=2)" if n >= 2 else ("single incident" if n == 1 else "—")
        print(f"{spec['label']:<26}{n:<8}{verdict}")
    print()

    for key, spec in SIGNALS.items():
        rows = hits.get(key, [])
        if not rows:
            continue
        print(f"-- {spec['label']} ({len(rows)}) | {spec['why']}")
        for r in rows[:12]:
            print(f"  [{r['file']}:{r['line']}] ({r['word']}) {r['text']}")
        if len(rows) > 12:
            print(f"  …({len(rows) - 12} more, see --json)")
        print()

    if g.get("available"):
        print("-- git signals")
        print(f"  of the last {g['total']} commits, {g['rework_like']} look like rework "
              f"({g['rework_ratio']*100:.1f}%); {g['docs_only']} are docs commits")
        print("  rework samples:")
        for c in g["rework_samples"][:10]:
            print(f"    {c['hash']} {c['date']} {c['subject'][:70]}")
        print()
        print("  criterion: a rework share above 30% means 'getting it right first time' is rare;")
        print("             check whether the criterion is unclear, the input insufficient,")
        print("             or the handoff distorted.")
    else:
        print("-- git signals: unavailable (not a git repo, or no commits)")

    print()
    print("Next (not skippable):")
    print("  1. Attribute each 'pattern candidate': role definition / protocol / config / tooling / human judgement.")
    print("  2. When generating actions, force the three columns: add / subtract / replace. The default is not 'add'.")
    print("  3. Give every action a cost and an expiry condition — a to-do without a cost gets scheduled last.")

    if args.json:
        Path(args.json).write_text(
            json.dumps({"files": [str(f) for f in files], "hits": hits, "git": g},
                       ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        print(f"\nFull result: {args.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
