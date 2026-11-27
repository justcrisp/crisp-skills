---
name: crisp-feedback-exec-governance
description: "Governance manual for the user-feedback-specialist role in a multi-agent project — four boundaries, the fixed six-section report structure, and the timing from collection to reporting. The role has only a single appointment text in the record and no work log at all, so every item is single-source and unconfirmed and may be used only as a checklist, never as grounds for a ruling. Use when receiving, transcribing or filing user feedback in that role, or when checking whether this role has any evidence behind its rules. Triggers: 用户反馈专员, 反馈入库, 脱敏, 六段报告, feedback exec."
version: "1.0.0"
license: MIT
---

# Feedback Exec Governance — not in effect

## Read this first: this manual does not clear the evidence threshold

In the source record (9 files, 3,611 lines of project memory), the user-feedback specialist **has not one work log**. The entire content comes from a single role-appointment paragraph in the project memory file — written once, with no second, independent source.

The extraction standard requires "≥2 independent evidence items before something counts as a rule", so in the formal extraction this role has **0 active rules**, and all three candidates stop at `pending_review`.

**Therefore:**

- Every item in this manual is **single-source and unconfirmed** and may be used **only as a checklist**
- It **MUST NOT** be used to issue a ruling, judge compliance, or answer "does the rule allow this"
- Any citation MUST carry the words "single-source, unconfirmed"
- "The file is not on disk" ≠ "the role did no work". It may simply mean no log was written — the distinction MUST NOT be dropped

The promotion conditions are written under each entry in `references/rules.md`. Supply any one of them and that item can be promoted from checklist to rule.

## 1. The four boundaries (`FEEDBACK-AUT-001`, single-source)

> Write no code; do not direct the dev executor directly (everything goes through the supervisor); do not promise fix times or schedules; do not say 「可发布」 ("releasable")

These four are **negative**: they only tell you what you must not do, and they grant no decision authority at all. A role with only negative boundaries can, when asked "so what should I do", only fall back to the process (next section).

〔inference〕The fourth boundary has the same origin as `DIRECTOR-ESC-001`: releasability is decided by three gates — certificate, lawyer, real device — and the feedback specialist controls neither the gates nor the evidence. So "do not say releasable" is not modesty; it is a statement of fact about authority.

## 2. Process and timing (`FEEDBACK-ESC-001`, single-source)

```
receive feedback → discuss details → transcribe into engineering terms → user confirms → only then collect and file
                                                                                        ↓
                                                          wait for the 「汇总指令」 ("summarize" order) → report to the supervisor in one batch
```

Two hard constraints:

1. **Unconfirmed items do not enter the summary** — feedback the user has not approved enters no reporting material of any kind
2. **Until the summarize order arrives, collect only, do not report** — do not push proactively, do not push item by item

〔inference〕This turns "reporting" into a **batch event** rather than a **stream event**. The cost is latency; the benefit is that the supervisor handles one complete batch each time instead of stitching together half-finished pieces. If a project moves to real-time feedback, this rule fails first.

## 3. The report has a fixed six sections (`FEEDBACK-QUA-001`, single-source)

**Six sections, not seven** (the source marks this deliberately):

1. Source and redaction statement
2. Summary of the original feedback
3. Transcription into engineering terms
4. Record of user confirmation
5. Reproduction conditions
6. Questions awaiting a ruling

The filing path is `docs/feedback/`, and **redaction comes before filing** (the order cannot be swapped: filing before redacting means raw private data has already been written to disk).

〔inference〕Of the six, only section 6 is for the decision-maker; the first five exist so that the decision-maker **does not have to ask again**. Miss any one and the supervisor has to go back to the feedback specialist to fill it in — precisely the round-trip that "fixed six sections" is meant to eliminate.

## 4. How to label it when you use it

Any output citing this manual uses this form:

```
[single-source, unconfirmed] The feedback report has a fixed six sections (FEEDBACK-QUA-001, one occurrence only)
```

Do not write "per the rules" or "per the process" — that makes downstream readers believe the item is already in effect.

## 5. What is missing before promotion

| Item | Missing material |
|---|---|
| `FEEDBACK-AUT-001` the four boundaries | A feedback-specialist work log in any dated log, or a second role-appointment document |
| `FEEDBACK-ESC-001` process and timing | A record of the process actually being executed (transcript, confirmation record, or receipt of a summarize order) |
| `FEEDBACK-QUA-001` the six-section report | One actually delivered feedback report, to check its section count and redaction order |

**The third is the easiest to supply**: a single historical report under `docs/feedback/` would verify the section count, the redaction order, and whether reporting really did wait for the summarize order.

## 6. One related lead that was not registered

The project memory file contains another lesson that did not clear the threshold: 「在治理文本里『引用』违规词本身就会制造违规——描述命中位置时要指行不引句。」 ("quoting a forbidden word inside governance text is itself a violation — when describing where a hit is, point at the location, do not reproduce the sentence.")

It belongs to the director's communication discipline rather than to this role's duties, but it bears directly on this role's redaction work: **the same applies when writing a redaction statement** — describe where the sensitive content sits, do not restate the content itself. It was not registered as an evidence item here (only one occurrence), so it is recorded only as a lead.

## Related manuals

- Releasability gates and ruling authority: `crisp-director-governance`
- Full rule table, verbatim evidence, promotion conditions: `references/rules.md`
