# Attributing a deviation to a cause

D1–D6 say **how well** the plan was executed. They do not say **why** it went the way it did, and the difference decides the fix: if the plan was too optimistic, the fix is the estimator; if the criteria were unexecutable, the fix is the plan template. Recommending before attributing is how a review treats a symptom for a year.

This is also the easiest place in the skill to write fiction. "The plan was too optimistic" and "the agents diverged" fit almost any record, cost nothing to write, and cannot be checked. The rules below exist to make each of them falsifiable — and to make **`cannot attribute` a normal, respectable answer**.

## Rule 0 — read the input before judging the executor

**You cannot attribute capability without reading what the executor was given.**

Open the ticket, the dispatch spec, the acceptance criterion — exactly as it stood *before* work started. If that text is not in the repository, that absence is itself the finding, and it is a `not recorded` finding about the **plan**, not a licence to blame the executor.

This is the step everyone skips, and skipping it is what makes "the agents weren't capable" the default conclusion: the executor's output is in the repo, so it is the only thing being looked at.

## The five causes, and what each leaves behind

Causes are not exclusive. But each has a fingerprint, and a fingerprint that fits everything discriminates nothing.

| # | Cause | Predicts | Where to look |
|---|---|---|---|
| C1 | **Plan too optimistic** | Work started and progressed; it ran long. The deviation is in **duration**, and the same overrun appears on unrelated items — it is a property of the estimator, not of the item. | Batch dates vs first/last commit per item; whether overruns cluster by item *type* or by *calendar* |
| C2 | **Plan under-specified** | Work progressed, but **what got built** is not what the plan named. Divergence starts at the first point where the executor had to interpret. | First commit per item vs the criterion as written; whether a criterion was reworded later |
| C3 | **Execution capability** | Input was adequate, the item still failed acceptance — more than once, and the failure mode did not change. | Rework rounds; whether the same mistake recurs; whether another role passed a comparable item |
| C4 | **Divergence** | The plan's own items are mostly delivered, and there is a second pile of work nobody asked for — each piece individually defensible. | `not_in_plan_but_committed`; whether additions were registered, ordered, or returned to the mainline |
| C5 | **Environment / gate** | Stalls cluster in **time**, not in items: several unrelated items stop on the same date, and one nameable blocker explains all of them. | `stall_clusters` in the facts file; whether removing the gate resumed the work with the same team |

**A weak acceptance gate is not a sixth cause.** It does not *cause* a deviation; it *delays its detection*. It belongs in the contributing layer below — and it always makes whichever primary cause you found look smaller than it was.

## The discriminating tests

Run these in order. Each separates two specific causes. If a test separates nothing in your record, say so and move on — do not score it as neutral.

### T1 — What changed: a date, or a definition?

Open the deviation record and look at the **object** of each change. Optimism moves dates. Under-specification changes what "done" means.

If every deviation reads "this took three batches instead of one", you have an estimation problem (C1). If any deviation rewords an acceptance criterion, you have a specification problem (C2) — **and it outranks the estimation problem**, because a reworded criterion is retroactive permission: the work is now judged against a standard written after it was seen.

### T2 — Two executors, one criterion

The cleanest test in this file. If two different roles — or the same role in two separate sessions — worked on the same or a structurally identical criterion and produced *different* things, the criterion is the variable (C2). If they produced the *same wrong thing*, the executor is (C3).

Check comparability before using it. Two criteria that look alike but differ in one hidden constraint produce a false positive, and a false positive here is expensive: it indicts a person for a spec defect.

### T3 — Could the criterion have been met without the added work?

Separates C4 from C2, which both show up as "work that is not in the plan". Go addition by addition and ask: **could the criterion it was supposed to serve have been met without it?**

- **Yes** → the addition was the team's choice. Divergence (C4).
- **No** → a hidden dependency the plan missed. Under-specification (C2).

Report the two counts separately. Do not merge them into one verdict — they have different fixes.

### T4 — Did the same mistake come back?

