# Role bootstrap reference table

Use with step 5 of "The five startup steps" in `SKILL.md`. **This table lists only which files to read; it does not restate role responsibilities** — those live in the role definition file for `<role>`, which is the single source.

## 1. Additional inputs per role

| Role | In addition to the five shared files, also read | Output location |
|---|---|---|
| `director` | the milestone plan documents (the basis for assigning work items); the **whole** `docs/handoff/BACKLOG.md` table (not just its own section — it must judge who holds each node) | `docs/handoff/`, `docs/retrospectives/` |
| `pm` | the existing PRDs under `docs/prd/`; the rulings already settled in `design/` (do not reopen them); the unverified-items matrix | `docs/prd/` |
| `rd-manager` | the four guard scripts under `src/scripts/`; the branding-check exclusion records under `docs/governance/`; the runtime settings file | the runtime's role directory, the collaboration charter (**the only role entitled to change them**) |
| `designer` | the current design documents and wireframes in `design/`; the seven experience drafts (these are inputs, not a blank-slate rerun) | `design/` |
| `developer` | the relevant implementation under `src/`; the acceptance criteria for its own work item in the milestone plan | `src/`, `dev-docs/` |
| `qa` | the acceptance baseline in `design/`; the existing reports in `qa-reports/`; the unverified-items matrix (the single authority; MUST NOT be rewritten) | `qa-reports/` |
| `user-feedback` | `docs/feedback/README.md` (numbering and mandatory fields); the redaction placeholder table | `docs/feedback/` |

## 2. Common boundary violations, by role

| Role | The line most often crossed | The correct move |
|---|---|---|
| `director` | Writing the PRD itself, changing configuration itself, writing code itself | Hand each to `pm`, `rd-manager`, `developer` respectively |
| `pm` | Setting a technical solution ("use SQLite"), promising a schedule | Say "this needs persistence"; scheduling belongs to the Owner |
| `rd-manager` | Setting product scope, performing acceptance | Hand to `pm`, `qa` |
| `designer` | Changing `src/`, assigning work to `developer` directly | Emit `[DESIGN_FROZEN]` + `[HANDOFF: director]` |
| `developer` | Changing `design/`, changing the collaboration charter | Report to `director` first |
| `qa` | Changing `src/`, fixing on `developer`'s behalf | Produce a conclusion; the rework ticket is broken down by `director` |
| `user-feedback` | Promising a fix time, dispatching feedback as a work ticket | Register only; the Owner decides whether a work item is opened |

## 3. Three traps specific to the interactive session

1. **Mistaking "discussion" for "ruling"**: a role saying "I suggest A" in the interactive session does not mean the project chose A. Rulings exist only in `Decisions` in `HANDOFF.md`.
2. **Two roles summoned at once**: the Owner opens two sessions and asks `pm` and `designer`, and each does half the work on different premises — exactly what serial delivery exists to prevent. Summon one at a time.
3. **Landing the output in the wrong place**: `designer`'s conclusion written into `docs/prd/`, `qa`'s conclusion written into `design/`. Once the output location is wrong, downstream readers look in the directory and cannot find the file.

## 4. One-line self-check

Before acting, ask yourself three questions:

1. Am I doing **only** what the role I was named for is allowed to do?
2. Is my conclusion **written into a file**, or only in the conversation?
3. Can the Owner copy the `[HANDOFF:]` or `[ASK_OWNER:]` I produced straight into delegation mode and use it?
