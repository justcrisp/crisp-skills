# Evidence rules

A review is only as good as the difference between "someone said" and "this can be checked". These rules exist to keep that difference visible on the page.

## The gate

**A finding enters the report only with two independent artefacts.** One artefact is a lead; two are a finding. A lead may be mentioned in the detailed assessment, labelled `single source`, and it may not move a score.

**Independent means: different kinds of source, produced by different mechanisms.**

| Pair | Independent? | Why |
|---|---|---|
| A commit and its diff | No | Same object, two views |
| A completion report and the commit it cites | **Yes** | One is a claim, one is the state of the repository |
| Two reports by the same role in the same session | No | One author, one session, one set of assumptions |
| A report and a screenshot with a timestamp | **Yes** | A screenshot is a different capture path, and it can disagree |
| A plan file and a queue file | No | Both are plans; neither is execution |
| A commit and an independent re-run of the acceptance command | **Yes** | Re-execution is the strongest second source available |
| An agent's summary and a log line it quotes | No | The summary is derived from the log; if the quote is wrong both are wrong |

**If the only second source you can get is a re-run, do the re-run.** It is usually one command, and it converts a lead into a finding.

## The self-report rule

An agent saying "done, criteria met" is a **claim**. It becomes evidence when it names an artefact a stranger can open, and stops being evidence when the artefact contradicts it.

Two consequences that catch most bad reviews:

1. **Never count a claim as evidence for itself.** "Merged" in a report plus "merged" in a handoff note is one claim written twice.
2. **Spot-check at least one "passed" claim per review by opening the artefact.** Reviews that never spot-check find only the problems the team already knew about. The finding that matters is usually the one nobody flagged.

## The quote rule

Every finding carries:

- **a locator** — file plus section or heading, never a line number (line numbers expire the moment anyone edits the file, including you);
- **a verbatim quote** of the sentence that is wrong, in the language it was written;
- **the artefact that contradicts it**, with its own locator.

If you cannot quote it, you cannot cite it. Paraphrase is where a finding turns into an opinion.

## When evidence is missing

Three distinct states, three distinct labels. Collapsing them is how reviews become fiction:

| State | Label | Effect on score |
|---|---|---|
| The record exists and shows a problem | `finding` | deducts |
| The record exists but is ambiguous | `single source` | no deduction, no credit; may raise a question |
| The record does not exist | `not recorded` | **this is itself a finding** about D3 or D4 |

`not recorded` is not neutral. A project that cannot show what happened has a recording problem, and a recording problem is a real deduction — not an excuse to score 7 and move on.

## What never counts

- A summary written after the fact by the party being reviewed, with no locator.
- A number with no command behind it ("about 80% complete").
- A screenshot with no timestamp, or cropped so the state is not identifiable.
- A green check from a system whose assertion you have not read.
- The absence of complaints as evidence of quality.

## One artefact can carry several findings

Do not pad the evidence index. If one commit disproves three claims, it is one artefact supporting three findings — list it once and reference it three times. A long evidence index is not a thorough review; it is a review that could not prioritise.
