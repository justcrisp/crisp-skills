#!/usr/bin/env python3
"""Collect execution facts for a plan-execution review.

This script **counts; it does not score**. Every judgement in the report is the
reviewer's, and it has to survive being checked against these numbers.

Scope, stated up front because it decides what the numbers mean:

* It reads commits reachable from one ref (default: HEAD). **A branch that was
  never merged is invisible here** — the classic "signed off, never merged" case
  will look like "not delivered", which is the correct answer but for a reason
  worth naming in the report.
* It classifies a commit as a *record* commit when every touched path is a record
  path, and as a *code* commit otherwise. One code path makes the whole commit code.
* It reads the plan as an ordered list of ids, first appearance wins.
* Stall clusters are computed from *stalled* items only, so a gate that blocked
  work before any commit was made does not appear. **Absence of a cluster is not
  evidence that no gate existed.**

Usage:

    python3 collect_execution_facts.py --repo . --plan docs/queue.md \
        --reports reports/ --json /tmp/facts.json

Nothing here is specific to one project: ids, record prefixes and the report
directory are all flags.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path

DEFAULT_ID_RE = r"\b[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-\d{1,4}\b"
DEFAULT_RECORD_PREFIXES = (
    "docs/", "dev-docs/", "qa-reports/", "reports/", "design/", "evidence/",
)


def git(repo: Path, *args: str) -> str:
    """Run git and return stdout; empty string on any failure (never raise)."""
    try:
        proc = subprocess.run(
            ["git", *args], cwd=str(repo), capture_output=True, text=True, timeout=120
        )
        return proc.stdout if proc.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        return ""


def parse_commits(repo: Path, ref: str, limit: int, id_re: re.Pattern, record_prefixes):
    """Return [{hash, date, subject, ids, files, has_code}] newest first."""
    raw = git(
        repo, "log", ref, f"-{limit}", "--date=short",
        "--pretty=format:__C__%H\x1f%ad\x1f%s", "--name-only",
    )
    commits = []
    current = None
    for line in raw.splitlines():
        if line.startswith("__C__"):
            if current:
                commits.append(current)
            h, d, subject = line[5:].split("\x1f", 2)
            current = {"hash": h, "date": d, "subject": subject, "files": []}
        elif line.strip():
            if current:
                current["files"].append(line.strip())
    if current:
        commits.append(current)

    for c in commits:
        # Ids are read from the part before the first colon: `ID: did the thing`
        # counts as work on that id, `docs: ID changed owner` does not.
        head = c["subject"].split(":", 1)[0]
        c["ids"] = sorted(set(id_re.findall(head)))
        c["has_code"] = any(not f.startswith(record_prefixes) for f in c["files"])
        c.pop("files", None)
    return commits


def parse_plan(path: Path, id_re: re.Pattern):
    """Ordered, de-duplicated ids in order of first appearance in the plan file."""
    if not path or not path.is_file():
        return []
    seen, order = set(), []
    for found in id_re.findall(path.read_text(encoding="utf-8", errors="replace")):
        if found not in seen:
            seen.add(found)
            order.append(found)
    return order


def report_index(reports_dir: Path, id_re: re.Pattern):
    """id -> path, from file names in the report directory."""
    out = {}
    if not reports_dir or not reports_dir.is_dir():
        return out
    for f in sorted(reports_dir.rglob("*.md")):
        for found in id_re.findall(f.name):
            out.setdefault(found, f)
    return out


def report_commit_date(repo: Path, path: Path) -> str:
    """Date of the last commit touching this file, or '' when untracked."""
    try:
        rel = path.resolve().relative_to(repo.resolve())
    except ValueError:
        return ""
    return git(repo, "log", "-1", "--date=short", "--format=%ad", "--", str(rel)).strip()


def count_inversions(planned, actual_rank):
    """Pairs delivered out of planned order. Only delivered items participate."""
    seq = [actual_rank[i] for i in planned if i in actual_rank]
    return sum(1 for a in range(len(seq)) for b in range(a + 1, len(seq)) if seq[a] > seq[b])


def main() -> int:
    ap = argparse.ArgumentParser(description="Collect plan-execution facts (counts only).")
    ap.add_argument("--repo", default=".", help="repository root (default: .)")
    ap.add_argument("--ref", default="HEAD", help="ref to read history from (default: HEAD)")
    ap.add_argument("--plan", help="plan or queue file; its id order is the planned order")
    ap.add_argument("--reports", help="directory of acceptance reports")
    ap.add_argument("--deviations", help="deviation ledger (markdown table with a status column)")
    ap.add_argument("--id-regex", default=DEFAULT_ID_RE, help="ticket id pattern")
    ap.add_argument("--record-prefix", action="append", default=None,
                    help="path prefix that counts as a record, not code (repeatable)")
    ap.add_argument("--limit", type=int, default=400, help="max commits to scan")
    ap.add_argument("--stall-days", type=int, default=14,
                    help="an item with no commit for this many days counts as stalled")
    ap.add_argument("--json", help="write the full result to this path")
    args = ap.parse_args()

    repo = Path(args.repo).resolve()
    if not (repo / ".git").exists() and not git(repo, "rev-parse", "--git-dir"):
        print(f"error: {repo} is not a git repository", file=sys.stderr)
        return 2

    id_re = re.compile(args.id_regex)
    prefixes = tuple(args.record_prefix or DEFAULT_RECORD_PREFIXES)

    commits = parse_commits(repo, args.ref, args.limit, id_re, prefixes)
    planned = parse_plan(Path(args.plan) if args.plan else None, id_re)
    reports = report_index(Path(args.reports) if args.reports else None, id_re)

    per_id: dict[str, dict] = {}
    for c in commits:
        for tid in c["ids"]:
            row = per_id.setdefault(tid, {
                "id": tid, "first_commit": c["date"], "last_commit": c["date"],
                "code_commits": 0, "record_commits": 0, "commits": [],
            })
            row["first_commit"] = min(row["first_commit"], c["date"])
            row["last_commit"] = max(row["last_commit"], c["date"])
            row["code_commits" if c["has_code"] else "record_commits"] += 1
            row["commits"].append(c["hash"][:8])

    today = date.today()
    for tid, row in per_id.items():
        rep = reports.get(tid)
        row["has_report"] = bool(rep)
        row["report_date"] = report_commit_date(repo, rep) if rep else ""
        if row["report_date"]:
            row["commits_after_report"] = sum(
                1 for c in commits if tid in c["ids"] and c["date"] > row["report_date"]
            )
        else:
            row["commits_after_report"] = None
        row["delivered"] = row["code_commits"] > 0
        try:
            row["age_days"] = (today - datetime.strptime(row["first_commit"], "%Y-%m-%d").date()).days
        except ValueError:
            row["age_days"] = None
        row["stalled"] = bool(
            row["delivered"] and row["age_days"] is not None and row["age_days"] > args.stall_days
            and (today - datetime.strptime(row["last_commit"], "%Y-%m-%d").date()).days > args.stall_days
        )

    # Stall clustering. The fingerprint of an external gate is several unrelated
    # items stopping on the same day; a capability or plan problem scatters the
    # stops across the window instead. Only stalled items participate, which
    # excludes the false positive that matters: a batch that legitimately closed
    # several items in one commit — those items are recent, not stalled.
    by_stop: dict[str, list[str]] = {}
    for tid, row in per_id.items():
        if row["stalled"]:
            by_stop.setdefault(row["last_commit"], []).append(tid)
    stall_clusters = [
        {"stopped_on": stopped, "items": sorted(ids)}
        for stopped, ids in sorted(by_stop.items(), key=lambda kv: (-len(kv[1]), kv[0]))
        if len(ids) >= 2
    ]

    actual_rank = {
        tid: i for i, (tid, _) in enumerate(
            sorted(((t, r["first_commit"]) for t, r in per_id.items()), key=lambda kv: kv[1])
        )
    }

    undelivered = [t for t in planned if not per_id.get(t, {}).get("delivered")]
    summary = {
        "planned": len(planned),
        "delivered": sum(1 for t in planned if per_id.get(t, {}).get("delivered")),
        "undelivered": undelivered,
        "delivered_without_report": sorted(
            t for t, r in per_id.items() if r["delivered"] and not r["has_report"]
        ),
        "report_without_code": sorted(
            t for t, r in per_id.items() if r["has_report"] and not r["delivered"]
        ),
        "commits_after_report": sorted(
            t for t, r in per_id.items() if (r.get("commits_after_report") or 0) > 0
        ),
        "order_inversions": count_inversions(planned, actual_rank),
        "stalled": sorted(t for t, r in per_id.items() if r["stalled"]),
        "stall_clusters": stall_clusters,
        "not_in_plan_but_committed": sorted(t for t in per_id if planned and t not in planned),
        "commits_scanned": len(commits),
    }

    result = {
        "repo": str(repo),
        "ref": args.ref,
        "generated": datetime.now().isoformat(timespec="seconds"),
        "scope_note": (
            f"Counts only commits reachable from {args.ref}. A branch that was never merged "
            "is invisible here, so 'not delivered' may mean 'delivered on a branch' — verify "
            "merge state separately before writing it up."
        ),
        "summary": summary,
        "items": [per_id[t] for t in sorted(per_id)],
    }

    if args.json:
        Path(args.json).write_text(
            json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    # Human-readable digest: counts, never a score.
    print(f"repo       {result['repo']}  (ref {args.ref})")
    print(f"commits    {summary['commits_scanned']} scanned")
    print(f"planned    {summary['planned']} items   delivered {summary['delivered']}")
    if undelivered:
        print(f"undelivered          {len(undelivered)}: {', '.join(undelivered[:8])}")
    if summary["report_without_code"]:
        print(f"report, no code      {len(summary['report_without_code'])}: "
              f"{', '.join(summary['report_without_code'][:8])}")
    if summary["commits_after_report"]:
        print(f"work after report    {len(summary['commits_after_report'])}: "
              f"{', '.join(summary['commits_after_report'][:8])}")
    if summary["stalled"]:
        print(f"stalled >{args.stall_days}d        {len(summary['stalled'])}: "
              f"{', '.join(summary['stalled'][:8])}")
    for cluster in summary["stall_clusters"]:
        print(f"stop cluster  {cluster['stopped_on']}  {len(cluster['items'])} items: "
              f"{', '.join(cluster['items'][:8])}")
    if summary["stall_clusters"]:
        print("              unrelated items stopping on one day is the fingerprint of an\n"
              "              external gate (attribution C5), not of the team — but check\n"
              "              whether one commit closed them all before believing it.")
    print(f"order inversions     {summary['order_inversions']}")
    if args.json:
        print(f"json       {args.json}")

    # A plan file is prose, and prose contains ids that are not work items
    # (decision numbers, risk numbers, section labels). It also contains items
    # nobody has started yet. Both look identical from here, so this is a note,
    # not a warning — the reviewer decides which one it is.
    if summary["planned"] >= 5 and len(undelivered) > summary["planned"] * 0.6:
        print(
            f"\nnote       {len(undelivered)}/{summary['planned']} planned ids have no commit at all.\n"
            "           Either they are not started yet (expected — say so in the report),\n"
            "           or the id pattern / plan file is picking up non-work ids (tighten\n"
            "           --id-regex, or pass only the queue section). This script cannot tell."
        )

    print("\nThese are counts. The report's scores are yours, and they must survive these numbers.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
