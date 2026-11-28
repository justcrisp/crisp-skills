# Report template

Fill in order. The section order is the deliverable's contract; renaming sections is fine, reordering them is not.

```markdown
# <Subject> — execution review

Window: <from> → <to>　·　Items in scope: <n>　·　Generated: <date>
Sources: <plan file> · <commit range> · <report dir> · <deviation ledger, if any>

> **What this review cannot tell you**: <2–4 specific limits — not a disclaimer>
> - Not measured: <e.g. anything depending on a runtime that changed mid-window>
> - Not covered: <items outside the window; items with no record at all>
> - Not attributable: <the cause you could not separate, and the test that would>
> - Not ruled on: <matters inside the owner's authority; this report gives options only>

---

## 1. Current state

Facts only. No adjectives. Every number reproducible by a command or a file named above.

| | |
|---|---|
| Planned items | <n> |
| Delivered (code on base branch) | <n> |
| Delivered without code on base branch | <n> ← the severe case, name them |
| Acceptance reports filed | <n> |
| Deviations recorded / still open | <n> / <n> |
| Items open longer than one batch | <n> |

<3–6 lines of narrative: what this batch was for, and what the numbers say happened.
No interpretation beyond "X moved, Y did not".>

---

## 2. Verdict

**<One sentence. If the reader reads only this, they must know whether to be worried.>**

| Dimension | Score | Reason for deduction |
|---|---|---|
| D1 Plan fidelity | <0–10 / n/e> | <one line> |
| D2 Criterion executability | <…> | <one line> |
| D3 Deviation control | <…> | <one line> |
| D4 Evidence density | <…> | <one line> |
| D5 Rework and convergence | <…> | <one line> |
| D6 Cadence | <…> | <one line> |
| **Overall** | **<average of scored dimensions>** | <n> dimension(s) not assessed |

**The single most consequential problem**: <one paragraph. Not the most conspicuous problem —
the one with the longest consequence chain. State what happens if it is not fixed, and what
it costs.>

---

## 3. Attribution

**Why the plan and the execution parted company.** One primary cause, at most two contributing. Detail and the tests behind it go in §5.

| | |
|---|---|
| **Primary cause** | <C1–C5 — and the one artefact that discriminates it> |
| **Contributing** | <0–2, each with its effect on the primary> |
| **Confidence** | <high / moderate / cannot attribute — and what would raise it> |
| **Would change my mind** | <the single piece of evidence that would overturn this> |

<2–3 lines: which discriminator was decisive, which one you could not run. If `cannot
attribute`, say what is missing and who has it — that is the section's whole content.>

---

## 4. Optimisation summary

Three to five changes, ordered by leverage. One line each: what to change, and which dimension it moves.

1. **<change>** — moves D<n>; <one clause on why this is first>
2. **<change>** — moves D<n>
3. **<change>** — moves D<n>

<If a change is not worth its cost, say so here and do not list it. A summary with eight items
is a wish list; the reader will implement none of them.>

---

## 5. Detailed assessment

One subsection per dimension, in D1–D6 order, then one for the attribution. Skip none: a
dimension with no findings still gets a line saying so, because "we looked and found nothing"
is information.

### D<n> — <dimension name>　**<score>**

**What happened**: <2–4 sentences of fact, with locators.>

**Problems**

| # | Problem | Evidence | Independent second source |
|---|---|---|---|
| 1 | <statement> | <file §section + verbatim quote> | <artefact> |
| 2 | … | … | … |

**Why this score**: <one paragraph tying the deductions to the anchor band. Say which band
it landed in and what would move it up one band.>

---

### A — Attribution (not a dimension, and not scored)

**What the record can and cannot separate**: <one line per candidate cause that was live,
with the test result — `T2: 2 executors, same criterion, different output → C2` — or
`T6 not runnable: no comparable items`>

| Cause | Test run | Result |
|---|---|---|
| C<n> <name> | T<n> | <supports / rules out / could not run> |

<Then one paragraph: what the decisive artefact was, and the counter-evidence you looked for
and did not find. Naming what you looked for and failed to find is what separates an
attribution from an impression.>

---

## 6. Detailed recommendations

One subsection per dimension that scored below 9 or produced a finding, plus one for the
attribution if it produced a cause. Each recommendation has four fields — a recommendation
missing any of them is a suggestion, not a recommendation.

### D<n> — <dimension name>

**Action**: <what to change, concretely enough that two people would do the same thing.>

**Owner**: <role name. If no role owns it, that is a finding — say so.>

**Close condition**: <a check someone else can run and get pass/fail. "Looks better" is not one.>

**Cost**: <what it costs — time, tokens, an extra review round, a gate that will block people.>

---

## 7. Evidence index

| Locator | What it is | Findings it supports |
|---|---|---|
| <file §section> | <commit / report / screenshot / command output> | #1, #4 |

---

## Appendix — method and reproducibility

<How the facts were collected: the commands, in order. Anyone should be able to re-run them and
get the same numbers. If a number came from a source that is not re-runnable, say which.>
```

## Filling notes

**The verdict must fit on one page together with the score table.** If it does not, the review is really two documents and the reader will read neither.

**Picking the "single most consequential problem"**: the one whose *consequence chain* is longest, not the one that is most visible. Test: "if exactly one thing could be fixed, which fix removes the most downstream problems?" A visible formatting issue and an invisible merge gap compete here, and the merge gap wins every time.

**The current-state table is a fact table, not a scoreboard.** No green/red cells, no percentages of completion. Percentages invite the reader to compute a progress figure you did not measure.

**Optimisation summary is ranked, not grouped.** Do not group by dimension; group by leverage. The reader wants to know what to do first.

**Attribution sits before the optimisation summary because the ordering depends on it.** A plan-side cause puts the first fix in the plan template; an execution-side cause puts it in the dispatch spec. Recommend before attributing and you get recommendations that treat the symptom — which is how a review can be entirely correct and still change nothing.

**Attribution is not a score, and `cannot attribute` is not a failure.** It gets no number: `n/e` on a dimension means "the record cannot answer this", and most attributions deserve exactly that treatment, which a 0–10 band cannot express. Write the cause only when a named discriminator from `references/attribution.md` survives; otherwise write what is missing and which test would settle it. A confident cause with no test behind it will be acted on, which makes it worse than no cause.

**The `Would change my mind` row is not decoration.** If you cannot fill it, you do not have an attribution — you have a preference with evidence attached. That row is also the cheapest way for the owner to audit the section: they read one line and know whether the cause is load-bearing.

**Banned phrases** — if any appears, delete the sentence and write the fact instead:

> broadly sound · basically complete · generally good · some room for improvement · needs strengthening · should pay attention to · relatively stable · basically meets requirements

Each of these is a place where the reviewer had a fact and chose a mood instead.

**HTML build requirements** (when the requested format is HTML or PDF):

- One file. CSS in a `<style>` block; no `<link>`, no `<script src>`, no remote `@font-face`.
- System font stack: `-apple-system, "Segoe UI", "Helvetica Neue", "PingFang SC", "Microsoft YaHei", sans-serif`.
- Tables must survive a narrow window: `table-layout: fixed` plus `word-break: break-word`, or a horizontal scroll container — never let a table overflow the page and clip.
- `@media print`: hide navigation and buttons, `break-inside: avoid` on tables and on each recommendation block, and a page break before section 4.
- Check the printed output once, at A4 width, before delivery. A report that breaks across pages mid-table is a report that gets read once.
