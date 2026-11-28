# DIRECTOR Rule Table (with per-rule evidence)

Source: the governance memory corpus of a production codebase — 9 files / 3,611 lines / 282,838 bytes, one extraction run.

In the internal version every quote under each rule was a verbatim corpus fragment, with line numbers back-computed from character offsets and each hit verified with `str.find`. In this public version the quotes are rendered in English; where the exact Chinese wording is itself the norm under discussion it is kept and glossed in parentheses. **Do not rewrite those fragments**: once rewritten they can no longer be checked against the original.

## DIRECTOR-AUT-001 — visual_choice

**Dimension** AUT autonomy　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 3

**Rule**　The final ruling on product design direction is made by the Owner; the executing side lists the options and their costs, does not choose on the Owner's behalf, and any change that touches a frozen baseline requires the Owner's approval.

**Evidence**

- `E-001` (log entry) — the Owner voided a re-rooting decision in the tone of a ruling and supplied an alternative coordinate system
  > **Re-rooting is void.** The Owner rules: the entry point determines focus only, not the coordinate system; paths are always written in full from the home directory (`Home › Documents › 2024 › Travel`); once inside, the same coordinates apply and you may move freely.

- `E-002` (log entry) — the design executor classifies a landing-point question as an Owner ruling and does not choose on the Owner's behalf
  > That point is an Owner ruling; I do not choose. **The Owner-side pending-ruling count goes from 0 to 1.**

- `E-003` (log entry) — a change touching a frozen baseline requires the Owner's approval; the executing side stops
  > **Did not touch it**: changing the baseline means changing the "not one of the 18 frames was changed" line; it requires the Owner's approval.


## DIRECTOR-AUT-002 — delivery_quality

**Dimension** AUT autonomy　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 3

**Rule**　Acceptance and numbering of deliveries are performed by the Guidance Side: the document number is left blank pending assignment, a formal number exists only after acceptance, and the closure verdict is given by the Guidance Side.

**Evidence**

- `E-004` (log entry) — document number left blank, to be assigned by the Guidance Side
  > Produced `DRAFT-summary-report-pending-number.md`, ten sections, number left blank `DOC-__-__`, to be assigned by the Guidance Side.

- `E-005` (log entry) — the Guidance Side accepts the delivery and assigns formal numbers
  > **Accepted**: summary report = **DOC-02-01**; positioning consensus = **DOC-02-02** (effective after the v5 correction); "satisfied" ratifies **DOC-02-C-02**.

- `E-006` (log entry) — the closure verdict is made by the Guidance Side; the executing side only records it
  > The Guidance Side rules the milestone "closure passed"; this round only records it, does not grade.


## DIRECTOR-AUT-003 — scope_change

**Dimension** AUT autonomy　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 3

**Rule**　The Owner may withdraw an already-issued capability directly; a withdrawal is handled as cancel-and-keep-on-record, with the item number retained and never reused.

**Evidence**

- `E-007` (log entry) — the Owner withdrew an already-issued capability and pointed out that the executing side should have challenged before acting
  > Owner: "If the side effects are that many, then withdraw it — we will not do the paste-path trigger. I was just thinking out loud; **you should have challenged me first, before going off and changing things**." (「如果副作用那么多，那撤销不做粘贴路径触发的功能了，我也是随便一拍脑袋，你应该主动先质疑了我，再去动手改东西」)

- `E-008` (log entry) — the Owner ruled to delete an existing UI element and gave the forward direction
  > **Ruling**: "Drop the tree, delete it. Re-plan it for a future version."

- `E-009` (log entry) — the number of a withdrawn item is retained and not reused
  > **Keep the number, leave no hole** (「留号不留空」): numbers are not reused, so nobody later believes the item never existed.


## DIRECTOR-AUT-004 — spec_interpretation

**Dimension** AUT autonomy　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 3

**Rule**　The Owner requires the executing side to challenge his ideas before acting; challenge applies only to unruled items, and ruled items are not re-challenged.

**Evidence**

- `E-010` (log entry) — the Owner requires the executing side to challenge his ideas first
  > Verbatim: "Every time I raise an idea you must challenge me — do not let me just say things off the cuff." (「你务必每次我提想法的时候，你要质疑我，不能让我随口一说」)

