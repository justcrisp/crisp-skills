#!/usr/bin/env python3
"""Verify that every 〔file Lnn〕 locator in a decision log actually resolves.

A decision log is only worth reading if each claim can be traced back. This
script re-reads the source logs and checks, for every locator, that the quoted
text really appears near the cited line. It catches the two failure modes that
matter:

  1. stale line numbers (someone edited the source after the citation was written)
  2. mispaired quote/locator (a quote pasted next to the wrong line number)

Usage:
    python3 verify_locators.py <decision-log.md> <log_dir> [-v]

Exit code 0 = all locators pass, 1 = at least one FAIL, 2 = bad input.
"""

import argparse
import os
import re
import sys

LOCATOR_RE = re.compile(r"〔\s*([^〕\s]+?\.md)\s*L(\d+)(?:\s*[-–]\s*L?(\d+))?\s*〕")
QUOTE_RE = re.compile(r"「([^「」]*)」")
SEG_SPLIT = re.compile(r"[；;]")
STRIP_CHARS = set(" \t\u3000*`_>|「」『』")


def normalize(text):
    return "".join(ch for ch in text if ch not in STRIP_CHARS)


def fragments_of(text):
    """Quoted fragments worth checking; falls back to the raw text.

    Chinese is dense: a 4-char fragment (e.g. 一键取回, "one-key restore") is a
    meaningful signature, so the floor is 4, not 6. Fragments that short are
    matched exactly only.
    """
    frags = [normalize(m) for m in QUOTE_RE.findall(text)]
    frags = [f for f in frags if len(f) >= 4]
    if frags:
        return frags
    raw = normalize(text)
    return [raw] if len(raw) >= 4 else []


def window_text(lines, start, end, pad=4):
    lo = max(1, start - pad)
    hi = min(len(lines), end + pad)
    return normalize("\n".join(lines[lo - 1:hi]))


def fragment_matches(frag, hay):
    if frag in hay:
        return True
    # Tolerate ellipsis / trimmed quotes: any 12-char slice landing in the source.
    if len(frag) >= 12:
        for i in range(0, len(frag) - 12 + 1):
            if frag[i:i + 12] in hay:
                return True
    return False


def segment_for(line, pos):
    """The ；-delimited segment containing character offset pos.

    Pairing by segment (not by 'last quote on the line') is what makes
    multi-locator lines work: > 「A」〔f L1〕；「B」〔f L2〕 pairs A→L1, B→L2.
    """
    start = 0
    for m in SEG_SPLIT.finditer(line):
        if m.start() >= pos:
            break
        start = m.end()
    end = len(line)
    for m in SEG_SPLIT.finditer(line, pos):
        end = m.start()
        break
    return line[start:end]


def quote_before(line, pos):
    """The 「...」 that ends immediately before offset pos (skipping 〔...〕 and spaces).

    Locators follow the quote they support, so this is the primary pairing rule.
    Walking back from the closing 」 with depth counting handles nesting, which
    ；-splitting cannot (quotes routinely contain semicolons).
    """
    i = pos - 1
    while True:
        while i >= 0 and line[i] in " \u3000":
            i -= 1
        if i >= 0 and line[i] == "〕":
            j = line.rfind("〔", 0, i)
            if j == -1:
                return None
            i = j - 1
            continue
        break
    if i < 0 or line[i] != "」":
        return None
    depth = 0
    for k in range(i, -1, -1):
        ch = line[k]
        if ch == "」":
            depth += 1
        elif ch == "「":
            depth -= 1
            if depth == 0:
                return line[k:i + 1]
    return None


def collect_entries(md_text):
    """Pair each locator with the quote text that supports it.

    Resolution order, most to least precise:
      1. the quote that ends just before the locator (handles nesting)
      2. the ；-delimited segment holding the locator, if it has a quote
      3. the quote block directly above (locator on its own line)
      4. the whole line
    """
    entries = []
    buffer = []
    for lineno, line in enumerate(md_text.splitlines(), 1):
        is_quote_line = line.lstrip().startswith(">")

        if "〔" in line:
            for m in LOCATOR_RE.finditer(line):
                cand = quote_before(line, m.start())
                if cand is None:
                    seg = LOCATOR_RE.sub("", segment_for(line, m.start()))
                    if QUOTE_RE.findall(seg):
                        cand = seg
                    elif buffer:
                        cand = LOCATOR_RE.sub("", "\n".join(buffer))
                    else:
                        cand = LOCATOR_RE.sub("", line)
                entries.append({
                    "md_line": lineno,
                    "file": m.group(1),
                    "start": int(m.group(2)),
                    "end": int(m.group(3)) if m.group(3) else int(m.group(2)),
                    "text": cand,
                })

        if is_quote_line:
            buffer.append(line)
        else:
            buffer = []
    return entries


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("decision_log")
    ap.add_argument("log_dir")
    ap.add_argument("-v", "--verbose", action="store_true")
    args = ap.parse_args()

    for path in (args.decision_log, args.log_dir):
        if not os.path.exists(path):
            print(f"ERROR: missing {path}", file=sys.stderr)
            return 2

    with open(args.decision_log, "r", encoding="utf-8") as fh:
        md = fh.read()

    entries = collect_entries(md)
    if not entries:
        print("ERROR: no 〔file Lnn〕 locators found", file=sys.stderr)
        return 2

    cache = {}
    ok = fail = skip = 0
    failures = []

    for e in entries:
        src_path = os.path.join(args.log_dir, e["file"])
        if src_path not in cache:
            if not os.path.isfile(src_path):
                cache[src_path] = None
            else:
                with open(src_path, "r", encoding="utf-8", errors="replace") as fh:
                    cache[src_path] = fh.read().splitlines()

        lines = cache[src_path]
        if lines is None:
            fail += 1
            failures.append((e, "source file not found"))
            continue
        if e["start"] > len(lines) or e["end"] < e["start"]:
            fail += 1
            failures.append((e, f"line range {e['start']}-{e['end']} outside file ({len(lines)} lines)"))
            continue

        frags = fragments_of(e["text"])
        if not frags:
            skip += 1
            if args.verbose:
                print(f"SKIP  L{e['md_line']} → {e['file']} L{e['start']}  (no quotable text)")
            continue

        hay = window_text(lines, e["start"], e["end"])
        hits = sum(1 for f in frags if fragment_matches(f, hay))
        ratio = hits / len(frags)

        if ratio >= 0.5:
            ok += 1
            if args.verbose:
                print(f"OK    L{e['md_line']} → {e['file']} L{e['start']}  ({hits}/{len(frags)} fragments)")
        else:
            fail += 1
            sample = frags[0][:40]
            failures.append((e, f"quote not found near L{e['start']} ({hits}/{len(frags)}); starts: {sample}"))

    print(f"locators: {len(entries)}   OK: {ok}   FAIL: {fail}   SKIP: {skip}")
    if failures:
        print("\nFAILURES")
        for e, why in failures:
            print(f"  decision-log L{e['md_line']} → {e['file']} L{e['start']}: {why}")
        print("\nFix: re-read the source, correct the line number or the quote.")
        print("Do not 'fix' a quote by paraphrasing it to match the log.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
