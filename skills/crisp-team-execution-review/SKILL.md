---
name: crisp-team-execution-review
description: "Assess how well a team of agents executed its plan, and deliver a finished document in the format the request names (HTML, PDF, Markdown, DOCX). Fixed information architecture: current state, then verdict, then optimisation summary, then detailed assessment, then detailed recommendations. Scores six dimensions — plan fidelity, criterion executability, deviation control, evidence density, rework and convergence, cadence — from artefacts rather than impressions, and refuses to score what it cannot evidence. Triggers: 评估计划执行质量, agent 执行质量评估, 计划执行复盘, 执行质量报告, 生成评估报告, 执行偏差分析, 计划执行体检."
version: "1.0.0"
license: MIT
---

# Plan Execution Review

One line: **Did the team do what the plan said — and can you prove it from artefacts, rather than from the agents' own account of themselves?**

The failure this skill exists to prevent: a team reports "batch one complete, all criteria passed", the report is written in good faith, and six weeks later someone discovers that half the "passed" items were never merged. Nobody lied. The evidence was simply never separated from the narration.

## 1. When to use / when not to use

**Use**:

- A milestone or batch just closed and someone asks "how did we actually do".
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
| 3 | **Optimisation summary** | 3–5 changes, ordered by leverage, one line each | Each must name the dimension it moves |
| 4 | **Detailed assessment** | Per dimension: what happened / problems with evidence / score and reason | A problem without a locator is not a problem |
| 5 | **Detailed recommendations** | Per dimension: action, owner, close condition, cost | Close condition must be checkable by someone else |
| 6 | Evidence index | Locator per finding | Section numbers, never line numbers |

**Verdict before detail, always.** The owner reads page one and decides whether to read on. A review that opens with methodology has already wasted the only attention it was going to get.

**Optimisation summary sits immediately after the verdict, not at the end.** A reader who stops after page one must still know what to change. Recommendations repeated in the detail are allowed and expected — the summary is the short version, not a pointer.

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

### Phase 4 — Write

Fill `references/report-template.md` in order. Do not reorder sections to "flow better"; the order is what makes the document comparable between reviews.

### Phase 5 — Verify before delivery

- Every number in the current state traces to a command or file named in the header.
- Every problem has a locator.
- Every recommendation has an owner and a checkable close condition.
- The file opens standalone, offline, with no missing assets.
- The stated format matches the actual file.

## 5. What this skill refuses

**R1 — No score without evidence.** A dimension you cannot evidence is `n/e`, not 6/10. A middling score is the most expensive lie in a review: it looks like measurement and carries no information.

**R2 — Commit count is not progress.** Ten commits on one item may be ten saves. Progress is "the acceptance criteria are met on the base branch", and that is asserted, not counted.

**R3 — The team's self-report is a claim, not evidence.** "All criteria passed" is a statement about what someone believes. It becomes evidence only when it names an artefact someone else can open.

**R4 — No unactionable recommendations.** "Strengthen coordination", "improve clarity", "raise awareness" are banned. Write: *"`developer` starts in a worktree whose branch has no code on the base branch; add a pre-dispatch assertion that returns non-zero, so the failure happens before the work, not after."*

**R5 — Do not renegotiate the plan inside the review.** If the plan was wrong, say the plan was wrong — as a finding, with a recommendation. Do not quietly score against a more reasonable plan that nobody agreed to.

## 6. Failure modes this catches, and the ones it does not

**Catches**: items marked done with no code on the base branch; criteria rewritten after the fact; deviations logged as decisions so they stop looking like deviations; rework hidden inside "corrections"; a queue that stops moving while every individual item looks busy.

**Does not catch**: whether the product is worth building; whether the plan was commercially sensible; whether a single model is "good" — see `references/dimensions.md` §Caveats for why execution metrics cannot settle that question alone.

## 7. Output checklist

- [ ] Format matches the request; if not producible, stated in one line at the top
- [ ] File opens offline, no external requests
- [ ] Section order: current state → verdict → optimisation summary → detailed assessment → detailed recommendations
- [ ] Verdict fits on one page together with the score table
- [ ] Every score has a reason, every `n/e` is counted
- [ ] Every problem has a locator; every recommendation has an owner and a close condition
- [ ] "What this review cannot tell you" is present and specific
- [ ] No sentence says "broadly sound" or "basically complete"
