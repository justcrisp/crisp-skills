# Extraction rules

Judgment calls that decide whether a decision log is trustworthy. Read this
before classifying anything; the bucket tests alone will not save you.

Where a source log is written in Chinese, the Chinese wording is kept below with
an English gloss, because the signal words are what you actually match against.

---

## 0. The failure mode that matters

Not "missed a decision" — **fabrication**. Three shapes, all of which read as
confident prose and all of which are wrong:

| Shape | Looks like | Why it happens |
|---|---|---|
| Invented deadline | 「Due: 2026-01-31」 | The log said 下次术语单 ("the next terminology ticket"). Filling in a date feels helpful. |
| Invented owner | 「Owner: development executor」 | The log said 未指定 ("unspecified"). The role was mentioned nearby. |
| Invented decision | 「Decision: adopt option A」 | The log said 建议 A / 倾向 A / 待裁决 ("suggested A" / "leaning toward A" / "pending a ruling"). |

A reader cannot tell a fabricated line from an extracted one. That asymmetry is
why every entry needs a locator that a script can check.

---

## 1. Bucket tests

Ask three questions of each paragraph, in order:

1. **Did someone with authority settle it?** → ✅
2. **Does someone now owe an action or a verification?** → 📋
3. **Are two positions still unreconciled?** → ❓

A paragraph can answer more than one (see §3.3). A paragraph that answers none
is narration — skip it.

### Signal words

| Bucket | Positive | Do not include |
|---|---|---|
| ✅ | 定 (settled) / 裁定 (ruled) / 裁决 (adjudicated) / 取 X (choose X) / 采纳 (adopted) / 作废 (voided) / 取消 (cancelled) / 退役 (retired) / 追认 (ratified after the fact) / 定名 (named) / 已关闭 (closed) | 建议 (suggested) / 倾向 (leaning toward) / 拟 (intends to) / 我推荐 (I recommend) / 待裁决 (pending a ruling) / ？ (a question mark) |
| 📋 | 待裁决 (pending a ruling) / 待核对 (pending verification) / 待办 (to do) / 下次××单 (the next ×× ticket) / 归属 (attribution) / 登记 (recorded) / 未改 (not changed) / 未做 (not done) / 待入库 (pending intake) / 阻塞 (blocked) / 仍开放 (still open) | 已完成的动作 (an action already completed) |
| ❓ | 相抵 (in conflict) / 冲突 (conflict) / 矛盾 (contradiction) / 未定 (unsettled) / 两种可能 (two possibilities) / 判据不在我手里 (the criterion is not mine to apply) / 反例 (counter-example) | 已有裁决的争论 (a dispute that already has a ruling — it still goes in ❓, see §3.2) |

---

## 2. Worked examples

### 2.1 A question mark is not a decision

Log line: `100 不合理（太难触发、起不到作用），60？` — "100 is unreasonable (too
hard to trigger, serves no purpose), 60?"

This is the owner *proposing*, not deciding. Two paragraphs later the resolution
appears: `仍采纳常量，但定义改为"条目数上限"，屏数只是舒适档近似` — "the constant is
still adopted, but its definition becomes 'an upper bound on item count'; screen
count is only a comfort-tier approximation".

**Extract the resolution, cite both lines.** If you cite only the question, the
log claims a decision the source never made.

### 2.2 A closed item can be a decision

Log line: `核对结论：跨重启仍可撤。证据链：manifest 落 … 全文件无启动/退出清理。` —
"verification result: still undoable across restarts. Evidence chain: manifest
written … no startup/shutdown cleanup anywhere in the file."

Reads like a todo ("待核对项-01", verification item 01) but it is a **closed
verification** — the fact was established and it forced a wording change. It
belongs in ✅ with the evidence chain, because the evidence is what makes the
closure credible.

### 2.3 A closed dispute still belongs in ❓

Owner: 「这不是让你选读法的问题，是我说了过期的话。」 — "This is not a question of
you choosing a reading; I said something that had expired."

Two positions had collided (an instruction demanded marking three sections
"pending"; those sections were already settled). It resolved. It still goes
under ❓ with `Status: closed`, because:

