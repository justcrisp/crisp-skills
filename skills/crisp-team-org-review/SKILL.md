---
name: crisp-team-org-review
description: "Review whether a multi-agent team's organization is sound — an overall verdict first (five-dimension scores plus the single most fatal issue), then the detailed review (six defect classes plus a dry-run walkthrough, a risk table and a paste-ready patch). Use it to review role definitions (agent directories such as `agents/`), system md (`AGENTS.md` / `CLAUDE.md`), permission config and handoff protocols, judging whether following the text will fail rather than whether it reads well. Triggers: 审视团队, 角色定义是否合理, agent 分工评审, 协作体系评审, 多智能体组织架构, 团队组织体检."
version: "1.0.0"
license: MIT
---

# Multi-Agent Team Organization Review

One line: **Is this team "apparently" sound — and would following the text fail? The second question is the point.**

Most organization reviews fail at the same spot: after reading seven role definitions the reviewer finds the split clear and the duties explicit, and concludes "broadly sound, strengthen coordination". The genuinely fatal problem — a role asked to do something it has no tool for — only surfaces when you **walk the text through, step by step**.

## 1. When to use / when not to use

**Use**:
- Someone asks "is this agent setup sound", "are the role boundaries wrong", "can we hand it the work".
- You just took over a multi-agent project and want a health check before assigning tasks.
- The team was just restructured (roles split / merged / renamed) and you need to confirm no contradictions were left behind.
- An incident occurred where "executing per the role definition got stuck / did the wrong thing", and you need to tell a config problem from an execution problem.

**Don't use**:
- You only want the wording of a role definition polished (that is editing, not review).
- Prompt tuning for a single-role project.
- You need to judge "should we build this product" — that is a product review, not an organization review.

## 2. Three hard rules

**R1 Verdict first, detail second.** The decision-maker wants a judgement, not a list. The verdict must contain: a one-line conclusion + five-dimension scores + **the single most fatal issue**. Detail comes after, ordered by "would following this fail", not by file order.

**R2 Every finding must land on "what happens if you follow it".** "Strengthen coordination" and "duties could be clearer" are banned. Write instead: "`developer` following the text into a worktree gets an empty shell directory, then most likely starts rebuilding the tree, turning one undecided refactor into two."

**R3 Never edit the reviewed party's files.** A review produces a report and patch suggestions, not direct edits. Role definitions and system md belong to someone else; changes must be approved by their owner. When you find a stale sentence, list it as a "fix site" with file and section number.

## 3. Process

### Phase 0 Inventory (run the script first, don't read first)

```bash
python3 "$SKILL_DIR/scripts/inventory.py" <repo-root> --json /tmp/inv.json
```

The script is read-only. It reports: the role inventory (with frontmatter `tools`), the system md section structure, permission allow/deny, handoff files and whether git tracks them, whether the output directories named by roles exist, **template residue**, **tool gaps**, **three-state cross-references**, paragraphs duplicated across roles, and suspected second state sources.

> The script reports "config-layer facts", **not defect verdicts**. It flags "`developer` mentions build but allow has no build command" as `P0-candidate`; whether it really is P0 takes a Phase 1 walkthrough. Likewise, most "duplicated paragraphs" are necessary redundancy (the same prohibition has to be written once in every role that can commit) — only the original text tells you which.

When reading the script output, rule out two classes of false positive first, or the whole review loses credibility:
- **Stack misdetection** → treating the project's own build command as template residue. If it reports "stack unrecognized" while the repo plainly has code, first check whether the code sits in a subdirectory (e.g. `src/Package.swift`).
- **By-name reference misdetection** → a role writing `HANDOFF.md` (no path) is a **by-name reference**, not a dead link. Only a reference carrying a directory (`docs/handoff/HANDOFF.md`) must "land exactly where it points".

### Phase 1 Dry-run walkthrough (the core of this skill, not skippable)

Pick 3–5 real tasks and walk each step **using only the text**, asking "the tool / permission / file this step needs — does the text provide it?"

