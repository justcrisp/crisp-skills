#!/usr/bin/env python3
"""Inventory source logs and prove they were not modified.

Two subcommands:

    inventory.py scan <dir> [--json] [--save <file>]
        List every .md file under <dir> with bytes / lines / sha256.
        Exit 2 when the directory has no usable input (no .md, or every file 0 bytes).

    inventory.py diff <dir> --baseline <file>
        Re-hash <dir> and compare against a snapshot written by `scan --save`.
        Exit 1 if anything changed (added / removed / modified).

The diff mode exists so a read-only extraction run can prove, with evidence rather
than assertion, that sources/ was untouched.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def collect(root: str) -> list[dict]:
    if not os.path.isdir(root):
        print(f"ERROR: not a directory: {root}", file=sys.stderr)
        return []
    items = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        for name in sorted(filenames):
            if not name.endswith(".md"):
                continue
            path = os.path.join(dirpath, name)
            try:
                size = os.path.getsize(path)
                with open(path, "r", encoding="utf-8", errors="replace") as fh:
                    lines = sum(1 for _ in fh)
                digest = sha256_file(path)
            except OSError as exc:  # unreadable file is a finding, not a crash
                items.append(
                    {
                        "path": os.path.relpath(path, root),
                        "bytes": -1,
                        "lines": -1,
                        "sha256": "",
                        "error": str(exc),
                    }
                )
                continue
            items.append(
                {
                    "path": os.path.relpath(path, root),
                    "bytes": size,
                    "lines": lines,
                    "sha256": digest,
                }
            )
    return items


def cmd_scan(args: argparse.Namespace) -> int:
    items = collect(args.dir)
    usable = [i for i in items if i["bytes"] > 0]

    if args.json:
        print(json.dumps(items, ensure_ascii=False, indent=2))
    else:
        if not items:
            print(f"NO .md FILES under {args.dir}")
        else:
            width = max(len(i["path"]) for i in items)
            print(f"{'path'.ljust(width)}  {'bytes':>8}  {'lines':>6}  sha256")
            for i in items:
                flag = "  <-- EMPTY" if i["bytes"] == 0 else ""
                print(
                    f"{i['path'].ljust(width)}  {i['bytes']:>8}  {i['lines']:>6}  "
                    f"{i['sha256'][:16]}{flag}"
                )
            print(f"\n{len(items)} file(s), {len(usable)} with content, "
                  f"{sum(i['bytes'] for i in usable)} bytes total")

    if args.save:
        with open(args.save, "w", encoding="utf-8") as fh:
            json.dump(items, fh, ensure_ascii=False, indent=2)
        print(f"\nsnapshot saved: {args.save}", file=sys.stderr)

    if not usable:
        print(
            "\nSTOP: no usable input. Do not produce an extraction from an empty corpus.",
            file=sys.stderr,
        )
        return 2
    return 0


def cmd_diff(args: argparse.Namespace) -> int:
    with open(args.baseline, "r", encoding="utf-8") as fh:
        before = {i["path"]: i for i in json.load(fh)}
    after = {i["path"]: i for i in collect(args.dir)}

    added = sorted(set(after) - set(before))
    removed = sorted(set(before) - set(after))
    changed = sorted(
        p
        for p in set(before) & set(after)
        if before[p].get("sha256") != after[p].get("sha256")
    )

    print(f"baseline: {args.baseline}")
    print(f"compared: {len(before)} file(s) before, {len(after)} after")
    for label, group in (("ADDED", added), ("REMOVED", removed), ("MODIFIED", changed)):
        if group:
            print(f"\n{label}:")
            for p in group:
                print(f"  - {p}")

    if added or removed or changed:
        print("\nRESULT: CHANGED — the read-only claim is not supported.")
        return 1
    print("\nRESULT: UNCHANGED — every file hashes identically.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_scan = sub.add_parser("scan", help="inventory a directory of .md logs")
    p_scan.add_argument("dir")
    p_scan.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    p_scan.add_argument("--save", metavar="FILE", help="write snapshot for later diff")
    p_scan.set_defaults(func=cmd_scan)

    p_diff = sub.add_parser("diff", help="verify a directory still matches a snapshot")
    p_diff.add_argument("dir")
    p_diff.add_argument("--baseline", required=True, metavar="FILE")
    p_diff.set_defaults(func=cmd_diff)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