Separates C3 from "this item was simply hard". Rework that converges — each round fixes what the previous round broke, a *different* mistake each time — is learning on a hard item. It costs points under D5 and says nothing about capability.

Rework where the **same** mistake returns is either capability or a missing guard, and the guard is the cheaper hypothesis: check whether a mechanism existed that should have caught it. If a mechanism existed and did not fire, the finding is about the mechanism — a plan-side finding, not a model-side one.

### T5 — The natural experiment

The only real proof: the same team, on a comparable item, with the input fixed, produced a different outcome. Look for a mid-window change — a rewritten dispatch spec, a new gate, a template — and compare the items immediately before and after it.

One clean before/after is worth more than any amount of reasoning from the aggregate. A review that never looks for the natural experiment always ends in `cannot attribute`, because the aggregate alone rarely separates two causes.

### T6 — The base rate

Before attributing anything, ask what the **rest of the project** looks like on the same measure.

- Every role overran → not one agent's capability. The estimator, the plan, or the environment (C1 / C2 / C5).
- One role overran on items comparable to ones other roles passed → capability becomes a candidate (C3).

**Without a base rate, every attribution is a story about the loudest artefact** — and the loudest artefact is whichever one the reviewer happened to open first.

## Combining causes without inventing percentages

State **one primary cause and at most two contributing ones**, and for each the single piece of evidence that would change your mind.

**Never write a percentage split.** "40% plan, 60% execution" has no denominator — nothing was measured that could be divided. It looks like precision and it is a rounding of an impression.

Contributing causes worth naming, because each one changes what the fix is:

| Contributing cause | Why it matters |
|---|---|
| **Acceptance gate too late or too weak** | Makes every other cause look smaller: the defect existed earlier and was caught later. |
| **No place to register added scope** | Divergence is a defect only when the added work was not registered, ordered, or returned to the mainline. |
| **No base rate available** | If T6 could not run, say so — it caps confidence at *moderate*, whatever else you found. |

The second row is the one most often mis-called. **Divergence is not "the team thought too much".** It is "the team changed scope without a place to record it and a rule for returning". Fix the place and the rule and the same team becomes an asset; forbid initiative instead and you lose the finding as well as the deviation.

## Confidence

| Level | Requires |
|---|---|
| **High** | A natural experiment (T5), or two independent discriminators agreeing |
| **Moderate** | One discriminator, plus a base rate that rules out the alternatives |
| **Cannot attribute** | No base rate, or no access to the input the executor received |

`Cannot attribute` is a result, not a failure to try. Write it with what is missing and what would supply it — *"the dispatch specs are not in the repository; with them, T2 would separate C2 from C3"* is a usable finding. A confident cause with no discriminator behind it is worse than no cause, because it will be acted on.

## Banned forms

- **The polite attribution** — blame the plan. Nobody is in the room to disagree, and it costs the reviewer nothing.
- **The convenient attribution** — blame the agents. They cannot argue, and the reviewer's own instructions never get examined.
- **The unfalsifiable middle** — "the plan was somewhat optimistic and there were some execution gaps". The most common output in this genre, and it says nothing. Same rule as the banned phrases in `report-template.md`: if a sentence survives being inverted, it was never a finding.
- **The single-cause story** — one cause, no contributing factor. Real deviations have both. A report with exactly one cause usually stopped at the first plausible artefact.
- **The model verdict** — "the model is not good enough". Out of scope, and `dimensions.md` §Caveats says why. The test for whether you may say it: the criterion was executable (D2 ≥ 8), the dispatch spec named the artefacts, **and** another role passed a comparable item with the same input shape. Short of all three, the finding is about the input.

## Test the attribution against its opposite

Before writing the cause, state the opposite cause and ask whether the same evidence would support it. If it would, you have not discriminated — you have chosen.

**One sentence catches most bad attributions:** *would the opposite conclusion have been defensible from these same artefacts?* If yes, write the tests you could not run instead of the conclusion you preferred.
