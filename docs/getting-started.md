# Getting started

## Install

A skill is a directory with a `SKILL.md` in it. There is no build step, no dependency and
no registration API.

```bash
git clone https://github.com/justcrisp/crisp-skills.git

# If your runtime reads a skills directory:
cp -R crisp-skills/skills/* ~/.your-agent/skills/

# If your runtime takes one skill at a time:
cp -R crisp-skills/skills/crisp-agent-handoff ~/.your-agent/skills/
```

Verify a copy at any time:

```bash
python3 crisp-skills/scripts/validate-skills.py --root crisp-skills
```

## Start with two skills, not eleven

Installing all eleven at once is the most common way to get nothing out of this library. Each
skill adds rules, and a rule set nobody has read is worse than no rule set.

### Week 1 — state

Install **`crisp-agent-handoff`** only.

Use it whenever work moves between sessions. The one behaviour to internalise: the envelope
separates *completed work* (`do_not_redo: true`) from *remaining work*. If you only ever
get that separation right, you have removed the most expensive failure in the library.

Success looks like: the next session starts from `immediate_next_steps[1]` instead of from
"so, what were we doing?"

### Week 2 — decisions

Add **`crisp-decision-extractor`**.

Run it over your existing logs for the last two weeks. The output is a ledger, and the
thing to check is not whether it reads well — it is whether **every line has a quote and a
locator**, and whether `verify_locators.py` reports 0 FAIL.

Success looks like: someone asks "did we settle this?" and you answer with a file and a
line number in under a minute.

### Week 3 — roles

Add **`crisp-role-bootstrap`** plus **one** `*-governance` skill for the role that asks you
the most questions.

The point is not the rules themselves. It is that the skill forces the role to read its own
definition and the current state before speaking, and to report in three lines: *who I am /
what I am blocked on / what I will produce*.

Success looks like: the question rate drops and the questions that remain are the ones only
you can answer.

### Later — the team layer

`crisp-governance-extractor`, `crisp-team-org-review`, `crisp-team-process-improve` and
`crisp-team-execution-review` are
for teams that already have logs worth mining and a chart worth reviewing. Running them on
week one produces a beautiful report about a process that does not exist yet.

## The decision table

| Situation | Skill |
|---|---|
| A task must move to another session or another agent | `agent-handoff` |
| "What did we actually decide?" after weeks of logs | `decision-extractor` |
| A rule keeps getting re-litigated | `governance-extractor` |
| A role must act from its own definition, not from a re-prompt | `role-bootstrap` |
| "May this role do X alone, or must it escalate?" | the role's `*-governance` skill |
| The team's structure feels wrong but nobody can name why | `team-org-review` |
| The same incident keeps recurring | `team-process-improve` |
| "Did we actually execute the plan?" — and the answer has to survive a stranger checking it | `team-execution-review` |
| "Was the plan too optimistic, or was the team the problem?" — and a shrug is not an answer | `team-execution-review` |

## Common mistakes

**Installing everything, reading nothing.** The library is designed to be adopted one
failure at a time. Adopt the failure you actually have.

**Using `agent-handoff` as a summariser.** It is not one. If the envelope reads like prose,
the Stage 4 self-check was skipped. The check exists precisely because prose feels like a
good handoff while being a bad one.

**Treating `insufficient_evidence` as a failure.** It is the correct output when the source
does not support a claim. Teams that "fix" it by filling the slot get a rule set that looks
complete and is partly invented.

**Skipping the anti-patterns section.** Every skill has one, and it lists the requests the
skill should refuse. Those are the requests that will feel reasonable at the time.

**Expecting the governance skills to remove the owner.** They do not. They move the owner's
attention from housekeeping to judgement. If the owner stops being in the loop entirely,
accountability has not been delegated — it has been abandoned.

## Where things are written

Skills write into the project, not into the skill directory:

```text
handoff_envelope.yaml          project root
out/decision-log-YYYYMMDD.md   decision ledger
out/extract-*.json             governance extraction
review/pending-confirmation.md items that failed the evidence gate
```

`out/` and `.run/` are gitignored in this repository for that reason. In your project,
decide deliberately whether these artifacts are committed — the ledger usually should be,
the intermediate snapshots usually should not.
