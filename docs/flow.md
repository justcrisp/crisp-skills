# Where each skill lands in a delivery cycle

[`architecture.md`](architecture.md) answers **what kind of thing is lost** — three layers,
state at the bottom, the team at the top. This file answers the other question:

> **At which moment of a real delivery cycle do you reach for which skill — and what breaks
> if you don't.**

One page. No theory. If you only read one section, read [the reverse index](#3-reverse-index--start-from-the-symptom)
and work backwards from the symptom you actually have.

## 1. The map

```text
  ┌─ SPINE ────────────────────────────────────────────────────────────┐
  │ role-bootstrap · every session, every role, before anything else   │
  │ "who am I · what do I owe · what do I ship"                        │
  └────────────────────────────────────────────────────────────────────┘

  ① INHERIT ─► ② DEFINE ─► ③ DESIGN ─► ④ BUILD ─► ⑥ VERIFY ─► ⑦ REVIEW
               ▲                                              │
               └─────────────── next milestone ───────────────┘

  ⑤ HAND OVER is not a stage — it sits on every arrow above (agent-handoff)

  PARALLEL LANE — never enters the chain above
  user feedback ─► feedback-exec-governance ─► ledger ─► owner ruling ─► maybe ②
```

Three things to notice, because they are the parts people get wrong:

1. **The spine is not a stage.** `role-bootstrap` runs at the start of *every* session in
   *every* stage. It is the one skill whose absence is invisible in the output and expensive
   in the transcript.
2. **⑤ is on the arrows, not between two of them.** A handoff is a transition, not a phase.
   Any stage can be interrupted; the envelope is what survives the interruption.
3. **The loop is the point.** ⑦ feeds ②. A review that ends in a document nobody schedules
   is a report, not a process.

## 2. Stage by stage

| Stage | What is about to go wrong | Skill | What you hold afterwards |
|---|---|---|---|
| **① INHERIT** | Everyone "knows" the rules; nobody can cite one. Months of logs, no answer to "what is actually settled". | `governance-extractor`, `decision-extractor`, `team-org-review` | `rules[]` with an evidence index and a review queue · a decision ledger (✅ settled / 📋 owed / ❓ contested) · an org scorecard with the single most fatal finding |
| **② DEFINE** | Every small boundary becomes a question to the owner. A ruling is issued and then never physically reaches the repository. | `director-governance` | A ruling with a subject, a path list, a landing record, and a named person who commits it |
| **③ DESIGN** | "Asked, then did it anyway." The frozen spec is revised silently, and two versions of the same decision start to circulate. | `design-exec-governance` | Self-decisions labelled as such and open to being overturned · suspended items with a stated conflict and a resume condition |
| **④ BUILD** | "Is this mine to do?" judged wrong — which is the largest single source of rework, not lack of skill. | `dev-exec-governance` | A delivery note carrying alternatives, recommendation and rejection reasons · stop-and-report records for the three named cases |
| **⑤ HAND OVER** | Context collapse: A summarises for B, B summarises for C, and the binding constraint disappears in the middle. | `agent-handoff` | `handoff_envelope.yaml` — completed work with `do_not_redo`, remaining work with acceptance criteria, ≤5 verifiable next steps |
| **⑥ VERIFY** | "Batch one complete, all criteria passed" — and six weeks later half of it turns out never to have been merged. | `team-execution-review`, `director-governance` | A review document whose verdict comes from artefacts, not from the team's account of itself · an accepted, numbered, closed delivery |
| **⑦ REVIEW** | The same incident, for the second time, handled competently again. Nothing in the process is capable of noticing. | `team-process-improve`, `team-org-review`, `team-execution-review` | Add / subtract / replace actions, each with an owner and an expiry condition · a fresh scorecard · an execution trend |

**Two skills appear twice on purpose.** `team-execution-review` is a *gate* at ⑥ (one
milestone) and a *trend* at ⑦ (several). `governance-extractor` runs at ① to mine the
backlog of history, and again after ⑦ whenever a newly ratified rule has to be written in a
form that can be cited.

## 3. Reverse index — start from the symptom

Three tables in this repository index the same eleven skills from three different sides:
by **intent** (`README.md` §Usage), by **stage** (§2 above, mirrored in condensed form on
the README front page), by **symptom** (below).
**None of them is authoritative** — the `SKILL.md` is. If an index and a skill disagree,
the skill wins and the index is a bug.

| You notice… | Reach for | Because |
|---|---|---|
| Three months of logs, and nobody can say what is settled | `decision-extractor` | It separates ✅ settled from 📋 owed from ❓ contested, every line carrying a quote and a locator |
| Everyone cites a different version of the same rule | `governance-extractor` | A rule needs ≥2 independent pieces of evidence or it goes to a review queue instead |
| I answer the same question every week | `role-bootstrap` + that role's `*-governance` | The question is a rule that was never written in a usable form |
| The agent asked something the written rules already answered | that role's `*-governance` | Check whether the rule is *citable*. If it is not, the gap is the rule, not the agent |
| Work moved to a new session and the constraint vanished | `agent-handoff` | The envelope separates what is done from what remains, before summarising anything |
| Everything is marked "done" and I don't believe it | `team-execution-review` | Scores six dimensions from artefacts and refuses to score what it cannot evidence |
| The score is 6/10 and nobody knows whose fault that is | `team-execution-review` §3 | Attribution with six discriminating tests; `cannot attribute` is a valid answer |
| The chart reads fine, yet a role has no tool for its job | `team-org-review` | It dry-runs a real task through the roles instead of judging the prose |
| Same incident, second time | `team-process-improve` | Forces add / subtract / replace, each with a cost and an expiry condition |
| A user complaint quietly became a task | `feedback-exec-governance` | Feedback is a parallel lane: it is filed, never auto-dispatched |

## 4. Adoption order

Installing all eleven at once is the most reliable way to get nothing out of this library.
The order below follows the cost of the failure, not the elegance of the skill:

```text
Week 1   agent-handoff                    state survives a session
Week 2   decision-extractor               "did we settle this?" answered in a minute
Week 3   role-bootstrap + one *-governance the question rate drops
Later    governance-extractor · team-org-review
         team-process-improve · team-execution-review
```

The team layer runs on logs worth mining and a chart worth reviewing. On week one it
produces a beautiful report about a process that does not exist yet. Details and success
criteria: [`getting-started.md`](getting-started.md).

## 5. What this map refuses to do

- **It is a lookup, not a schedule.** Nothing here tells you to run all seven stages. Most
  weeks you run ②, ④ and ⑤.
- **It does not decide anything.** If you find yourself wanting a skill to "just decide",
  the missing piece is almost always a Layer 1 artefact — add the ledger entry, then the
  rule. See [`architecture.md`](architecture.md#why-the-boundary-between-layer-1-and-layer-2-is-where-it-is).
- **It is not the layer model.** If this file and `architecture.md` disagree about which
  layer a skill belongs to, `architecture.md` wins; this file only claims to be right about
  *timing*.
- **A stage with one skill is not under-governed.** ② and ③ carry a single skill each because
  the authority question there is narrow. A stage with four skills is not more governed —
  it is more to read.
