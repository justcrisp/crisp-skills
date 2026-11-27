---
name: crisp-decision-extractor
description: >
  Turn dated work logs, meeting notes, or agent session journals into a decision
  log — extracting what was decided (✅), what is still owed (📋), and what is
  still contested (❓) over a date range. Use when handing a project to a new
  owner and the decision state matters more than a narrative summary, or when
  auditing whether an existing decision record is complete. Triggers:
  "把日志整理成决策日志" ("turn the logs into a decision log"),
  "这几天定了什么、还欠什么" ("what got settled these days, what is still owed"),
  "decision log", "what was decided", "handover summary".
version: "1.0.0"
license: MIT
---

# Decision Extractor

## Overview

Turn a pile of dated logs into one page that answers three questions: what was
settled, what is still owed, and what is still contested. The output is a
**ledger, not a summary** — every line carries a verbatim quote and a line
locator, so a reader can re-run the check instead of trusting the prose.

The hard part is not reading the logs. It is resisting the urge to fill gaps:
inventing a deadline the log never gave, an owner nobody named, or a decision
that was only a suggestion.

## When to use

- Turning daily logs into a decision log for a date range.
- Preparing a handover where the new owner needs the decision state, not a story.
- Auditing an existing decision record for completeness and traceability.
- Answering "what was decided, what is owed, what is still open" after a long
  multi-session stretch of work.

Not for: summarizing a single conversation, writing a project narrative, or
extracting reusable governance rules (that is a different artifact — rules need
repeated independent evidence, a decision log does not).

## Workflow

### Step 1 — Locate the log set

Find the dated files. Common locations, in order of likelihood:

```
<project>/<agent-runtime>/memory/YYYY-MM-DD.md
<project>/docs/**, <project>/logs/**, <project>/notes/**
```

`<agent-runtime>` stands for the dot-directory the agent runtime uses for its
per-session memory. Runtimes do not all use the same directory name, and more
than one such directory can exist side by side — check every one of them before
concluding the logs are absent. If the expected path is empty, search before
concluding the logs do not exist; a "no input" conclusion is usually a
search-scope error.

Choose the window (default: the 3–5 most recent files) and **state the exact
window in the output header**. Never let the reader assume "recent days" means
what you picked.

### Step 2 — Size the job before reading

Run the inventory script instead of guessing:

```bash
python3 scripts/collect_logs.py <log_dir> --days 5
```

It prints line counts, byte sizes, an estimated token count, and a chunk plan.
A single daily log routinely exceeds the Read tool's cap and fails outright —
that failure costs a whole round trip. Any file above roughly 15k tokens must be
read in explicit windows (`offset` + `limit`), not in one shot.

### Step 3 — Read whole windows

Read every window completely. Do not grep-only: decisions hide in prose, and the
reasoning that makes a decision reusable is rarely on a keyword line. When a file
is chunked, read all chunks in order before classifying — a decision opened in
one chunk is often resolved in the next.

### Step 4 — Classify into three buckets

For each paragraph ask, in order:

1. Did someone with authority settle it? → **✅**
2. Does someone now owe an action or a verification? → **📋**
3. Are two positions still unreconciled? → **❓**

Then apply the boundary cases in `references/extraction-rules.md`. The four that
cause the most damage:

- **A question mark is not a decision.** 「60？」 ("60?") is a proposal; extract
  the resolution that follows, and cite both lines.
- **Suggestions never enter ✅** unless someone accepted them. 建议 / 倾向 / 我拟
  ("suggested" / "leaning toward" / "I would draft") are not rulings.
- **Closed disputes stay in ❓** with `Status: closed` — in a Chinese source log
  the line reads 当前状态：已关闭 ("current status: closed"). Deleting them
  produces a log that looks calm and teaches nothing.
- **Declining to decide is a decision.** 暂缓 / 只登记不处置 ("deferred" /
  "record only, take no action") are deliberate governance acts; put them in ✅
  with the reason, or a later reader will helpfully decide them.

### Step 5 — Attribute honestly

| Field | Use it only when | Otherwise write |
|---|---|---|
| Owner | the log names a role or person | `unspecified` |
| Due | the log gives a date | `no date given (trigger: …)` |

Trigger conditions (`进入开发实现前` — "before entering development"; `下次术语单` —
"the next terminology ticket") are not deadlines, but they are the useful part —
keep them verbatim. If the user explicitly wants proposed deadlines, put them in
a separate section labelled 「提取员拟定，非原文」 ("drafted by the extractor, not
in the source").

### Step 6 — Write the log

Copy `assets/decision-log-template.md` and fill it. Default destination:

```
out/decision-log-YYYYMMDD.md        # YYYYMMDD = run date, not log date
```

If the file already exists, do not silently overwrite — append a `## Revision`
section or ask. Every entry needs at least one 「」 quote and one
`〔file.md Lnn〕` locator.

### Step 7 — Verify, then report

```bash
python3 scripts/verify_locators.py out/decision-log-YYYYMMDD.md <log_dir>
```

This re-reads the sources and confirms each locator resolves and each quote
actually appears near the cited line. Target **0 FAIL**; fix the citation, never
reword the quote to match. Then report:

- counts per bucket, and the verification result (`54/54 verified`);
- the exact window covered;
- **what was excluded and why** — exclusion transparency is part of the
  deliverable, since a reader cannot judge coverage they cannot see.

## Hard rules

- **Never invent a deadline, an owner, or a decision.** An empty field is honest;
  a filled-in guess is indistinguishable from an extracted fact.
- **Never paraphrase inside 「」.** Ellipsis for omission only.
- **Never merge decisions into a principle** unless the log did so itself. This
  is a ledger.
- **Never judge the decisions.** No "good call", no best practices, no
  recommendations unless asked.
- **Never cite a line number measured before your last edit to the source.**
  Re-measure after any edit.

## Resources

- `scripts/collect_logs.py` — inventory + chunk plan; run before reading.
- `scripts/verify_locators.py` — locator/quote gate; run before reporting.
- `references/extraction-rules.md` — bucket tests, boundary cases, worked
  examples, exclusion policy. Load when classification is ambiguous.
- `assets/decision-log-template.md` — output skeleton.
