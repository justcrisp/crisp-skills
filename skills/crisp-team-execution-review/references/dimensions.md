# Six dimensions of plan execution

Six, not twelve. Each one answers a question that a reader would ask anyway; anything beyond these six is a sub-clause, and a review with twelve scores gets read as a dashboard rather than a judgement.

**These six measure execution, not its cause.** Attribution is a separate section with its own rules (`attribution.md`) and no score. A seventh number for "why" would be the one most likely to be invented and the one most likely to be acted on — which is exactly the wrong pair of properties.

Score each 0–10. **A dimension you cannot evidence is `n/e`, not 6.** Anchors below are shared across dimensions so the numbers are comparable between reviews.

| Dimension | Question it answers |
|---|---|
| D1 Plan fidelity | Was what was promised actually delivered, in the promised order? |
| D2 Criterion executability | Could an outsider have judged "done" from the criteria as written? |
| D3 Deviation control | When the plan changed, was it recorded, bounded and closed? |
| D4 Evidence density | Are claims attached to artefacts, or to sentences? |
| D5 Rework and convergence | How much work was redone, and did each redo converge? |
| D6 Cadence | Did the queue keep moving, or did it stall while looking busy? |

---

## Shared anchors

| Band | Meaning |
|---|---|
| 9–10 | Holds under spot-checking. A stranger could verify it without asking anyone. |
| 7–8 | Holds, but one or two places depend on someone remembering rather than on a mechanism. |
| 5–6 | Half of it is assertion. It works while the same people stay in the loop. |
| 3–4 | Fails at more than one point; the failures are visible to anyone who looks. |
| 1–2 | The question cannot even be answered from the record. |

**Do not score everything 7–8.** A band that everything lands in carries no information. If your six scores span less than four points, you are not measuring — you are reassuring. Go back to Phase 2 and find the artefacts you skipped.

---

## D1 — Plan fidelity

**Measure**: for each planned item, delivered / delivered-late / not delivered / delivered-differently. Then the order: planned sequence versus first-commit sequence.

```bash
python3 scripts/collect_execution_facts.py --repo . --plan <plan.md> --json /tmp/f.json
# `order_inversions` = pairs delivered out of planned order; `undelivered` = planned, no code
```

**False positive**: an item delivered out of order on purpose, because a dependency forced it. That is a deviation (score it under D3) but not a fidelity failure — the work still happened. Distinguish "moved" from "dropped"; only "dropped" and "silently redefined" cost fidelity points.

**Deductions**: any item marked done whose code is not on the base branch (−4 per item, this is the severe case); any item whose scope shrank without a recorded decision (−2); order changes without a recorded reason (−1).

---

## D2 — Criterion executability

**Measure**: take each acceptance criterion as written at plan time, and ask "could someone who was not in the room check this?" Count the criteria that needed reinterpretation, and the criteria that were changed *after* work started.

**Why it matters more than it looks**: a criterion that needs reinterpretation is not a criterion, it is a wish. Every such item converts into a negotiation at acceptance time, and negotiations at acceptance time are where "done" gets redefined.

**False positive**: a criterion that legitimately required a tool the team did not have, and was replaced by an explicitly weaker one with the owner's knowledge. That is a recorded downgrade — deduct under D3, and mention it under D2 as a plan-quality issue rather than an execution failure.

**Deductions**: criteria changed after work started without a recorded decision (−3 per criterion); criteria that no artefact can address, e.g. "feels responsive" (−2); criteria that only the author can evaluate (−1).

---

## D3 — Deviation control

**Measure**: number of deviations from the plan; how many were recorded before they took effect rather than after; how many are still open; the age of the oldest open one.

If the project keeps a deviation ledger, read it. If it does not, reconstruct deviations from the commit record and the decision log — and record the absence of a ledger as a finding in its own right, because it means this dimension can only be scored `n/e` for the past.

**False positive**: a deviation that was recorded, bounded, closed within the same batch, and did not change a promise. That is the system working. Do not deduct for the existence of deviations; deduct for unrecorded, unbounded, or unclosed ones.

**Deductions**: deviations discovered by the reviewer rather than disclosed (−4); deviations with no close condition (−3); open deviations older than the current batch (−2); ledger present but stale (−2).

---

## D4 — Evidence density

**Measure**: sample the completion claims in the period. For each, classify:

- **Artefact-backed** — the claim names something another person can open: a commit, a report, a screenshot with a timestamp, a command with its output.
- **Assertion** — the claim is a sentence about a state of affairs, with no locator.
- **Circular** — the evidence is another document by the same author making the same claim.

Density = artefact-backed ÷ total claims sampled. Sample at least ten claims, or all of them if fewer.

**False positive**: a small batch where every claim genuinely is backed and there are only three of them. Say the sample size; do not present a 3/3 as a rate.

**Deductions**: circular evidence counted as evidence by the team (−4); claims that turn out false on spot-check (−5, and this is the finding that outranks everything else in the report); no artefact for a "passed" claim (−3).

---

## D5 — Rework and convergence

**Measure**: re-executions per item (a second acceptance round, a revert, a reopened item), and the time from first submission to convergence.

**Commit count is not rework.** Measure rework as *rounds through acceptance*, not as number of commits. Ten commits inside one round are ten edits; the round is what cost something.

**False positive**: a batch with genuine iterative development and one acceptance round. High commit counts with one round is healthy. Low commit counts with four rounds is not.

**Deductions**: items that returned to acceptance more than twice (−3 per item); reverts of delivered work (−4 per revert, unless the revert was the planned rollback); no record of why a redo happened (−2).

---

## D6 — Cadence

**Measure**: planned batches versus actual; items started but never closed; the age of the oldest item in the queue; long silences followed by bursts.

```bash
python3 scripts/collect_execution_facts.py --repo . --plan <plan.md> --json /tmp/f.json
# `stalled` = started, no commit in the trailing window; `queue_age_days` = oldest open item
```

**False positive**: a deliberate pause while a gate was closed (a licence, a hardware check, an external approval). That is not a stall; it is a gate. Name the gate in the report — a stall the reader can explain is not a cadence finding.

**Deductions**: an item open longer than two batches with no recorded blocker (−3); work started before the previous item closed, against a stated serial rule (−2); a batch that never closed because items were quietly rolled into the next one (−3).

---

## Caveats — what these six numbers cannot tell you

**They do not measure model quality on their own.** A team's execution score is a property of the *system*: the plan, the criteria, the dispatch specs, the review gates, the models. When one role's numbers are worse than the others, the first hypothesis is not "weaker model" — it is "that role received worse input". Check the dispatch spec first. Only when the input is demonstrably adequate does a low score become a candidate signal about the model — and `attribution.md` T2 and T6 define what "demonstrably adequate" has to be checked against, because "I read the ticket and it looked fine" is not that.

**They do not measure whether the plan was worth executing.** A team can score 9/10 on executing a plan that should not have been approved.

**They do not compare across projects** unless the criteria and the recording discipline are the same. A project that records everything will look worse than one that records nothing — the second is not better, it is unmeasured. Say which case you are in.

**Small samples are small.** Below roughly ten items, report the counts and refuse to average them into a score. "Three of four" is information; "75%" is a claim about a population that does not exist.
