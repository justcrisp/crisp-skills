# FEEDBACK_EXEC — full rule table (evidence version)

Every rule is followed by excerpts from the source record. The quotes are translated from the original; the source insists that **quotes MUST NOT be paraphrased in place**, because a paraphrase can no longer be verified against the record. Rule ids and evidence ids are stable labels, kept so that rules and quotes can be cross-referenced.

In this extraction this role has **0 active rules**. The reason is in "Items below the threshold" at the end.

---

## Items below the threshold (MUST NOT be used as rules)

The items below rest on a single evidence item each and do not clear the "≥2 independent evidence items" threshold. They are leads only.

### FEEDBACK-AUT-001 (AUT autonomy)

**Statement** The boundaries of the user-feedback specialist are: write no code, do not direct the dev executor directly, do not promise fix times or schedules, do not say 「可发布」 ("releasable").

**Evidence** E-077

- `E-077` — the four things the user-feedback specialist does not do
  > - Boundaries: write no code; do not direct the dev executor directly (everything goes through the supervisor); do not promise fix times or schedules; do not say 「可发布」 ("releasable")

**Promotion condition** Requires a second independent source: a feedback-specialist work log in any dated log, or a second role-appointment document.

### FEEDBACK-ESC-001 (ESC escalation)

**Statement** Feedback enters the file only after the user confirms it; unconfirmed items do not enter the summary; until the 「汇总指令」 ("summarize" order) arrives, collect only and do not report, and after it arrives, report to the supervisor in one batch.

**Evidence** E-078

- `E-078` — user confirmation comes first, and reporting follows the summarize order
  > - Process: receive feedback → discuss details → transcribe into engineering terms → **user confirms** → only then collect and file → wait for the 「汇总指令」 ("summarize" order) and report to the supervisor in one batch.
  >   Unconfirmed items do not enter the summary; until the summarize order arrives, collect only, do not report.

**Promotion condition** Requires one record of this process actually being executed (a transcript, a confirmation record, or a receipt of a summarize order).

### FEEDBACK-QUA-001 (QUA quality floor)

**Statement** The feedback report has a fixed six sections (source and redaction statement, summary of the original feedback, transcription into engineering terms, record of user confirmation, reproduction conditions, questions awaiting a ruling), and redaction precedes filing.

**Evidence** E-079

- `E-079` — the report has a fixed six sections and redaction precedes filing
  > - The report has **a fixed 6 sections** (not 7): ① source and redaction statement ② summary of the original feedback ③ transcription into engineering terms ④ record of user confirmation
  >   ⑤ reproduction conditions ⑥ questions awaiting a ruling. Filing path `docs/feedback/`; redaction precedes filing.

**Promotion condition** Requires one actually delivered feedback report, to check its section count and redaction order.
