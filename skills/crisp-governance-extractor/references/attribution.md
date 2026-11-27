# Attribution and Scope Rules

Two judgement calls decide the whole output shape. Both are **not** derivable from the
logs — they are editorial choices. State them explicitly in `run.assumptions_used` and
register them in `review_handoff` the first time a workspace runs.

## 1. Scope: what counts as a governance signal

Multi-agent project logs are dense with rules. Almost every section carries a
"design convention", a "criterion", or a "lesson". Collecting all of them buries
the governance signal under engineering trivia.

**Include** — anything that answers one of these:

- Who has the authority to decide what
- Where the boundary of a role's discretion sits
- How a disagreement was resolved, and on what basis
- What gets escalated, and to whom
- When work must stop instead of proceed
- Whether a decision is a new ruling or a consequence of an earlier one

**Exclude** — unless the item directly caused a rule or a ruling:

- Platform quirks: shell quoting, UI framework gotchas, CLI flag behaviour
- Performance numbers with no boundary attached
- Debugging narratives that end in "fixed it"

**Calibration** (measured on a real 8-day, 3,344-line corpus): governance-only scope
yielded **42 items**; including technical criteria would have yielded **150+**. A 3.5×
difference in volume with no gain in governance signal.

## 2. Attribution: which role file a segment belongs to

The same paragraph usually involves several roles — *the owner ruled X, the executor then
did Y*. Two defensible criteria exist. Pick one, declare it, and stay consistent; switching
mid-run produces a corpus nobody can aggregate.

### Criterion A — by actor (default)

Attribute by **who is the subject of the sentence**.

| Subject | File |
|---|---|
| Issues rules, rules on disputes, accepts deliverables, assigns numbers | `01_director` |
| Changes code, fixes defects, discovers a conflict, stops and escalates | `02_develop_executor` |
| Carries out design rulings, parks contradictions, runs pre-action questioning | `03_design_executor` |
| Triages user feedback, transcribes, prioritises | `04_user_feedback_executor` |

### Criterion B — by constrained party

Attribute by **whom the rule governs**. A communication protocol that binds every executor
would be copied into every executor file.

### How the two diverge

A rule issued by the owner and binding everyone:

- A → `01_director` only; executors keep only "how I complied" records.
- B → `01_director` plus one copy per executor file.

Neither is wrong. A keeps the rule in one place and avoids four near-duplicates that will
drift. B answers "what applies to me" without a lookup. **A is the default** because
duplicated rules drift, and a drifted rule is worse than a distant one.

### The hybrid that actually works

Split by what the sentence *is*, not who it mentions:

- The **rule body** (what is mandated, and why) → `01_director`.
- The **compliance record** (what this role did about it, what it cost) → that role's file.

Mark both with the same `subject_key` so they can be joined later.

## 3. Ambiguity: park it, do not guess

Attribute to `review_handoff` when:

- The paragraph has no clear subject (passive voice, collective "we")
- Two roles co-authored the outcome and the log does not say who decided
- The segment is a rule *body* but is recorded only in an executor's voice

Record the alternative attribution alongside, so a reviewer can flip it without re-reading
the log. A wrong attribution that looks confident is worse than a parked one.

## 4. Empty role slots

A role with zero material in the window is a **finding**, not a gap to fill.

Write an explicit empty-slot record: what was searched, what the absence means, and what
would be needed to fill it. Distinguish carefully:

- "the role's output directory does not exist" ≠ "the role did nothing"
- "no log line matches this role" ≠ "this role was inactive"

The first of each pair is a fact about files. The second is an inference about behaviour.
Only the first may be stated.

Never synthesise a plausible entry to make the corpus look complete. An empty slot with a
stated reason is usable; a fabricated slot poisons every downstream count.

## 5. Role markers in practice

Signals that reliably identify each role in agent-written logs:

| Role | Markers |
|---|---|
| Director | 裁定 (ruled) / 受理 (accepted a deliverable) / 追认 (ratified) / 编号 (assigned a number) / 治理动作 (governance action), plus corrections of its own earlier wording |
| Develop executor | commit hashes, test counts, `rc=` codes, 停下未修 ("stopped, not fixed") / 待裁定 ("pending a ruling") |
| Design executor | 三问 ("the three questions") / 相抵 ("in conflict") / 待裁决 ("pending adjudication") / 所有者原话 ("the owner's verbatim words"), plus explicit retraction of its own drafts |
| Feedback executor | user quotes, transcription steps, confirmation records |

If a segment carries markers of two roles, that is the ambiguity case in §3 — park it.
