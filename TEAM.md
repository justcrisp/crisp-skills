# Crisp Lab

> A small research group studying how humans and agent teams work together —
> and publishing the process artifacts that survive contact with real work.

## What we work on

One question, asked from several directions:

**When most of an engineering team is made of agents and one human stays accountable for
the result, what does the process have to look like?**

That question decomposes into things that are boring to talk about and decisive in
practice:

- How does state survive when the session ends?
- How does a decision stay citable three months later?
- How does a rule stop being folklore and start being a check?
- How does the accountable human avoid becoming a message queue?

We do not build agent frameworks or orchestration engines. We build the thin layer around
them — handoff, ledger, rule set, review — because that layer is where multi-agent
projects actually fail, and it is the layer nobody wants to write.

## How we work

Four commitments, and they are the same ones the skills encode:

1. **Real work first, publication second.** Nothing here is designed for a demo. Every
   skill was written after a specific failure, in a project that had to keep shipping.
2. **Evidence before rules.** A claim needs a source, a locator and a quote. A rule needs
   two independent pieces of evidence. This applies to our own writing.
3. **Enforcement before exhortation.** If a rule cannot be checked by a script, a
   stop-condition, or a named verifier, we do not ship it as a rule. We ship it as a
   pitfall and say so.
4. **Publish the failure, not just the fix.** The `references/pitfalls.md` files exist
   because a rule without its failure mode is a slogan.

## Maintainers

| Role | Who | Scope |
|---|---|---|
| Maintainer | *to be filled* | Release cadence, review of new skills, schema changes |
| Skill owners | *to be filled per skill* | Correctness of an individual skill's rules and scripts |

> Handles are intentionally left blank in the initial release. If you are reading this on
> GitHub and the table is still empty, open an issue — that is a documentation bug, not a
> statement about the team.

## Get in touch

- **Bugs and skill requests** — GitHub issues (templates provided).
- **Design discussions** — GitHub Discussions, or an issue tagged `design`.
- **Anything that involves a real project's internals** — do not open a public issue.
  Reduce it to the pattern first; that reduction is usually the contribution.

## Citing

If you use this library in writing, cite the repository:

```text
Crisp Lab. (2026). Crisp Skills: A governance library for human–agent engineering teams.
https://github.com/crisplab/crisp-skills
```

## A note on the name

"Crisp" is not an acronym. It is the property we keep optimising for: a rule set small
enough to hold in your head, sharp enough to settle an argument, and short enough that
people actually read it.
