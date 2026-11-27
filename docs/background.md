# Background

## The disease this is really about

Every organisation past a certain size develops the same symptoms, and everyone recognises
them:

- **Information degrades as it climbs.** The person doing the work knows exactly what is
  wrong. Two layers up, it is a bullet point. Three layers up, it is a number that is
  technically true and practically useless.
- **Meetings replace decisions.** A topic is discussed for the fourth time, and the fourth
  discussion produces a fifth meeting.
- **Process serves self-protection, not delivery.** The approval exists so that nobody can
  be blamed, not so that anything gets better.
- **Responsibility is diluted.** Everyone is accountable for the milestone. Nobody is
  accountable for the sentence.
- **Rules accumulate until nobody reads them.** The rulebook is 200 pages, and the actual
  operating rules are the dozen things people say to each other in the corridor.
- **Two versions of every rule.** The written one and the one people follow. They diverge
  slowly, then all at once.
- **Escalation is the default.** Anything ambiguous goes up, because going up is free for
  the person escalating and expensive only for the person at the top.
- **The same incident recurs annually.** Each occurrence is handled competently. Nobody
  notices it is the same incident.

This is what people mean by **big-company disease**. It is usually explained by human
nature — politics, ego, career incentives, laziness, risk aversion. That explanation is
comfortable, because it is unfalsifiable and it lets the structure off the hook.

### Agent teams are the controlled experiment

An agent team has no ego, no career, no politics, no fatigue, and no fear of being blamed.
It also has no memory, no shared context, and no cost to asking a question.

So when a seven-agent team reproduces the same eight symptoms **inside a week**, the
comfortable explanation is no longer available. There was nobody left to be political.

That is the uncomfortable finding behind this library: **big-company disease is not
primarily a people problem. It is an information-and-authority architecture problem.**
Human failings amplify it. They do not originate it.

| Symptom | How it reappears in an agent team | Structural cause | Skill |
|---|---|---|---|
| Information degrades as it climbs | Context collapse — after three hops the binding constraint is gone | Every hop is a lossy compression, and there is no channel back to the original | [`agent-handoff`](../skills/crisp-agent-handoff/) |
| Meetings replace decisions | Hundreds of kilobytes of logs; nobody can say what is settled | Decisions and discussion share one medium, with no state field | [`decision-extractor`](../skills/crisp-decision-extractor/) |
| Two versions of every rule | Rules live in heads; a second definition appears and diverges | No provenance, no evidence threshold, no version | [`governance-extractor`](../skills/crisp-governance-extractor/) |
| Escalation is the default | Every boundary becomes a question to the owner | The rule set said *when not to ask* and never said *what you may decide* | [`role-bootstrap`](../skills/crisp-role-bootstrap/) + the `*-governance` skills |
| Fiefdoms and overlapping mandates | Two roles quietly own one decision; nobody owns arbitration | The org chart was never written down, so it can never be reviewed | [`team-org-review`](../skills/crisp-team-org-review/) |
| The same incident recurs | One class of failure every two weeks, handled well each time | Nothing collects signals across incidents | [`team-process-improve`](../skills/crisp-team-process-improve/) |
| Work is reported, not verified | Every item comes back "done"; the record cannot say whether it reached the base branch | The claim and the artefact were never separated, so there was nothing to measure | [`team-execution-review`](../skills/crisp-team-execution-review/) |

### What agents make worse, and why that is useful

Four properties of agents compress the disease from years into days:

1. **Memory defaults to zero.** Institutional memory is not inherited; it is rebuilt or
   lost, every session.
2. **Every session starts blind.** There is no corridor, no shared whiteboard, no
   overheard conversation carrying the context.
3. **Asking is free for the asker.** Escalation costs the agent nothing and the human
   everything, so it happens at every boundary.
4. **Fluency is unbounded.** An agent produces a confident, well-structured summary of
   something it has half understood. This is the most dangerous property in the list,
   because it defeats exactly the review that would have caught the other three.

Those four make the structural causes *visible*. That is why this library exists: an agent
team is a cheap, fast, honest stress test of an organisation's architecture, and the fixes
that work on the agent team are the fixes that were always needed for the humans.

The rest of this document is the evidence — seven failures, in the order we hit them.

## The problem this library was written against

A multi-agent project has an unusual failure profile. The individual steps are usually
fine — the code compiles, the design is coherent, the review is honest. What breaks is the
**seams between steps**, and it breaks quietly.

This library came out of a production run with one human owner and seven agent roles
(director, product, research-and-development manager, designer, developer, QA, user
feedback) working a single codebase across eleven milestones. Nothing in it was designed
in advance. Every rule was written *after* something went wrong, and the ones that
survived are the ones that would have caught it.

Seven failures, in the order we hit them.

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

### 7. "Done" is a claim

Every item comes back marked complete. The report is written in good faith, the criteria
are listed, the boxes are ticked. Nobody lied — and nobody can tell, from the record,
whether any of it reached the base branch.

This is the failure that arrives last, because it needs the other six to be survivable
first. Once handoffs work and decisions are recorded and rules can be cited, the remaining
question is the only one that matters: **was any of this real?** And the record, built out
of the team's own summaries, cannot answer it. A summary citing a summary is one claim
written twice.

The specific shape we hit: an item was reported merged, and the only commits carrying its
id on the base branch were the acceptance report and a handover note. The implementation
was on a branch nobody merged. It had been "complete" for four days.

**What fixed it:** separating the claim from the artefact, and making "how well did we
execute" a question with numbers attached — six dimensions scored from commits, reports and
re-executed acceptance commands, never from the team's account of itself. The output is a
finished document, because an assessment nobody can forward is an assessment nobody acts
on. See [`crisp-team-execution-review`](../skills/crisp-team-execution-review/).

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
- **Not complete.** Eleven skills cover seven failure modes. Multi-agent projects have more,
  and the ones we have not hit are the ones we cannot yet write about.
- **Not runtime-specific.** Where a capability is needed, the skill names the capability
  and gives a fallback. If your runtime lacks the capability, the fallback is the path.
