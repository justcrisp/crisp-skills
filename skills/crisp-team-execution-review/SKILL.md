---
name: crisp-team-execution-review
description: "Assess how well a team of agents executed its plan, and deliver a finished document in the format the request names (HTML, PDF, Markdown, DOCX). Fixed information architecture: current state, then verdict, then attribution, then optimisation summary, then detailed assessment, then detailed recommendations. Scores six dimensions — plan fidelity, criterion executability, deviation control, evidence density, rework and convergence, cadence — from artefacts rather than impressions, and refuses to score what it cannot evidence. Then attributes the deviation to a cause — an optimistic plan, unexecutable criteria, execution capability, unbounded divergence, or an external gate — using six discriminating tests that separate those causes, and writes 'cannot attribute' rather than guessing. Triggers: 评估计划执行质量, agent 执行质量评估, 计划执行复盘, 执行质量报告, 生成评估报告, 执行偏差分析, 计划执行体检, 计划太乐观还是执行不行, 偏差归因."
version: "1.1.0"
license: MIT
---

# Plan Execution Review

One line: **Did the team do what the plan said — and can you prove it from artefacts, rather than from the agents' own account of themselves?**

The failure this skill exists to prevent: a team reports "batch one complete, all criteria passed", the report is written in good faith, and six weeks later someone discovers that half the "passed" items were never merged. Nobody lied. The evidence was simply never separated from the narration.

The second failure, one step further in: the review answers *how did we do* and stops. The team scored 6/10, and nobody can say whether that is because the plan promised too much, because the criteria could not be executed without inventing, or because the team kept finding other things worth doing. Three different findings, three different fixes, usually collapsed into one number. A review that reports the score without the cause produces the same score next quarter.

## 1. When to use / when not to use

**Use**:

- A milestone or batch just closed and someone asks "how did we actually do".
- Someone asks **why** it went that way: was the plan too optimistic, were the criteria unworkable, was the team not good enough, or did it keep wandering off — and the honest answer so far has been a shrug.
- The owner suspects the plan is being quietly renegotiated — scope slipping, order changing, acceptance criteria softening.
- You need a document for someone who was not in the loop: a new owner, a stakeholder, a post-mortem.
- You are about to change model or team composition and need a baseline to compare against later.
- A retrospective keeps producing the same complaints without a number attached to them.

**Don't use**:

- Reviewing roles, duties and the org chart → `crisp-team-org-review`.
- Chasing one recurring process signal → `crisp-team-process-improve`.
- Reviewing one ticket's code → ordinary code review.
- Producing a status update. This is an assessment with scores and consequences, not a progress note. If nothing is being judged, do not use this skill.

## 2. The deliverable is a file

- **The format is whatever the request names** — HTML, PDF, Markdown, DOCX. If the request names none, produce **one self-contained HTML file** and say so in the first line of the reply.
- **Self-contained** means: no CDN, no web fonts, no remote images, no external stylesheet. If the reader is offline or behind a firewall the document must still render. Inline everything; use a system font stack.
- **Print-ready**: include `@media print` rules and page-break control, so "print to PDF" from the browser produces a clean document without further editing.
- **Never claim a format you did not produce.** If PDF is requested and no converter exists on the machine, deliver print-ready HTML and write exactly: *"PDF conversion is unavailable on this machine; this HTML prints to PDF unchanged."* Claiming PDF while shipping HTML is the one failure this skill cannot recover from — the reader trusts the extension.
- **One file.** Not a folder of assets, not "see the chat above", not a table pasted into the reply.

## 3. Fixed architecture

The order is a contract, not a style choice. A reader must be able to stop after the first page and still know the verdict and what to change.

| # | Section | Contains | Hard rule |
|---|---|---|---|
| 0 | Header | Subject, time window, sources, and **what this review cannot tell you** | Every later number must trace to a source named here |
| 1 | Current state | Facts only, ≤10 lines | Every number reproducible by a command or a file |
| 2 | **Verdict** | One-line judgement ＋ score table ＋ the single most consequential problem | No hedging words; no "broadly sound" |
| 3 | **Attribution** | One primary cause, ≤2 contributing, confidence, and what would change it — ≤6 lines | No cause without a named discriminating test; `cannot attribute` is a valid result |
| 4 | **Optimisation summary** | 3–5 changes, ordered by leverage, one line each | Each must name the dimension it moves |
| 5 | **Detailed assessment** | Per dimension: what happened / problems with evidence / score and reason; then the attribution working | A problem without a locator is not a problem |
| 6 | **Detailed recommendations** | Per dimension: action, owner, close condition, cost | Close condition must be checkable by someone else |
| 7 | Evidence index | Locator per finding | Section numbers, never line numbers |

**Verdict before detail, always.** The owner reads page one and decides whether to read on. A review that opens with methodology has already wasted the only attention it was going to get.

**Attribution sits before the optimisation summary, not after the detail.** The summary's *ordering* depends on the cause: a plan-side cause puts the first fix in the plan template, an execution-side cause puts it in the dispatch spec. A review that recommends before attributing produces correct recommendations aimed at the symptom.

**The optimisation summary stays on page one, immediately after the attribution.** A reader who stops after page one must still know what to change. Recommendations repeated in the detail are allowed and expected — the summary is the short version, not a pointer. If the attribution pushes the summary off page one, cut the attribution's prose to the four-row table — never drop the summary.

## 4. Process

### Phase 0 — Collect facts before reading anything

```bash
python3 "$SKILL_DIR/scripts/collect_execution_facts.py" \
  --repo <repo-root> --plan <queue-or-plan-file> \
  --reports <acceptance-report-dir> --json /tmp/facts.json
```

