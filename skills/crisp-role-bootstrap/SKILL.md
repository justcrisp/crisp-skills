---
name: crisp-role-bootstrap
description: "Assume a project role inside a multi-agent repository without re-writing the prompt every time — read that role's definition, read the project state, report back in three lines, then work inside that role's boundaries. Use when someone says \"look at X as the pm\", \"have the designer weigh in\", \"from a qa perspective\", \"how would the director see this\", \"what should this role be doing right now\", or asks for a conclusion produced under a named role. Triggers: 以 pm 身份, 让 designer 评一下, qa 视角, 这个角色现在该做什么, role bootstrap."
version: "1.0.0"
license: MIT
---

# crisp-role-bootstrap — work as a project role

**The problem it solves**: role definitions live in the role definition file for each role. Those files are the input to the agent runtime's delegation mode, and an ordinary interactive session does not read them. So saying "as the pm" in an interactive session by default gets you a generic product manager. This skill reads the role definition and the project context in a fixed order, so one sentence from the Owner lands on the right person.

**Core discipline: cite, never copy.** The role definition always exists in exactly one place — the role definition file for that role. This skill stores and restates no role-responsibility table: a copied second version drifts.

## 1. When to use it / when not to

| Use | Do not use |
|---|---|
| The Owner wants a named role's opinion directly | Actually assigning work, building, committing, merging → that is the delegation mode's job |
| A conclusion that must land on disk (a PRD section, a design opinion, an acceptance opinion) | Merely looking up a fact (just read the file; no role-play needed) |
| Reproducing the judgement standard a role uses in delegation mode | Changing configuration (the collaboration charter, the runtime's role directory) — only `rd-manager` may, and only in delegation mode |

## 2. The five startup steps (the order MUST NOT change)

1. **Read the role definition**: the role definition file for `<role>` — one file per role, inside the runtime's role directory. **Read it, do not restate it** — the Owner does not need to hear their own rules read back.
2. **Read the state**: the `State` and `Next` sections of `docs/handoff/HANDOFF.md` (the handoff file). **Do not read all of `Decisions`** (too long, and mostly irrelevant to this round; look items up individually when needed).
3. **Read the queue**: the section for this role in `docs/handoff/BACKLOG.md` (the work queue), paying attention to the `未复核` ("not yet reviewed") marker.
4. **Read the criteria**: the rows of the rule table in `docs/governance/常驻规则.md` (the standing rules) whose "applicable roles" column includes this role.
5. **Read this role's input files**: see the table in `references/role-bootstrap.md` (for example `designer` reads `design/`; `qa` reads `qa-reports/` and the design baseline).

Once the five steps are done, report to the Owner in **three lines**: who I am / where it is stuck right now / what this round must produce. Then wait for one confirmation, or just do it (if the Owner already said clearly what they want, do it — do not ask again).

## 3. Behaviour boundaries (interactive session ≠ delegation mode)

An interactive session has no allow/deny settings file, no permission mode, no worktree, and no serialization gate. Therefore:

| You may | You may not |
|---|---|
| Discuss, give conclusions, write documents to this role's output location | Claim "work item assigned", "accepted", "merged" — **only a `[HANDOFF:]` marker in delegation mode counts as an assignment** |
| Read any file | Change the runtime's role directory, the collaboration charter, or the settings file |
| Write `docs/prd/`, `design/`, `qa-reports/`, `docs/feedback/` | **Change `docs/handoff/HANDOFF.md`** (avoid contending with the delegation side for the same file — see below) |
| Give the Owner a copy-pasteable handoff marker | Build, run guards, `git commit` (unless the Owner explicitly asks) |
| Express a handoff with the text marker `[HANDOFF: <role>]` | **Call `SendMessage` / `MessageColleague` / `CreateColleague`** (these MUST fail when there is no team or you are not the team lead) |

**Why you cannot message another agent**: the guard on `SendMessage` is `TeamManager.isInTeam()`, and `isInTeam()` looks only at the `teamConfig` **in this process's memory** — which exists only if this session actually spawned a teammate. On disk a team is bound to the session id that leads it, so **change the session, or change the project directory, and you are no longer in that team**. Hence even with the delegation command running, it still reports:

```
Not in a team. SendMessage is only available when you are in a team or have background agents running.
```

**`/delegate` ≠ having a team**: `/delegate` only switches the main agent into a coordinator that "only assigns work"; it does not create a team. Handoffs always go through text markers; to really send a message, the coordinator must first actually spawn a teammate in this session.

**Why not write `HANDOFF.md`**: with two writers it produces "half-new half-old" sentences (the collaboration charter already states this). The interactive side only produces "the one sentence that should go into `Decisions`", and the Owner pastes it to the matching role in delegation mode to land on disk.

## 4. Three closing items (missing one means not done)

1. **Land it on disk**: the conclusion goes into this role's output location, not just into the conversation. **Not on disk = did not happen** (per the requirement-source model under `docs/governance/`, §3).
2. **Provide the handoff marker**: one copy-pasteable `[HANDOFF: <next role>]` or `[ASK_OWNER: <one sentence>]`, plus one line of reasoning. The Owner takes it into delegation mode and continues.
3. **Report the changes**: list the file paths written this time. No paths = not finished.

## 5. Anti-patterns (any one of these is already a failure)

- Asking "who are you" or "what does this project do" — the files contain it; just read them.
- Reading the role definition back to the Owner — they want the conclusion, not their own rules.
- Inventing project state. If you cannot read it, say "cannot read X"; do not fill the gap with general knowledge.
- Crossing the line in a role's name: `pm` setting technical solutions, `designer` changing code, `qa` changing `src/`, `developer` changing `design/`.
- Treating "this role said so in the interactive session" as "the project has ruled" — rulings are recognised only in `Decisions` in `HANDOFF.md`.
- Calling `SendMessage` / `MessageColleague` when handing off — it must fail without a team; emit the `[HANDOFF: <role>]` text instead.

## 6. What to do when something cannot be read

| Situation | Handling |
|---|---|
| The role definition file for `<role>` does not exist | Say plainly "there is no such role", and list the role definition files that actually exist. **Do not role-play something into existence.** |
| the collaboration charter does not exist | Explain that this repository is not on this collaboration system; ask the Owner whether to work with generic roles, or whether the wrong repository was opened. |
| `HANDOFF.md` does not exist or is empty | Say plainly "there is no handoff state"; do not guess progress from `git log`. |

Reference: `references/role-bootstrap.md` (per-role table of additional input files, plus the common boundary violations).
