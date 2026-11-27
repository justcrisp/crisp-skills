# Organization review report skeleton

Copy the structure below and fill it section by section. **The verdict goes first and must stand on its own** — the decision-maker often reads only that part.

---

```markdown
# <Project name> multi-agent collaboration review

- Reviewed: <role directory> / <system md> / <permission config> / <handoff protocol>
- Reviewed on: <YYYY-MM-DD>
- Method: inventory (inventory.py) + dry-run walkthrough (N tasks)
- Evidence level: every unmeasured item is marked inline

## Verdict

**One-line conclusion**: <skeleton sound / adaptation layer unacceptable / cannot run in its current state>. <Whether it can be used right now>.

| Dimension | Score | Reason for deduction |
|---|---|---|
| Organization | /10 | |
| Handoff | /10 | |
| Executability | /10 | |
| Traceability | /10 | |
| Consistency | /10 | |

**The single most fatal issue**: <one line>.
<Expand to 3–5 lines: who fails at which step, what they most likely do after failing, what that costs.>

## 1. Dry-run walkthrough

> Using only the text, walk through every step of N real tasks.

| # | Task | Walkthrough result | Break point |
|---|---|---|---|
| 1 | <task> | passes / fails at step N | <what is missing> |
| 2 | | | |

**Conclusion**: M of N tasks do not run. K P0s in total (see below).

## 2. P0 (following it necessarily fails)

> Each entry must state: who, at which step, why it fails, and the consequence chain. Never "suggest strengthening".

### P0-1 <one-line title>

- **Symptom**: <what is written, in which file, which section>
- **Why it necessarily fails**: <the concrete missing capability / file / tool>
- **Consequence chain**: <what the executor does after failing → what that causes → who has to redo work>
- **Suggested fix**: <concrete change, landing on file + section>

### P0-2 …

## 3. Protocol contradictions (following it does the wrong thing)

| # | Contradiction | Source A | Source B | Suggested fix |
|---|---|---|---|---|
| 1 | | | | |

## 4. Organization design (structural layer)

> This section answers "is the split itself sound", independent of whether it runs.

| # | Problem | Current state | Consequence | Options |
|---|---|---|---|---|
| 1 | One role, several jobs | | | |
| 2 | Duty gap | | | |
| 3 | Boundary overlap | | | |

**Give options for each, not a single answer.** Organization design is a trade-off with no unique solution; the decision-maker needs to see the cost.

## 5. Risk

| # | Risk | Trigger | Consequence | Mitigation | Evidence level |
|---|---|---|---|---|---|
| 1 | | | | | measured / per X's report / inferred |

## 6. Paste-ready patch

> No direct edits. Only "file → section → changed to what".

```diff
--- <file path>
- <original text>
+ <new text>
```

## 7. What this review did not do

> This section stops readers from over-estimating the conclusions.

- Not measured: <list every judgement that "depends on the runtime / CLI version">
- Not covered: <files not read / scenarios not walked through>
- Not ruled on: <items inside the owner's authority, where this report only offers options>
```

---

## Filling notes

**How to pick the verdict's "single most fatal issue"**: pick the one that "will definitely go wrong if unfixed, and costs the most when it does". Not the most conspicuous one — the one with the **longest consequence chain**. Test: ask "if only one thing could be fixed, which fix removes the most downstream problems".

**Do not score everything 7–8.** A score with no discriminating power is not a score. Usable anchors:
- 9–10: every walkthrough passes, no contradictions
- 7–8: runs, but 1–2 places need a human to catch it
- 5–6: needs config changes before it runs
- 3–4: following it necessarily fails, in more than one place
- 1–2: not even "who owns what" can be stated

**Keep P0 separate from "organization design"**. P0 is "following it breaks"; organization design is "this arrangement is not worth its cost". Mixed together, the reader either thinks the organizational issues are urgent, or thinks the P0s are merely suggestions.

**"What this review did not do" is not a disclaimer.** Its purpose is to tell later readers where this report's boundary lies, so it is not mistaken for "everything has been checked".
