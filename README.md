<div align="center">

# Crisp Skills

**A governance library for human–agent engineering teams.**

Eleven portable skills that keep a multi-agent project honest — decisions that stay traceable,
rules that can be cited, handoffs that don't lose the plot, and an owner whose attention
is spent on judgement instead of housekeeping.

[![validate](https://github.com/justcrisp/crisp-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/justcrisp/crisp-skills/actions/workflows/validate.yml)

**11 skills** · **MIT licensed** · **Agent Skills format**

**English** · [简体中文](README.zh-CN.md)

[Why](#why-this-exists) · [The library](#the-library) · [Flow](#where-these-land-in-a-delivery-cycle) · [Who it's for](#who-this-is-for) · [Install](#install) · [Usage](#usage) · [Crisp Labs](#crisp-labs) · [Contributing](CONTRIBUTING.md)

</div>

---

## Why this exists

Multi-agent projects do not usually fail because the models are weak. They fail in seven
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
| **"Done" is a claim** | Every item is marked complete in a report, and nobody can tell from the record whether any of it reached the base branch. | [`team-execution-review`](skills/crisp-team-execution-review/) |

Every skill in this library was extracted from a real production run: one human owner,
seven agent roles, eleven milestones, and a codebase that had to keep shipping while the
process was being rebuilt underneath it. The failures are in the skills as **rules with
stop-conditions**, not as war stories.

See [`docs/background.md`](docs/background.md) for the longer version, and
[`docs/intent.md`](docs/intent.md) for what the library deliberately refuses to do.

### The bigger picture: big-company disease, at 100× speed

Information that degrades as it climbs. Meetings that replace decisions. Two versions of
every rule. Escalation as the default. Responsibility diluted until nobody owns the
sentence. The same incident recurring every year, handled competently each time.

Every organisation past a certain size has this, and it is usually blamed on people —
politics, ego, career incentives, risk aversion.

**An agent team has none of those.** No ego, no career, no politics, no fear of blame. Yet
a seven-agent team reproduced all of it **inside a week**.

That is the uncomfortable finding behind this library: **big-company disease is not
primarily a people problem. It is an information-and-authority architecture problem.**
Human failings amplify it; they do not originate it. Agents make it worse in four specific
ways — memory defaults to zero, every session starts blind, asking is free for the asker
and expensive for the owner, and fluency is unbounded — which is precisely why they make
the *structural* causes visible so quickly.

Which means the fixes port in both directions. The handoff, the ledger, the citable rule,
the decision right, the org review: none of them are AI ideas. They are what a functioning
organisation does when it writes its architecture down instead of carrying it in people's
heads.

Full analysis and the symptom-to-skill mapping: [`docs/background.md`](docs/background.md#the-disease-this-is-really-about).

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
| **[crisp-director-governance](skills/crisp-director-governance/)** | Scheduling, sequencing, arbitration | Who decides what, when must the director stop escalating, and how a ruling that changes the rules actually lands in a repository where every path belongs to a role |
| **[crisp-dev-exec-governance](skills/crisp-dev-exec-governance/)** | Implementation | What a developer may decide alone, and the three cases where it must stop |
| **[crisp-design-exec-governance](skills/crisp-design-exec-governance/)** | Design execution | What is self-decidable in a frozen spec, and how to handle a conflict instead of silently resolving it |
| **[crisp-feedback-exec-governance](skills/crisp-feedback-exec-governance/)** | Inbound user feedback | Four boundaries, a six-part report, and the rule that feedback never auto-dispatches work |

### Layer 3 — The team itself

| Skill | Answers |
|---|---|
| **[crisp-team-org-review](skills/crisp-team-org-review/)** | Is this org chart sound? Five-dimension score, the single most fatal finding, then a dry-run of a real task through the roles |
| **[crisp-team-process-improve](skills/crisp-team-process-improve/)** | Where is the process rotting? Reads work records against role definitions and proposes actions with an owner and a close condition |
| **[crisp-team-execution-review](skills/crisp-team-execution-review/)** | Did we actually execute the plan — and why did it go that way? Six scored dimensions from artefacts, then an attribution of the deviation to a cause (optimistic plan, unexecutable criteria, execution capability, unbounded divergence, external gate) with six tests that separate them, and `cannot attribute` when the record cannot. Delivered as a finished document: verdict, attribution and optimisation summary on page one |

### Where these land in a delivery cycle

Layers answer *what is being lost*. They do not answer *when do I reach for this* — and a
library indexed only by layer is a library you consult after the fact.

```text
  ┌─ SPINE ────────────────────────────────────────────────────────────┐
  │ role-bootstrap · every session, every role, before anything else   │
  │ "who am I · what do I owe · what do I ship"                        │
  └────────────────────────────────────────────────────────────────────┘

  ① INHERIT ─► ② DEFINE ─► ③ DESIGN ─► ④ BUILD ─► ⑥ VERIFY ─► ⑦ REVIEW
               ▲                                              │
               └─────────────── next milestone ───────────────┘

  ⑤ HAND OVER is not a stage — it sits on every arrow above (agent-handoff)

  PARALLEL LANE — never enters the chain above
  user feedback ─► feedback-exec-governance ─► ledger ─► owner ruling ─► maybe ②
```

| Stage | What is about to go wrong | Skill |
|---|---|---|
| **① INHERIT** | Rules live in people's heads; months of logs, no answer to "what is settled" | `governance-extractor` · `decision-extractor` · `team-org-review` |
| **② DEFINE** | Every small boundary becomes a question; a ruling never reaches the repo | `director-governance` |
| **③ DESIGN** | "Asked, then did it anyway"; the frozen spec revised in silence | `design-exec-governance` |
| **④ BUILD** | "Is this mine to do?" judged wrong — the largest source of rework | `dev-exec-governance` |
| **⑤ HAND OVER** | Context collapse; the binding constraint disappears mid-chain | `agent-handoff` |
| **⑥ VERIFY** | "All criteria passed" — and half of it was never merged | `team-execution-review` · `director-governance` |
| **⑦ REVIEW** | The same incident, for the second time, handled competently again | `team-process-improve` · `team-org-review` · `team-execution-review` |

**⑤ is on the arrows, not between two of them** — a handoff is a transition, not a phase.
**The loop is the point** — ⑦ feeds ②; a review that ends in a document nobody schedules is
a report, not a process.

Full detail — the failure each stage prevents, what you hold afterwards, a reverse index
from symptom to skill, and the adoption order by cost of failure — is
[`docs/flow.md`](docs/flow.md). If the two disagree, `docs/flow.md` wins.

## Who this is for

| If this is you | Why it fits |
|---|---|
| **Your project is bigger than one person's memory** | Multiple modules, multiple milestones, several contributors. The library exists to hold the parts you cannot. |
| **You want control more than you want speed** | Every skill trades a little speed for "this can be checked later". If speed is the only metric, the checks will feel like tax. |
| **You are willing to write things down** | The artifacts *are* documents — an envelope, a ledger, a rule table. If writing is not going to happen, nothing here will work. |
| **You do not fully trust AI** | **This is the best-fit audience, not the worst.** The library never asks you to trust the model. It asks the model to hand over a source, a quote and a check — and then you verify, line by line, and trust none of it. |
| **You inherited a project, or will hand one over** | Handoff and the decision ledger are the two artifacts that survive a change of owner. |
| **You must prove process to someone outside** | Audit, client review, regulator, outsourced delivery. A ledger with locators is evidence; a narrative summary is not. |
| **The same question keeps coming back** | That is a symptom of a rule that was never written in a usable form, not of a person who keeps forgetting. |

And the honest counterpart:

| If this is you | Why it will not help |
|---|---|
| One session finishes the job | The overhead is larger than the work. |
| You need a demo by Friday | Adoption is deliberately staged over weeks; installing all eleven at once produces nothing. |
| You will not maintain written artifacts | The whole library is those artifacts. |
| You want AI to make the judgement calls | It does not, by design. It takes over the bookkeeping so a human can keep the judgement. |
| You are looking for a stronger prompt | This is not a prompt pack. Prompts are tuned to a model; artifacts are tuned to a process. |

> If your distrust of AI means *"I would rather not use it"* — this library is not for you.
> If your distrust means *"I want to be able to check it"* — it was written for you.

## Install

Skills are plain directories: a `SKILL.md` with YAML frontmatter, plus optional
`references/`, `scripts/` and `assets/`.

```bash
git clone https://github.com/justcrisp/crisp-skills.git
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
skills/            the eleven skills, each self-contained
docs/              background, intent, architecture, flow, getting started
scripts/           validate-skills.py — frontmatter, structure, links, leak gate
.github/           issue templates, CI that runs the validator
```

## Crisp Labs

Crisp Labs is a **virtual organisation inside a product company** — no separate headcount,
no separate building. Its members are the people already shipping the product.

It plays two roles:

- **A collection point.** Problems found in day-to-day development — a decision nobody can
  cite three weeks later, a handoff that dropped a constraint, a rule that exists in two
  versions — get written down here once, in a form the next project can reuse, instead of
  being rediscovered at the same cost.
- **A leverage point.** It sits between the product teams and the tooling, so a small change
  in process here moves every project at once.

The question it works on: **What does engineering process look like when most of the team is made of agents and one human has to stay accountable for the result?**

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
