#!/usr/bin/env python3
"""Inventory dated log files and emit a chunked reading plan.

Why this exists: a single daily log can exceed the Read tool's token cap and
fail outright. Measure before reading, then read in explicit windows.

Usage:
    python3 collect_logs.py <log_dir> [--days 5] [--since 2026-11-19]
                            [--chunk-lines 400] [--max-tokens 15000]
"""

import argparse
import os
import re
import sys

DATE_RE = re.compile(r"(\d{4})-(\d{2})-(\d{2})")


def est_tokens(text):
    """Rough token estimate. CJK ~1 token/char, latin ~4 chars/token."""
    cjk = sum(1 for ch in text if "\u4e00" <= ch <= "\u9fff")
    return int(cjk * 1.0 + (len(text) - cjk) / 4)


def read_text(path):
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        return fh.read()


def find_logs(log_dir):
    out = []
    for name in os.listdir(log_dir):
        if not name.endswith(".md"):
            continue
        m = DATE_RE.search(name)
        if not m:
            continue
        path = os.path.join(log_dir, name)
        if not os.path.isfile(path):
            continue
        out.append((f"{m.group(1)}-{m.group(2)}-{m.group(3)}", path))
    out.sort(key=lambda pair: pair[0])
    return out


def chunk_plan(lines, chunk_lines, max_tokens, total_tokens):
    if total_tokens <= max_tokens:
        return "single read (offset=1)"
    n_chunks = max(1, (lines + chunk_lines - 1) // chunk_lines)
    parts = []
    offset = 1
    while offset <= lines:
        parts.append(f"offset={offset} limit={chunk_lines}")
        offset += chunk_lines
    return f"{n_chunks} reads: " + " | ".join(parts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("log_dir")
    ap.add_argument("--days", type=int, default=5,
                    help="keep the N most recent dated files (default 5)")
    ap.add_argument("--since", help="lower bound YYYY-MM-DD, overrides --days")
    ap.add_argument("--chunk-lines", type=int, default=400)
    ap.add_argument("--max-tokens", type=int, default=15000,
                    help="above this, split into chunks (Read tool caps ~20000)")
    args = ap.parse_args()

    if not os.path.isdir(args.log_dir):
        print(f"ERROR: not a directory: {args.log_dir}", file=sys.stderr)
        return 2

    logs = find_logs(args.log_dir)
    if not logs:
        print(f"ERROR: no YYYY-MM-DD.md files under {args.log_dir}", file=sys.stderr)
        return 2

    if args.since:
        logs = [p for p in logs if p[0] >= args.since]
    else:
        logs = logs[-args.days:]

    if not logs:
        print("ERROR: date filter removed every file", file=sys.stderr)
        return 2

    print(f"# Log inventory: {args.log_dir}")
    print(f"# window: {logs[0][0]} .. {logs[-1][0]}  ({len(logs)} files)")
    print()
    header = f"{'file':<16}{'date':<12}{'lines':>7}{'chars':>9}{'~tokens':>9}  read plan"
    print(header)
    print("-" * len(header))

    grand_tokens = 0
    grand_lines = 0
    for day, path in logs:
        text = read_text(path)
        lines = text.count("\n") + (0 if text.endswith("\n") else 1)
        tokens = est_tokens(text)
        grand_tokens += tokens
        grand_lines += lines
        plan = chunk_plan(lines, args.chunk_lines, args.max_tokens, tokens)
        print(f"{os.path.basename(path):<16}{day:<12}{lines:>7}{len(text):>9}{tokens:>9}  {plan}")

    print("-" * len(header))
    print(f"{'TOTAL':<16}{'':<12}{grand_lines:>7}{'':>9}{grand_tokens:>9}")
    print()
    print("# Notes")
    print(f"# - {sum(1 for d, p in logs if est_tokens(read_text(p)) > args.max_tokens)} "
          f"file(s) exceed {args.max_tokens} est. tokens: read them in chunks, never one shot.")
    print("# - Logs are append-only. Line numbers stay valid as long as nobody edits them;")
    print("#   re-run this script after any edit before citing line numbers.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