The script emits counts and dates only. It does not score. **Read its output before reading any agent's report** — otherwise the reports frame what you notice.

### Phase 1 — Reconstruct the baseline

Write down, from the plan file alone, what was promised: the item list, the order, the acceptance criteria per item. Then write what happened, from artefacts: first commit per item, last commit, whether a report exists, whether code reached the base branch.

Where the plan does not exist in writing, stop and say so. **"The plan was in someone's head" is itself the first finding** — nothing downstream can be scored against it.

### Phase 2 — Evidence pass

For each candidate problem, collect **two independent artefacts** before it enters the report. Independence is defined in `references/evidence-rules.md`; the short version is: two different *kinds* of source, not two files produced by the same agent in the same session.

Anything that cannot reach two is either dropped or written as `insufficient evidence` — never softened into a vague concern.

### Phase 3 — Score

Six dimensions, 0–10 each, anchors in `references/dimensions.md`. A dimension with no usable evidence is marked `n/e`, excluded from the average, and counted in the verdict line. If more than half are `n/e`, the whole review is `insufficient evidence` — say that instead of scoring.

### Phase 4 — Attribute

Six dimensions say how well it went; this phase says why. Rules and tests in `references/attribution.md`. In order:

1. **Read the input first.** The ticket, the dispatch spec, the criterion — as they stood before work started. You cannot judge the executor without it, and its absence is a finding about the plan.
2. **Pick the live candidates**, not all five. A cause with no fingerprint in this record is not a candidate; naming it wastes a section.
3. **Run the discriminating tests** — T1 date-vs-definition, T2 two executors one criterion, T3 was the added work necessary, T4 did the same mistake return, T5 the natural experiment, T6 the base rate.
4. **State one primary cause, ≤2 contributing, and what would change your mind.** No percentages. No single-cause story.
5. **Write `cannot attribute` when no discriminator survives.** Name what is missing and which test would settle it.

### Phase 5 — Write

Fill `references/report-template.md` in order. Do not reorder sections to "flow better"; the order is what makes the document comparable between reviews.

### Phase 6 — Verify before delivery

- Every number in the current state traces to a command or file named in the header.
- Every problem has a locator.
- Every recommendation has an owner and a checkable close condition.
- Every attribution names the test that produced it, or says `cannot attribute` and why.
- The file opens standalone, offline, with no missing assets.
- The stated format matches the actual file.

## 5. What this skill refuses

**R1 — No score without evidence.** A dimension you cannot evidence is `n/e`, not 6/10. A middling score is the most expensive lie in a review: it looks like measurement and carries no information.

**R2 — Commit count is not progress.** Ten commits on one item may be ten saves. Progress is "the acceptance criteria are met on the base branch", and that is asserted, not counted.

**R3 — The team's self-report is a claim, not evidence.** "All criteria passed" is a statement about what someone believes. It becomes evidence only when it names an artefact someone else can open.

**R4 — No unactionable recommendations.** "Strengthen coordination", "improve clarity", "raise awareness" are banned. Write: *"`developer` starts in a worktree whose branch has no code on the base branch; add a pre-dispatch assertion that returns non-zero, so the failure happens before the work, not after."*

**R5 — Do not renegotiate the plan inside the review.** If the plan was wrong, say the plan was wrong — as a finding, with a recommendation. Do not quietly score against a more reasonable plan that nobody agreed to.

**R6 — No cause without a discriminator.** An attribution enters the report only with the named test that separated it from its nearest rival. "The plan was too optimistic" and "the agents diverged" fit almost any record; a sentence that would read the same under the opposite conclusion is not a finding. Where no test survives, write `cannot attribute` and name the test that would have settled it.

**R7 — Do not attribute to the executor what the input caused.** Read the ticket before judging the ticket-taker. If the dispatch spec is not in the record, the finding is about the plan, not about capability — and a capability verdict reached without the input will be acted on, which is what makes it worse than no verdict.

**R8 — Never split causes into percentages.** "40% plan, 60% execution" has no denominator; nothing was measured that could be divided. One primary, at most two contributing, each with the evidence that would overturn it.

## 6. Failure modes this catches, and the ones it does not

**Catches**: items marked done with no code on the base branch; criteria rewritten after the fact; deviations logged as decisions so they stop looking like deviations; rework hidden inside "corrections"; a queue that stops moving while every individual item looks busy.

**Also attributes, with a stated confidence**: whether the deviation came from an optimistic plan, unexecutable criteria, execution capability, unbounded divergence, or an external gate. Each cause has a fingerprint it alone predicts and a test that separates it from its nearest rival (`references/attribution.md`). Where the record cannot separate two causes, the report says `cannot attribute` and names the test that would — it does not pick the more flattering one.

**Does not catch**: whether the product is worth building; whether the plan was commercially sensible; whether a single model is "good" — see `references/dimensions.md` §Caveats for why execution metrics cannot settle that question alone, and `references/attribution.md` §Banned forms for the three conditions that must all hold before a capability verdict is even admissible.

## 7. Output checklist

- [ ] Format matches the request; if not producible, stated in one line at the top
- [ ] File opens offline, no external requests
- [ ] Section order: current state → verdict → attribution → optimisation summary → detailed assessment → detailed recommendations
- [ ] Verdict fits on one page together with the score table
- [ ] Every score has a reason, every `n/e` is counted
- [ ] Attribution names the test that produced it, or says `cannot attribute` and what would settle it
- [ ] Attribution has one primary cause and ≤2 contributing — no percentage split, no single-cause story
- [ ] Every problem has a locator; every recommendation has an owner and a close condition
- [ ] "What this review cannot tell you" is present and specific
- [ ] No sentence says "broadly sound" or "basically complete"
- [ ] No attribution reads the same if inverted