- the reader needs to know the sections were *contested*, not merely decided;
- the reasoning (`把是非问题写成选择题，会让下一个人以为两边都成立` — "framing a
  right/wrong question as a multiple choice makes the next person think both
  sides hold") is the reusable part, and it only makes sense as a dispute.

Deleting resolved disputes produces a log that looks calm and teaches nothing.

---

## 3. Boundary cases that actually bite

### 3.1 建议 / 倾向 / 我拟 ("suggested" / "leaning toward" / "I would draft") ≠ a decision
Advisory language never becomes ✅ unless someone accepted it. 「全按建议走」
("proceed entirely as suggested") is acceptance; 「建议按 A 走」 ("suggested we go
with A") alone is not.

### 3.2 Closed disputes stay in ❓
See §2.3. Rule: if two positions ever collided, it is a ❓ entry with a status
field, even when the status is 已关闭 ("closed").

### 3.3 One event, two buckets
A decision can create work. 「清理去向改隔离区」 ("change the cleanup destination to
the quarantine area") is a ✅; 「S4 从"全部可还原"变成"部分可还原"，两行要逐类给出」
("S4 moves from 'fully restorable' to 'partially restorable'; the two lines must
be given per category") is the 📋 it produced. Write both and cross-reference
("see Decision 3") rather than merging — merging hides that the work is
outstanding.

### 3.4 「不裁决」("declining to rule") is a decision
`暂缓` (deferred) / `不自行裁决` (not ruling on one's own authority) /
`只登记不处置` (record only, take no action) are deliberate governance acts, not
gaps. Put them in ✅ and keep the reason. A later reader who sees only the gap
will "helpfully" decide it.

### 3.5 补全连带落点 ≠ 新裁决 (completing a consequence ≠ a new ruling)
Logs often label a change as 补全旧决定 (completing an earlier decision) or
连带结论 (a consequential conclusion). Preserve the label — it tells the reader
whether authority was exercised or a consequence was followed. Flattening both
into "decision" inflates the record.

### 3.6 Record reversals with their reasons
`撤销 ⌘V 粘贴路径` ("revert the ⌘V paste path") matters less than *why*
(「用一个高频低意图的键绑一个低频高后果的动作，交换比是反的」 — "binding a
low-frequency, high-consequence action to a high-frequency, low-intent key
inverts the trade"). The reason is what prevents the same idea from being
re-proposed. Also record the reversal handling: 取消并留档 (cancel and keep on
record) vs 静默删除 (silently delete).

### 3.7 Status lines are not decisions
`所有者侧待裁决 0 项` ("zero items pending a ruling on the owner side") is a
state, not a ruling. Skip it, or use it only to confirm a batch closed.

---

## 4. Attribution

| Field | Rule | When absent |
|---|---|---|
| Owner | Only if the log names a role or person | `unspecified` |
| Due | Only if the log gives a date | `no date given (trigger: …)` |

Trigger conditions are not deadlines, but they are the useful part — preserve
them: `进入开发实现前` ("before entering development") / `下次术语单` ("the next
terminology ticket") / `下次截图任务单` ("the next screenshot task ticket") /
`下一张视觉单` ("the next visual ticket").

Never upgrade "should be done before release" into a date. If the user wants
proposed deadlines, produce them in a **separate, clearly labelled** section
(「提取员拟定，非原文」 — "drafted by the extractor, not in the source").

---

## 5. Quoting and locators

- Quote verbatim inside 「」. `…` marks omission only, never rewording.
- Keep the source's own emphasis (`**…**`) or drop it consistently; the verifier
  normalizes both.
- Locator format: `〔file.md L123〕` or `〔file.md L123-145〕`.
- **Minimum one quote per claim.** Claims spanning days get one locator each.

### Line numbers go stale
Numbers are stable only while the source is append-only. They break the moment
anyone edits the file — including you, mid-task. If you edited the source after
citing it, re-measure every locator.

In prose that will keep changing, cite the section (`§4.7.4`), not the line. In a
frozen snapshot like a decision log, lines are correct *because* they pin a
moment — that is the whole point of shipping a verifier alongside.

---

## 6. What to exclude

- **Technical pitfalls**, unless they produced a ruling. `Go toolchain missing`
  is normally noise; it is kept here only because it is the reason a still-open
  item remains open — the pitfall *is* the blocker.
- **Narration** ("this round did X, checks passed") with no decision behind it.
- **Repeated restatements**: one entry, multiple locators, not three entries.
- **Your own opinion.** No "this was the right call". No best practices. If the
  source judged something, quote the judgment; do not add one.

---

## 7. Merge vs separate

Do not synthesize N decisions into one principle unless the log did it itself.
The deliverable is a **ledger**: each row answers "who settled what, when, with
what words". Synthesis belongs in a different artifact.

Exception: the same decision restated on several days → one entry, several
locators, and note the earliest authoritative statement.

---

## 8. Output discipline

- `YYYYMMDD` in the filename = **run date**, not the log date.
- If the target file exists, do not silently overwrite: append a `## Revision`
  section or ask.
- Report the counts and **what you excluded and why**. Exclusion transparency is
  part of the deliverable — a reader who cannot see the cut cannot judge the
  coverage.

---

## 9. Verification gate

Run `scripts/verify_locators.py <log.md> <log_dir>`. Target: **0 FAIL**.

- `FAIL` = stale line number or mispaired quote. Fix the citation; never reword
  the quote to match.
- `SKIP` = quote too short to be evidence (under 4 chars after normalization).
  A few are tolerable; many means your quotes are not actually quoting.

Report the pass count in the final message. "54/54 verified" is a claim the
reader can re-run; "all checked" is not.
