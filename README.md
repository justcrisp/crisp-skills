<div align="center">

# Crisp Skills

**A governance library for human–agent engineering teams.**

Ten portable skills that keep a multi-agent project honest — decisions that stay traceable,
rules that can be cited, handoffs that don't lose the plot, and an owner whose attention
is spent on judgement instead of housekeeping.

![skills](https://img.shields.io/badge/skills-10-2f5fd0)
![license](https://img.shields.io/badge/license-MIT-0f7b3f)
![format](https://img.shields.io/badge/format-Agent%20Skills-6b7280)

[Why](#why-this-exists) · [The library](#the-library) · [Install](#install) · [Usage](#usage) · [Crisp Lab](#crisp-lab) · [Contributing](CONTRIBUTING.md)

</div>

---

## Why this exists

Multi-agent projects do not usually fail because the models are weak. They fail in six
predictable ways, and each one has a skill here that was written *after* it happened, not
before.

| Failure | What it looks like | Skill |
|---|---|---|
| **Context collapse** | Agent A summarises its work for B; B summarises that for C; the binding constraint disappears somewhere in the middle. | [`agent-handoff`](skills/crisp-agent-handoff/) |
| **Decisions evaporate** | Months of logs, and nobody can answer "what is actually settled, what is still owed, what is still contested". | [`decision-extractor`](skills/crisp-decision-extractor/) |
| **Rules as folklore** | Everyone "knows" the rules. Nobody can cite one. Three months later there are two versions and they disagree. | [`governance-extractor`](skills/crisp-governance-extractor/) |
| **The owner becomes the bottleneck** | Every small boundary turns into a question, and the one human in the loop spends their day answering things the written rules already answered. | [`role-bootstrap`](skills/crisp-role-bootstrap/) + the four `*-governance` skills |
| **Invisible org design** | Roles overlap, nobody owns arbitration, and the team is re-organised by accident. | [`team-org-review`](skills/crisp-team-org-review/) |
| **Process rot** | The same incident recurs every two weeks. Nothing in the process is capable of noticing. | [`team-process-improve`](skills/crisp-team-process-improve/) |

Every skill in this library was extracted from a real production run: one human owner,
seven agent roles, eleven milestones, and a codebase that had to keep shipping while the
process was being rebuilt underneath it. The failures are in the skills as **rules with
stop-conditions**, not as war stories.

See [`docs/background.md`](docs/background.md) for the longer version, and
[`docs/intent.md`](docs/intent.md) for what the library deliberately refuses to do.

## The library

### Layer 1 — State that survives a session

| Skill | Produces | Use when |
|---|---|---|
| **[crisp-agent-handoff](skills/crisp-agent-handoff/)** | A `handoff_envelope` (YAML): completed work with `do_not_redo`, remaining work with acceptance criteria, ≤5 verifiable next steps, binding constraints | A task moves between sessions, or a shared conversation link must be taken over |
| **[crisp-decision-extractor](skills/crisp-decision-extractor/)** | A decision ledger: ✅ settled / 📋 owed / ❓ contested, every line carrying a verbatim quote and a `〔file Lnn〕` locator | Turning dated logs into a handover, or auditing an existing decision record |
| **[crisp-governance-extractor](skills/crisp-governance-extractor/)** | `rules[]` + evidence index + a readable manual, where a rule needs **≥2 independent pieces of evidence** or it goes to a review queue | Mining logs for authority, escalation, tolerance and quality-floor rules — and proving nothing was invented |

### Layer 2 — Roles that do not need re-explaining

| Skill | Governs | Core question it answers |
|---|---|---|
| **[crisp-role-bootstrap](skills/crisp-role-bootstrap/)** | Any role in a repo that keeps role definitions on disk | "Read my role, read the state, tell me in three lines what I owe — then work" |
| **[crisp-director-governance](skills/crisp-director-governance/)** | Scheduling, sequencing, arbitration | Who decides what, and when must the director stop escalating |
| **[crisp-dev-exec-governance](skills/crisp-dev-exec-governance/)** | Implementation | What a developer may decide alone, and the three cases where it must stop |
| **[crisp-design-exec-governance](skills/crisp-design-exec-governance/)** | Design execution | What is self-decidable in a frozen spec, and how to handle a conflict instead of silently resolving it |
| **[crisp-feedback-exec-governance](skills/crisp-feedback-exec-governance/)** | Inbound user feedback | Four boundaries, a six-part report, and the rule that feedback never auto-dispatches work |

### Layer 3 — The team itself

| Skill | Answers |
|---|---|
| **[crisp-team-org-review](skills/crisp-team-org-review/)** | Is this org chart sound? Five-dimension score, the single most fatal finding, then a dry-run of a real task through the roles |
| **[crisp-team-process-improve](skills/crisp-team-process-improve/)** | Where is the process rotting? Reads work records against role definitions and proposes actions with an owner and a close condition |

## Install

Skills are plain directories: a `SKILL.md` with YAML frontmatter, plus optional
`references/`, `scripts/` and `assets/`.

```bash
git clone https://github.com/crisplab/crisp-skills.git
cp -R crisp-skills/skills/* ~/.your-agent/skills/
```

Most agent runtimes discover a skill by reading the `name` and `description` in the
frontmatter, so no registration step is needed. If your runtime has a skill directory,
point it at `skills/`; if it takes individual skills, copy only the ones you want.

**Minimum viable set.** If you install nothing else, install `agent-handoff` and
`role-bootstrap`. Those two cover the two failures that cost the most: losing state
between sessions, and re-explaining a role on every turn.

## Usage

### The decision table

| You are about to… | Use |
|---|---|
| Hand a half-finished task to another agent or session | `agent-handoff` |
| Ask "what did we actually decide" after weeks of logs | `decision-extractor` |
| Write down a rule everyone keeps re-litigating | `governance-extractor` |
| Start a turn as a specific role in a repo that already defines roles | `role-bootstrap` |
| Decide whether an agent may act alone or must escalate | the `*-governance` skill for that role |
| Restructure the team | `team-org-review` |
| Notice the same incident happening again | `team-process-improve` |

### A worked sequence

```text
Session 1  governance-extractor   → rules[] with evidence, review queue for the weak ones
           role-bootstrap         → each role now loads its own rules instead of being told
Session 2  dev-exec-governance    → implementation proceeds; stops only on the 3 named cases
           agent-handoff          → envelope carries state to session 3
Session 3  decision-extractor     → the ledger of what closed and what is still owed
Weekly     team-process-improve   → which signals are recurring
Monthly    team-org-review        → is the chart still the one we designed
```

### Design rules shared by every skill

1. **A rule you cannot check is not a rule.** Every normative statement in this library
   ships with a pass/fail check, a stop-condition, or a script.
2. **Quote, or it did not happen.** Claims carry a file, a locator and a verbatim quote.
   No quote, no claim.
3. **Two independent evidence beats one strong opinion.** A single observation becomes a
   review item, never a rule.
4. **Empty is honest; filled-in is indistinguishable from a fact.** When the source does
   not say, the output says `UNKNOWN` / `insufficient_evidence`.
5. **Structure over prose.** Envelopes, ledgers and rule tables survive summarisation.
   Narratives do not.

## Repository layout

```text
skills/            the ten skills, each self-contained
docs/              background, intent, architecture, getting started
scripts/           validate-skills.py — frontmatter + language + link gate
.github/           issue templates, CI that runs the validator
```

## Crisp Lab

Crisp Lab is a small research group working on one question: **what does engineering
process look like when most of the team is made of agents and one human has to stay
accountable for the result?**

We do not build agent frameworks. We build the boring layer around them — the handoff,
the ledger, the rule set, the review — because that layer is where projects actually die.
Everything here is used on real work first and published second.

Full introduction, maintainers and how we work: [`TEAM.md`](TEAM.md).

## Contributing

Bug reports, new skills and counter-examples are all welcome. Read
[`CONTRIBUTING.md`](CONTRIBUTING.md) first — the bar for a new *rule* is deliberately
high, and the bar for a new *failure mode* is deliberately low.

## License

MIT. See [`LICENSE`](LICENSE).
