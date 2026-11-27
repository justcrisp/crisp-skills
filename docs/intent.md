# Intent

## In one sentence

**Make the accountable human's attention the budgeted resource, and make every claim in
the process traceable to something a stranger can check.**

Everything below is a consequence of that sentence, including the things the library
refuses to do.

## What we optimise for

### 1. Owner attention is the scarce resource, not tokens

Most agent tooling optimises cost per call or latency. Both are cheap compared with the
cost of interrupting the one person who can authorise the work.

A project can survive a slow agent. It cannot survive an owner who has stopped reading the
reports, because at that point accountability is nominal. So the library treats every
unnecessary question as a defect with a cost, and every rule is written with the question
"does this reduce the number of decisions that reach the human?"

That is why the role skills name what a role **may decide alone**, not only what it must
escalate. See [Background §4](background.md#4-the-owner-becomes-the-bottleneck).

### 2. Traceability over fluency

A fluent summary is pleasant to read and impossible to audit. A quote with a file and a
line number is unpleasant to read and can be re-checked by someone who was not there.

Every artifact in this library prefers the second. A decision ledger entry without a quote
is not an entry. A governance rule with one piece of evidence is not a rule. This is
stricter than most teams want, and it is the reason the artifacts survive handover.

### 3. Enforcement over exhortation

A rule that says "be careful with destructive operations" is a wish. A rule that says
"`rm -rf` is denied in the tool configuration, and this script exits 1 if it appears in
source" is a rule.

Where we could not find a check, we did not upgrade the wish to a rule. It went into
`references/pitfalls.md` as a failure mode, clearly labelled as something a human has to
watch. This distinction is load-bearing: a rule set that contains unenforceable rules
teaches people to skip the rule set.

### 4. Structure over prose

Envelopes, ledgers, rule tables and scorecards survive summarisation. Narratives do not.
When an artifact will be re-read by an agent that has none of your context, its shape
matters more than its wording.

### 5. Publish the failure, not just the fix

Every skill carries an anti-patterns section and, where it exists, a pitfalls reference.
A rule without its failure mode is a slogan — it can be cited but not applied.

## What this library refuses to do

| Refusal | Why |
|---|---|
| **Be a framework** | Frameworks own the runtime. The runtime is the part that differs most between teams and changes fastest. We own artifacts. |
| **Be a prompt pack** | Prompts are tuned to a model. Artifacts are tuned to a process. Only the second survives a model upgrade. |
| **Benchmark itself** | We have no controlled comparison. Publishing a number we cannot defend would violate rule 2 above. |
| **Name a vendor** | A skill that requires one product is a plugin, not a skill. We name capabilities and give fallbacks. |
| **Decide for you** | The skills produce a structured artifact and a set of checks. The judgement stays with the role that owns it. |
| **Fill gaps to look complete** | `UNKNOWN` and `insufficient_evidence` are first-class outputs. A filled-in guess is indistinguishable from an extracted fact. |
| **Grow without limit** | The rule set is meant to be held in a head. A rule that nobody applies is worse than no rule, because it makes the whole set untrustworthy. |

## The four design rules, stated once

These appear in every skill and in the README, because they are the whole method:

1. **A rule you cannot check is not a rule.**
2. **Quote, or it did not happen.**
3. **Two independent evidence beats one strong opinion.**
4. **Empty is honest; filled-in is indistinguishable from a fact.**

If a future contribution conflicts with one of these four, the contribution loses. That is
the only hierarchy in the repository.

## How to tell whether it is working

Three observable signals, in order of reliability:

1. **The owner's question rate goes down, and the questions that remain are the ones only
   they can answer.** If questions drop but quality drops with them, the rules delegated
   too much.
2. **A newcomer can reconstruct why a decision was made without asking anyone.** This is
   the ledger test.
3. **A rule gets cited by its id, in a review, and the review ends the argument.** This is
   the rule-set test. If citing a rule starts a new argument about what the rule means, the
   rule is not written well enough yet.

None of these are metrics you can automate. That is deliberate — the moment a governance
library starts optimising its own dashboard, it stops optimising the project.
