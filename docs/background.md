# Background

## The problem this library was written against

A multi-agent project has an unusual failure profile. The individual steps are usually
fine — the code compiles, the design is coherent, the review is honest. What breaks is the
**seams between steps**, and it breaks quietly.

This library came out of a production run with one human owner and seven agent roles
(director, product, research-and-development manager, designer, developer, QA, user
feedback) working a single codebase across eleven milestones. Nothing in it was designed
in advance. Every rule was written *after* something went wrong, and the ones that
survived are the ones that would have caught it.

Six failures, in the order we hit them.

### 1. Context collapse

Agent A finishes an analysis and summarises it for B. B summarises that for C. By the
third hop, the binding constraint — "do not change the public signature", "the budget cap
is $200" — has been compressed out, because it was never the most interesting sentence.

The receiving agent then does competent work against the wrong constraints. The failure is
invisible until review, and by then two sessions of work are downstream of it.

**What fixed it:** a structured envelope that separates *completed work that must not be
redone* from *remaining work*, with binding constraints as their own field and a hard cap
on chain depth. See [`crisp-agent-handoff`](../skills/crisp-agent-handoff/).

### 2. Decisions evaporate

Daily logs accumulate into hundreds of kilobytes. Six weeks later, nobody can answer
"was this settled, or are we still arguing about it?" The log contains the answer, but
reading it end-to-end costs more than re-deciding — so people re-decide, and the old
ruling is silently reversed.

**What fixed it:** a ledger with three buckets (settled / owed / contested) where every
line carries a verbatim quote and a locator, plus a verifier that re-reads the sources and
confirms each citation resolves. See [`crisp-decision-extractor`](../skills/crisp-decision-extractor/).

### 3. Rules as folklore

Every team has rules. Almost none of them are written in a form anyone can apply. They
live in the heads of whoever was in the room, and they drift: two people cite the same
rule with opposite meanings, or a rule is quietly re-stated in a second place and the two
copies diverge.

The dangerous version is a **second definition**: the same concept encoded twice, in two
places, which agree until one is updated. Nothing breaks immediately. Something breaks
later, in a way that looks like a bug rather than a governance failure.

**What fixed it:** extraction with an evidence threshold — a rule needs two independent
pieces of evidence, or it goes to a review queue instead of the rule set; plus a linter
that rejects non-neutral wording, because a rule written as an opinion cannot be applied
by someone who disagrees. See [`crisp-governance-extractor`](../skills/crisp-governance-extractor/).

### 4. The owner becomes the bottleneck

This is the expensive one, and it is the one most teams do not notice.

Once rules exist, the next failure is the inverse: agents treat every boundary as
ambiguous and escalate. "Should I start now?" "Is this change acceptable?" "How should I
handle this edge case?" Each question is individually reasonable. Together they turn the
one accountable human into a message queue, and the attention that should go to judgement
goes to housekeeping.

The root cause is subtle: a rule set that says *"do not ask unless X"* does not tell
anyone *"here is what you must decide yourself."* A gate on escalation is not an
authorisation to act. Teams that only write the gate get more questions, not fewer,
because the gate legitimises asking.

**What fixed it:** role-scoped governance that names both sides — the decisions a role
owns outright, and the three or four cases that require stopping. See
[`crisp-role-bootstrap`](../skills/crisp-role-bootstrap/) and the four `*-governance` skills.

### 5. Invisible org design

Roles get added by accident. Two roles quietly own the same decision; a third owns
arbitration in theory and nobody in practice. Nobody designed this; it accreted. And
because there is no org chart, there is nothing to review.

**What fixed it:** an explicit review that scores the org on five dimensions, names the
single most fatal defect, and then dry-runs a real task through the roles to see where it
stalls. See [`crisp-team-org-review`](../skills/crisp-team-org-review/).

### 6. Process rot

The same incident recurs every two weeks. Each occurrence is handled well. Nobody notices
the pattern, because noticing it requires reading work records against role definitions —
which is exactly the work nobody has time for while handling the incident.

**What fixed it:** signal collection across work records with recurring-signal detection,
and an action catalogue that refuses to file an action without an owner and a close
condition. See [`crisp-team-process-improve`](../skills/crisp-team-process-improve/).

## Why these are skills and not a framework

A framework would have to own the runtime, the message bus and the state store. Those are
the parts that change fastest and differ most between teams.

These skills own only the **artifacts** — the envelope, the ledger, the rule set, the
review — and describe them in a form any runtime can produce. That is why they port: a
skill that says "produce this YAML and verify it this way" works whether the agents are
one vendor's or five.

## What we do not claim

- **Not a benchmark.** There is no controlled comparison here. These are rules that
  survived a real project, not rules proven better than alternatives.
- **Not complete.** Ten skills cover six failure modes. Multi-agent projects have more,
  and the ones we have not hit are the ones we cannot yet write about.
- **Not runtime-specific.** Where a capability is needed, the skill names the capability
  and gives a fallback. If your runtime lacks the capability, the fallback is the path.