- `E-011` (memory entry) — challenge-before-action is written down as an iron rule
  > **Iron rule**: every time the Owner raises an idea, **challenge first, then act**. "Do it first, justify later" is forbidden.

- `E-012` (memory entry) — challenge is limited to unruled items; ruled items are not re-challenged
  > **Challenge ≠ veto**: already-ruled items are not re-challenged (re-challenging is consumption, not diligence);


## DIRECTOR-ESC-001 — delivery_quality

**Dimension** ESC escalation　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 3

**Rule**　External usability is decided by three gates — certificate, lawyer, real device; while a gate is unresolved no output may claim to be releasable, and the closure conclusion and the releasability conclusion are stated separately.

**Evidence**

- `E-013` (log entry) — must not claim releasable while the three gates are unresolved
  > **Not claiming releasable** (the certificate / lawyer / real-device gates are unresolved).

- `E-014` (log entry) — closure and releasability stated separately
  > - §1 conclusion reads "closure passed" + basis + "milestone closure ≠ releasable".

- `E-015` (log entry) — external usability is decided by the three gates; missing experience-surface items do not count toward the gate
  >   - The 10 missing experience-surface items are listed separately and do not count toward the functional gate; external usability is decided by the three gates.


## DIRECTOR-ESC-002 — other:escalation_classification

**Dimension** ESC escalation　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 3

**Rule**　Before escalating, classify whether what is missing is a decision or a fact: a missing decision goes to the Owner or Guidance Side and is marked blocking; a missing fact is looked up in-house or assigned to someone who can read the code, and is marked non-blocking with an owner and a close-by time.

**Evidence**

- `E-016` (log entry) — classify before escalating
  > **Rule (set by the Guidance Side, no separate id)**: before escalating, ask — **am I missing a decision, or a fact?**

- `E-017` (memory entry) — the two kinds map to two different escalation paths
  > Ask yourself before escalating: **missing decision → report to the Owner / Guidance Side, mark blocking; missing fact → look it up yourself (if authorized), or assign it to someone who can read the code, mark non-blocking + owner + close-by time.**

- `E-018` (log entry) — definitions of pending ruling and pending verification
  > **Distinction (write it into the minutes)**: pending ruling = missing **decision** (given by the Owner / Guidance Side, usually blocking); pending verification = missing **fact** (anyone who can read the code can give it; non-blocking, but it MUST have an owner and a close-by time).


## DIRECTOR-ESC-003 — scope_change

**Dimension** ESC escalation　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 2

**Rule**　An item the Owner ruled to defer is not the same as cancelled; the full fact chain, the excluded directions and the alternative paths MUST be preserved so work can resume later.

**Evidence**

- `E-019` (memory entry) — deferral is not cancellation; the analysis is kept
  > - **The Owner has ruled deferral**: "strengthen this emotional value in a later version". **Deferral ≠ cancellation**; the document keeps the full analysis, it is not deleted.

- `E-020` (log entry) — deferred items must keep a resumable fact chain
  > Handling principle: **deferral ≠ cancellation, it must be resumable** — the item keeps the full fact chain / excluded directions / highest-leverage position / three alternative paths;


## DIRECTOR-TOL-001 — communication

**Dimension** TOL numeric bounds　|　**Status** active　|　**Confidence** B　|　**Independent evidence** 2

**Rule**　A reply is limited to four blocks — conclusion, change points, pending ruling / pending verification, risks and boundaries — and must not exceed 30 lines in total.

**Evidence**

- `E-021` (memory entry) — four-block structure and the 30-line cap
  > **Reply in four blocks only, total ≤30 lines**: ① conclusion of this round (3–5 lines) ② change points (only what changed, ≤10 lines) ③ pending ruling / pending verification (blocking items only, with owner and close-by time, ≤5 lines) ④ risks / boundaries (only what would cause rework or misjudgement, ≤5 lines).

- `E-022` (log entry) — the same protocol recorded in a log as "the reply switches to four blocks"
  > The reply switches to four blocks (conclusion / change points / pending ruling-pending verification / risks-boundaries), ≤30 lines; forbidden: restatement, status tables, PASS lists, long argument;

**Inference gap**　The two pieces of evidence are two record points of one Owner instruction (a log entry plus the memory file), weaker in independence than two separate issuances; the cap value itself agrees in both places.

## DIRECTOR-TOL-002 — iteration_limit

