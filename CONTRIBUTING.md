# Contributing to Crisp Skills

Thanks for wanting to help. This library has an unusual contribution policy, so read this
page before opening a PR — it will save you a rewrite.

## The one rule that explains the rest

> **The bar for a new *rule* is deliberately high. The bar for a new *failure mode* is
> deliberately low.**

A failure mode is an observation: "this happened, here is the transcript, here is what it
cost." We want lots of those. A rule is a normative claim that will be applied by people
who were not in the room, so it needs independent evidence and a way to check compliance.

## What we accept

| Contribution | Bar | Where it goes |
|---|---|---|
| A new failure mode with a reproducible trace | Low — one clear case is enough | `references/pitfalls.md` in the relevant skill |
| A sharper stop-condition for an existing rule | Medium — must be decidable | The skill's `SKILL.md` |
| A new rule | **High — two independent pieces of evidence, plus a check** | `SKILL.md` + evidence in the PR description |
| A new skill | **High — see below** | `skills/crisp-<name>/` |
| A fix to a script | Medium — must not change output for existing fixtures | `scripts/` |
| Translation / wording | Low | Anywhere, but do not change normative strength |

## What we reject

- **Advice without a failure behind it.** "It is best practice to…" is not a rule.
- **Rules that cannot be checked.** If nobody can tell whether it was followed, it is a
  slogan. Turn it into a pitfall instead.
- **Vendor lock-in.** A skill must not require one specific runtime unless the skill *is*
  about that runtime. Name the capability, not the product.
- **Real project internals.** No customer names, no private paths, no ticket ids from a
  system the reader cannot access. Reduce to the pattern.
- **Softening a negative result.** If a check failed, the skill says it failed.

## Skill format

```text
skills/crisp-<name>/
├── SKILL.md              required
├── references/*.md       optional — rules, schemas, pitfalls
├── scripts/*.py          optional — must run on python3 stdlib only
└── assets/*              optional — templates
```

`SKILL.md` frontmatter:

```yaml
---
name: crisp-<name>
description: >
  One paragraph. What it does, when to use it, and the words a user would actually say.
  Include a `Triggers:` list of 3–6 short phrases in the language your users speak.
version: "1.0.0"
license: MIT
---
```

Then, in the body: **Activation → Design principles → Workflow → Failure recovery →
Anti-patterns → Worked example**. That order is not decorative; the anti-patterns section
is what stops a skill from being used as a rubber stamp.

## Before you open a PR

```bash
python3 scripts/validate-skills.py
```

This checks frontmatter completeness, `SKILL.md` presence, internal link targets, and that
no script imports anything outside the standard library. CI runs the same command; a red
check means the PR is not reviewable yet.

Then confirm, in the PR description:

- [ ] Every normative statement I added has a check, a stop-condition, or a named verifier.
- [ ] Any claim I added carries a file, a locator and a verbatim quote.
- [ ] I did not weaken an existing rule's normative strength while editing its wording.
- [ ] No real names, emails, hostnames, absolute paths with a username, or private ticket ids.
- [ ] `python3 scripts/validate-skills.py` exits 0.

## Versioning

Skills are versioned individually in their frontmatter, following semver:

- **patch** — wording, typos, a sharper example
- **minor** — a new rule, a new pitfall, a new script flag
- **major** — a rule removed, a stop-condition changed, an output schema changed

The repository `CHANGELOG.md` records skill-level bumps, not individual commits.

## Review

One maintainer review is enough for a pitfall or a wording fix. A new rule or a new skill
needs two, because the failure mode of this library is a rule set that grows until nobody
reads it.

## Code of conduct

Participation is covered by [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md). Technical
disagreement is welcome and expected; the library is built on the assumption that most
first drafts of a rule are wrong.
