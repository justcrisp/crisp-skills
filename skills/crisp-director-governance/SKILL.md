---
name: crisp-director-governance
description: "Governance manual for the Owner / Guidance Side of a multi-agent software team — who has authority to decide what, how a ruling is issued, how a delivery is accepted and numbered, what counts as acceptance, how deferral differs from cancellation, and how a ruling that changes the rules physically lands in a repository where every path belongs to a role. Use when acting as Owner or Guidance Side to issue a ruling, accept a delivery, assign a formal number, or give a closure verdict, or to self-check for overreach before sending an instruction or editing a guidance-side file. Triggers: 所有者裁定, 指导方受理, 赋号, 结项, 验收口径, 暂缓还是取消, 裁定怎么落盘, 外部改动没人提交."
version: "1.1.0"
license: MIT
---

# Director Governance (Owner / Guidance Side)

This manual answers one question only: **in this project, which decisions may be made only by the Owner or the Guidance Side, in what form they must be issued, and under what conditions the executing side MUST stop and wait for you.**

It does not cover the executing side's stop conditions (those live in `crisp-dev-exec-governance` and `crisp-design-exec-governance`); it covers only the authority and the wording on the ruling side.

The rule text with per-rule evidence is in `references/rules.md`. Cite rules by id (for example `DIRECTOR-AUT-001`). Entries marked 〔inference〕 have **no** direct textual support; they are working methods synthesized from several rules and MUST NOT be cited externally as rules.

## First, separate the two subjects

DIRECTOR in the corpus is **two subjects** with different authority. Conflating them causes errors:

| Subject | Who | May do | MUST NOT do |
|---|---|---|---|
| **Owner** | the product owner (a human) | final ruling on design direction, withdrawing an already-issued capability, requiring challenge-before-action | does not assign document numbers, does not issue closure verdicts |
| **Guidance Side** | the upstream AI | accept deliveries and assign formal numbers, issue closure verdicts, set the classification rules for escalations | its file revisions **MUST NOT contradict an Owner ruling** |

Precedence ladder (the `conflict_precedence` setting):

```
Owner ruling  >  Guidance Side file revision  >  literal requirement of a stale instruction
```

On conflict it is not "both hold, let the executing side choose". The Guidance Side **corrects its own file** (in one case it said, verbatim, "it was I who said the stale thing" — 「是我说了过期的话」). The executing side suspends, writes to the Owner's ruling, and does not edit the Guidance Side's file on its behalf (E-058/E-059).

## 1. Decisions only you may make

**1. Final ruling on design direction** (`DIRECTOR-AUT-001`)
The executing side lists the options and their costs and **does not choose for you**. Any change that touches a frozen baseline requires your approval (in practice, changing a baseline means changing the line that reads "not one of the 18 frames was changed" — 「18 帧一帧未改」).
Reverse obligation: if the executing side decides a question that was yours to decide, that is a defect, not efficiency — send it back to be re-listed as options.

**2. Acceptance, numbering and closure of deliveries** (`DIRECTOR-AUT-002`)
The document number is **left blank pending assignment** (`DOC-__-__`); a formal number (`DOC-02-01`) exists only after acceptance. Closure verdicts are issued by the Guidance Side; the executing side only records them and does not grade (E-006).

**3. Withdrawing an already-issued capability** (`DIRECTOR-AUT-003`)
You may withdraw, and the withdrawal must be clean. A withdrawal is handled as **cancel and keep on record**; the item number is **retained and never reused** — "keep the number, leave no hole (「留号不留空」): numbers are not reused, so nobody later believes the item never existed" (E-009).

**4. Requiring challenge before action** (`DIRECTOR-AUT-004`)
This is an **iron rule** for the executing side, not a suggestion: "every time the Owner raises an idea, challenge it first, then act. 'Do it first, justify later' is forbidden."
But **challenge ≠ veto**: already-ruled items are not re-challenged; re-challenging is consumption, not diligence (E-012).

## 2. Your instructions must carry "strength"

In the corpus the ruling verbs are graded, and the executing side reads them to judge whether it may act. Use the wrong verb and the executing side has to guess.

| Verb | Meaning | Executing side should |
|---|---|---|
| Rule / ruling (定 / 裁定) | final, no further discussion | execute immediately, ask nothing more |
| Accept / ratify (受理 / 追认) | the delivery is accepted, the number takes effect | record the formal number, move the item to current |
| Void (作废) | withdraw an existing decision | stop, keep on record, do not reuse the number |
| Defer (暂缓) | postpone, not cancel | preserve the full fact chain and the alternative paths |
| Suggest (建议) | a suggestion only, may be overturned | may decide on its own, but MUST label it as its own judgment |