| Walkthrough step | Question to ask |
|---|---|
| **Startup** | A new session reads files per the "startup protocol" — can it? Do the section numbers the protocol cites still exist? |
| **Execution** | For every action the role is asked to perform, do its declared tools + allow cover it? |
| **Handoff** | Role A finishes — how does role B learn of it? Does the mechanism actually exist (or does it cite a communication tool that isn't there)? |
| **Commit** | Who may commit? Is the commit boundary stated? Will one `-A` drag every undecided change into history? |
| **Acceptance** | Does the acceptor get "a decidable criterion" or "looks about right"? |

**Criterion**: every walkthrough either returns "passes" or "fails at step N because X is missing". If you cannot name the failure point, the walkthrough was not done — that is not "no problem".

The four most common P0s in this kind of project are almost all found only by dry-running:

1. A role is told to "read git to confirm state", but the role has no Bash tool.
2. The flow is built on `worktree`, but `HEAD` contains no code directory at all (the refactor is uncommitted) → the worktree is an empty shell.
3. Roles talk to each other through a tool like `SendMessage`, and the runtime has no such tool.
4. The system md requires "commit immediately after updating the handoff file", while the same handoff file says "committing is forbidden".

### Phase 2 Verdict

Five dimensions, 10 points each, **each with a one-line reason for the deduction** (a score without a reason does not count):

| Dimension | What it asks |
|---|---|
| **Organization** | Are role boundaries clear? Any role with too many jobs, overlapping duties, or duty gaps? |
| **Handoff** | Can state cross sessions without loss? Are there two state sources? |
| **Executability** | Does following the text actually run? (Phase 1's conclusion) |
| **Traceability** | Are decisions, rulings and rework written down? Will the place they are written be swallowed by ignore rules? |
| **Consistency** | Do different files say the same thing about the same fact? Were references updated after sections were renumbered? |

The verdict body has a fixed three-part shape: (1) a one-line conclusion (including "can it be used right now"); (2) the score table; (3) **the single most fatal issue** (3–5 lines spelling out the consequence chain).

### Phase 3 Detailed review: six defect classes

Go class by class; for each give "how many, where, and what happens if you follow it". Check items and grep commands are in `references/org-checklist.md`.

| # | Defect | Typical manifestation |
|---|---|---|
| 1 | **Capability gap** | The role must do something, and tools/allow have no matching capability |
| 2 | **Semantic drift** (template residue) | Traces lifted wholesale from another stack: a foreign package manager, build-output directory, business concept |
| 3 | **Boundary overlap** | Two roles can edit the same class of file / make the same decision |
| 4 | **Boundary gap** | Nobody owns something (especially "config changes", "retrospectives", "cross-role arbitration") |
| 5 | **Protocol contradiction** | Two rules negate each other; one file contradicts itself |
| 6 | **Traceability break** | Something that should be recorded isn't, or lands in a directory ignored by `.gitignore`, or is recorded without an evidence level |

**Ordering principle**: first "following it necessarily fails" → "following it does the wrong thing" → "following it works but leaves debt". Within a level, by blast radius.

### Phase 4 Risk

The risk table lists only items that **cause rework or misjudgement**, not unfalsifiable ones like "communication cost may rise".

| Column | Requirement |
|---|---|
| Trigger | Specific to "under what circumstances it happens" |
| Consequence | Specific to "who does what an extra time" |
| Mitigation | An executable action, not "pay more attention" |
| Evidence level | `measured` / `per X's report` / `inferred (not measured)` |

**Anything not measured must be marked.** For example, "in a non-interactive session, is an unauthorized command denied or left hanging" depends on the CLI version — you may only mark it "not measured, needs a trial run", not write "it will hang".

### Phase 5 Output

The report skeleton is in `references/report-template.md`. Three deliverables:

1. **Verdict** (the decision-maker reads only this)
2. **Detailed review** (six defect classes + risk table)
3. **Paste-ready patch**: which file, which section, changed to what. **Never edit** — only hand over the patch.

## 4. Anti-patterns (stop when you see one)

| Anti-pattern | Why it is dangerous |
|---|---|
| "Broadly sound, strengthen coordination" | Unfalsifiable — equivalent to no review at all |
| Commenting file by file in order | The reader finishes without knowing what is most urgent |
| Read only, never run | Five P0s are all hidden inside paragraphs that "read smoothly" |
| Writing "should" as "must" | Overreach. The review gives judgements and options; the owner decides |
| Editing someone else's files | Even when correct, it breaks the "whoever changes it owns it" chain |
| Reporting a pile of false positives | **A rule that misfires trains people to ignore rules** — that is a failure of rule design, not of the executor |

## 5. Self-check after producing

- [ ] The verdict fits on one screen and contains "the single most fatal issue"
- [ ] Every one of the five scores carries a reason for the deduction
- [ ] Every detailed finding states "what happens if you follow it"
- [ ] Every unmeasured item carries an evidence level
- [ ] The patch names file + section, and nothing was edited directly
- [ ] The report contains no criterion-free verbs such as "strengthen", "improve", "optimize" standing alone
