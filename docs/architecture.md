# Architecture

## Three layers, one direction

The library is organised by **what kind of thing is being lost**, not by which agent is
talking. State flows down; rules flow up.

```text
        ┌─────────────────────────────────────────────────────────┐
        │  Layer 3 · The team                                     │
        │  team-org-review team-process-improve execution-review  │
        │  "chart sound?"  "process rotting?"  "how did we do?"   │
        └───────────────▲─────────────────────────┬───────────────┘
                        │ observations            │ org changes
        ┌───────────────┴─────────────────────────▼───────────────┐
        │  Layer 2 · Roles                                        │
        │  role-bootstrap                                         │
        │  director · dev-exec · design-exec · feedback-exec      │
        │  "what may I decide, and when must I stop?"             │
        └───────────────▲─────────────────────────┬───────────────┘
                        │ rule citations          │ artifacts
        ┌───────────────┴─────────────────────────▼───────────────┐
        │  Layer 1 · State                                        │
        │  agent-handoff · decision-extractor                     │
        │  governance-extractor                                   │
        │  envelope · ledger · rules + evidence                   │
        └─────────────────────────────────────────────────────────┘
```

**Read it upwards as evidence, downwards as authority.**

- Layer 1 produces artifacts with provenance. Nothing in it decides anything.
- Layer 2 consumes those artifacts as the basis for acting within a role.
- Layer 3 observes Layer 2's behaviour and proposes changes to the chart or the process —
  which then becomes Layer 2 rules again.

The loop matters: a library that only flows downwards becomes a rule set nobody can audit.
A library that only flows upwards becomes a report nobody acts on.

**This file answers "what kind of thing is lost". For "at which moment of a delivery cycle
do I reach for this", see [`flow.md`](flow.md)** — the same eleven skills, ordered by time
instead of by layer.

## What each skill produces and consumes

| Skill | Consumes | Produces | Downstream consumer |
|---|---|---|---|
| `agent-handoff` | a session, an export, or a share link | `handoff_envelope.yaml` | any role starting a new session |
| `decision-extractor` | dated logs | decision ledger + verification result | handover, `governance-extractor` |
| `governance-extractor` | logs + role-tagged sources | `rules[]`, evidence index, manual | `role-bootstrap`, the `*-governance` skills |
| `role-bootstrap` | role definition, state, queue, standing rules | a three-line report, then role-scoped work | the project |
| `*-governance` | the role's own rule set | decisions + stop events | Layer 3 observation |
| `team-org-review` | role definitions, work records | scorecard, most-fatal finding, dry-run | the owner |
| `team-process-improve` | work records, role definitions | recurring signals, actions with owners | the owner, then Layer 2 |
| `team-execution-review` | plan, commit range, acceptance reports, the specs the executors were given | a finished document: scored verdict, attribution with its discriminating test, optimisation summary, detailed assessment, detailed recommendations | the owner |

## Why the boundary between Layer 1 and Layer 2 is where it is

Layer 1 skills are **stateless with respect to authority**. They never decide; they record,
quote and verify. That is what makes them reusable across projects with completely
different org charts.

Layer 2 skills are **entirely about authority** — who may decide what, and where the stop
line is. They are useless without a Layer 1 that can be cited, which is why they come
second in the adoption order.

If you find yourself wanting a Layer 2 skill to "just decide", the missing piece is almost
always a Layer 1 artifact. Add the ledger entry, then the rule.

## Artifact conventions

Every skill in this library follows the same four conventions, so artifacts compose:

1. **Provenance is mandatory.** An artifact line that makes a claim carries a file and a
   locator, or it is not a line.
2. **Absence is explicit.** `UNKNOWN`, `insufficient_evidence`, `pending_review` are valid
   values. An empty field is honest; a plausible guess is not.
3. **Neutral voice.** Artifacts restate what was said and what happened. They do not
   evaluate, recommend, or improve the source — that is a separate, later, human act.
4. **Never overwrite silently.** A second run appends a dated section and states which
   earlier conclusions it supersedes.

## The gate pattern

Three of the skills use the same gate, which is worth naming because it is the most
reusable idea in the library:

```text
evidence count per (subject, claim) ──► 2+  ──► promote to rule
                                     └─ 1   ──► review queue, status: pending_review
                                       0   ──► record as insufficient_evidence
```

The gate is what separates this library from a note-taking tool. It makes "we think this is
the rule" structurally different from "this is the rule", and it produces a review queue as
a by-product — which is where the useful arguments end up.

## Where state lives

Deliberately boring:

```text
handoff_envelope.yaml            project root — the only file with a fixed name
out/                             run artifacts, one dated file per run
review/                          the gate's leftovers, human-readable
.run/                            baselines and snapshots, machine-readable, disposable
```

No database, no daemon, no index. Everything is a file a human can open in an editor and a
`diff` can compare. This is a constraint, not a limitation: the artifacts have to survive a
handover between people who do not share tooling.