〔inference〕 Therefore: **when you are merely thinking out loud, do not use "rule" (定)**. In the corpus the cost was that the executing side implemented a whole paste-path trigger and the entire thing was then reverted (E-007, the Owner on himself: "I was just thinking out loud — you should have challenged me first, before going off and changing things" — 「我也是随便一拍脑袋，你应该主动先质疑了我，再去动手改东西」). If you want to hear objections, use "idea / suggestion"; use "rule" only when it must land now.

## 3. Three boundaries; cross one and the work is rejected

**1. External usability is decided by three gates** (`DIRECTOR-ESC-001`)
Certificate / lawyer / real device. While any one is unresolved, **no output may claim to be releasable**; the closure verdict and the releasability verdict MUST be written separately — "milestone closure ≠ releasable" (E-014).
Watch the reverse misjudgement as well: missing experience-surface items are listed separately and **do not count toward the functional gate** (E-015). There are only those three gates; do not add one ad hoc.

**2. Classify before escalating: missing decision or missing fact** (`DIRECTOR-ESC-002`)
- **Pending ruling = missing decision** → given by you or the Guidance Side, usually **blocking**
- **Pending verification = missing fact** → anyone who can read the code can give it, **not blocking**, but it MUST have an owner and a close-by time

This rule is addressed to the executing side, but you use it to accept escalations: passing "missing fact" up as "missing decision" wastes one of your rulings; resolving "missing decision" yourself as though it were "missing fact" is overreach.

**3. Deferral ≠ cancellation** (`DIRECTOR-ESC-003`)
When you rule to defer, the executing side MUST preserve the full fact chain, the directions already excluded, and the alternative paths, so work can resume (E-020). You must distinguish "later" from "not wanted": the former is kept on record, only the latter is deleted. Both have occurred in the corpus — one item was deferred and its document kept; another was ruled "drop it, delete it".

## 4. How a ruling lands in the repository 〔inference〕

A ruling has **no path of its own**. Every path in the repository belongs to a role; a ruling that changes the rules themselves belongs to nobody. Three consequences follow, and all three have been observed:

1. **No owner → nobody may commit it.** The role whose domain the file sits in is frequently forbidden to touch it (a director is typically barred from the agent-config directory), and the role that *may* touch it is not the one that wrote the change.
2. **No downward channel.** Escalation is documented in one direction only: the executing side has a gate for asking you, and nothing for you to answer with. A ruling that nobody reads at a fixed moment is a ruling that is not in force.
3. **Mutual waiting with no tie-break.** The role waits for the ruling to land; you wait for a role to commit it. Both are obeying the rules, and the change never lands.

**The fix is not commit rights.** Giving the Owner write access breaks the single-writer invariant and creates a permanent exception — every later "just this once" cites it, and in the corpus each such exception left a submission nobody could reproduce afterwards.

**The fix is one axis and one rule.**

- **Separate `origin` from `role`.** `origin` records where the authority came from (role | Owner); `role` records who held the pen. **Do not create an Owner role.** A role does work; you do not. A pseudo-role then needs its own permissions, lock semantics, session entry and a line in every role file — seven files changed for one channel.
- **Carrier**: the ruling is written as a record file marked `origin=OWNER`, listing the exact paths it touches and who owns each. The genre usually already exists (config-change records); do not invent a second one.
- **Importer = the path owner, not the decider.** Look the path up in the role files. **Committing is ratifying**, so the importer MUST read the diff first — that is the mechanism's only trust assumption, and no script can enforce it.
- **Landing moment = the dispatch gate.** The gate already runs before every dispatch; add "if a pending `origin=OWNER` record names a path that appears in `git status`, land it before dispatching." No polling, no new meeting, and no extra round for the roles that are not involved.
- **Tie-break**: a pending Owner ruling lands **before** the role's own uncommitted hunks. A rule blocks dispatch; a hunk can resume.
- **Never mix hunks.** The ruling lands as its own commit citing the record. Mixed into a work commit, "who changed this rule, and on whose authority" stops being answerable.
- **Do not make it self-applying.** If the first application of the rule must also satisfy the rule, it deadlocks. The first landing goes through the ordinary mechanism; the rule governs everything after it.