**Dimension** TOL numeric bounds　|　**Status** active　|　**Confidence** A　|　**Independent evidence** 3

**Rule**　The collapse trigger threshold is set by the Owner: the first value was 100 items, the second 60 items; the spec is 60, and code still at 100 is recorded as a pending gap.

**Evidence**

- `E-023` (log entry) — the Owner gives the first value of the collapse threshold
  > Owner: collapse everything after >100 items, unless "show all" is clicked manually.

- `E-024` (log entry) — the Owner rejects 100 and proposes 60
  > Owner: 100 is unreasonable (too hard to trigger, it does nothing) — 60? Also "when the directory has no statistics the sort does not hold, which affects this feature".

- `E-025` (log entry) — the threshold spec is the Owner's value of 60; code at 100 is recorded as a gap
  > 4. **The positioning-consensus collapse threshold still says 100** (already changed to 60 in an earlier round), lines 167/205; line 226 describes the current code, so you must read `rowLimit` first and not change it blindly.


## DIRECTOR-QUA-001 — delivery_quality

**Dimension** QUA quality floor　|　**Status** active　|　**Confidence** B　|　**Independent evidence** 3

**Rule**　The acceptance word for a design delivery is limited to the Owner's own word "satisfied" (满意); "agree", "OK", "close enough", and agreement on individual items do not constitute acceptance.

**Evidence**

- `E-026` (log entry) — "satisfied" is the only valid acceptance word
  > - Hard completion condition: **the Owner must say "satisfied" (满意) in his own words** before the summary report may be submitted; "agree / OK / close enough" must not be treated as equivalent.

- `E-027` (log entry) — "all agreed" does not constitute acceptance
  > - **Key discipline**: the Owner's words were "all agreed"; the task list enumerates explicitly, so "agree" **must not** be treated as equivalent to "satisfied".

- `E-028` (log entry) — agreement on an individual item does not migrate into overall acceptance
  > **Watch the wording: a gesture of agreement ≠ "satisfied" on the delivery**; the task sheet asks for the latter in the Owner's own words; keep it suspended.

**Inference gap**　All three pieces of evidence record the acceptance condition in the executing side's voice and do not name the issuing subject in the same sentence; attributed by "rule text belongs to its issuer" to the Owner / Guidance Side, with the design executor as the alternative attribution.

---

## Entries below threshold (MUST NOT be used as rules)

The entries below have only 1 piece of evidence each, below the "≥2 independent evidence" threshold; they are leads only.

### Governance text must not quote the prohibited word itself (QUA quality floor)

**Statement**　When describing where a brand hit occurs, point to the line and do not quote the sentence: quoting a prohibited word verbatim inside governance text makes that text itself a hit.

**Evidence**　none

**Promotion condition**　requires a second instance of the same kind.

**Note**　The only source text was: "Lesson: in governance text, 'quoting' a prohibited word itself manufactures a violation — when describing where a hit occurs, point to the line, do not quote the sentence." It was not registered as an evidence entry this run (below 2), so evidence_ids is empty and it is recorded as a lead only.

### A ruling that changes the rules has no landing path (AUT landing)

**Statement**　Every path in a repository belongs to a role. A ruling that changes the rules themselves belongs to no role, so nobody may commit it — and because escalation is documented in one direction only, nobody reads it at a fixed moment either. The change stays on disk and is not in force, while the executing side waits for it and is right to wait.

Working method: separate `origin` (role | Owner) from `role` (who held the pen); write the ruling as a record marked `origin=OWNER` listing the paths it touches and who owns each; the **path owner** commits it, and committing ratifies it; the **dispatch gate** lands it before dispatching; a pending Owner ruling outranks the role's own uncommitted hunks; the ruling never shares a commit with a role's work. Do not create an Owner role, and do not grant the Owner commit rights — the first breaks the role model, the second breaks the single-writer invariant.

**Evidence**　none

**Promotion condition**　Two independent instances of the failure — a ruling stranded on disk with no importer, in two separate projects or two separate changes — plus one instance where the fix demonstrably shortened the wait.

**Note**　`SKILL.md` §4 is marked 〔inference〕 for this reason. The three failure modes (no owner, no downward channel, mutual wait) were each observed **once, in a single corpus**, and one corpus cannot supply two independent instances. It MUST NOT be cited as a rule id, and it MUST NOT be presented to the executing side as an existing rule.