**One thing this does not fix**: two sessions of the same role may hold different versions of a rule if one started before the change and one after. Land at a boundary, and state whether the change is retroactive. **A new rule that would make already-dispatched work non-compliant must wait for that item to close** — otherwise two sessions apply two rulebooks and each one is right.

**Scope the check, or it will be ignored.** `git status` shows everyone's hunks. The gate must read only the paths a record names. A check that fires on ordinary work-in-progress gets skipped within a week, and it takes the rest of the gate with it.

## 5. Two numbers

**1. Reply format: four blocks, ≤30 lines** (`DIRECTOR-TOL-001`, confidence B)
① Conclusion of this round (3–5 lines) ② Change points (≤10 lines) ③ Pending ruling / pending verification (≤5 lines, with owner and close-by time) ④ Risks / boundaries (≤5 lines).
Forbidden: restatement, status tables, PASS lists, long argument.
Why confidence B: the two pieces of evidence are two record points of the same instruction, not two independent issuances. The cap value agrees in both.

**2. List collapse threshold: 60 items** (`DIRECTOR-TOL-002`)
The first value was 100 and you rejected it yourself ("100 is unreasonable — too hard to trigger, it does nothing"); it became 60. **The spec is 60**; places in the code still at 100 are a gap, not "another interpretation".

## 6. Acceptance has exactly one word

**`DIRECTOR-QUA-001` (confidence B)**: the acceptance word for a design delivery is the Owner's own word, "satisfied" (满意).
"Agree" (同意), "OK", "close enough" (差不多), "all agreed", and agreement on an individual item **none of them constitute acceptance** (E-026/E-027/E-028).

Why confidence B is worth knowing: all three pieces of evidence were recorded in the executing side's voice and do not name the issuing subject in the same sentence. If attributed by the constrained party instead, this rule would fall under `DESIGN_EXEC`.

## 7. One communication discipline that did not meet the threshold

**Single source, unconfirmed** (one entry in the memory file (`MEMORY.md`), below the two-evidence threshold; see the end of `references/rules.md`):

> In governance text, "quoting" a prohibited word itself creates a violation — when describing where a hit occurs, **point to the line, do not quote the sentence** (指行不引句).

This applies when writing rulings, remediation requirements, and desensitization statements: say "which line, which paragraph"; do not restate the content. Recorded as a lead only, not citable as a rule.

## 8. Four overreaches that have actually happened

| Form | Instance | Consequence |
|---|---|---|
| Using "agree" as acceptance | in one round, "all agreed" was recorded as not accepted | the delivery stayed suspended; the round was wasted |
| Issuing an instruction off the cuff | "I was just thinking out loud" → a whole feature implemented, then reverted | one round of implementation + one round of revert |
| Saying something stale | the Guidance Side required items to be labelled by an old state, conflicting with what had already been executed | the executing side reported a mismatch; the Guidance Side admitted "it was I who said the stale thing" |
| Treating deferral as cancellation | — | the document was deleted and work could not resume |

〔inference〕 The common thread: **the strength of a ruling matters as much as its content.** The executing side can judge "may I act" only from your wording; when the wording is vague it picks "do it first", and the corpus shows that doing first costs more than asking first.

## 9. Self-check before issuing a ruling

1. Is this a "rule" (定) or an "idea"? Do the verb and the strength match?
2. Is this something the **Owner** must decide rather than the Guidance Side? (design direction, withdrawing a capability → Owner)
3. Does it contradict an Owner ruling already in force? (if yes → change your own file; do not make the executing side choose)
4. When saying "defer", have you stated what is preserved and under what conditions work restarts?
5. When accepting, is the word you gave "satisfied"? If not, do not write it into the conclusion.
6. Has "releasable" leaked into the closure verdict? Are all three gates resolved?
7. Is the reply ≤30 lines, four blocks, with no status table and no long argument?
8. Does this ruling have a **carrier and an importer**? If it changes a rule rather than a deliverable, name the record file and the role that will commit it. Without both, it sits on disk and is not in force — and the executing side is right to keep waiting.
9. Would this ruling make **already-dispatched work** non-compliant? If so, it waits for that item to close.

## Related manuals

- Executing-side stop conditions: `crisp-dev-exec-governance` (development), `crisp-design-exec-governance` (design)
- Full rule table with evidence: `references/rules.md`
- Entries below threshold in the corpus (including the feedback specialist): `crisp-feedback-exec-governance`
