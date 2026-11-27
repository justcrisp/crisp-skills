# Checklist for the six defect classes

For each class: **how to look** (runnable commands), **decision rule** (what counts as a defect), **the most common false positive in this class** (so noise does not become a conclusion).

In the commands, `<R>` is the repo root, `<A>` is the role directory (e.g. `agents/`), `<S>` is the agent runtime's settings file (e.g. `.claude/settings.json`).

---

## 1. Capability gap

The role is asked to do something and has no matching tool or permission.

### How to look

```bash
# Tools each role declares
for f in <R>/<A>/*.md; do printf "%-24s " "$(basename "$f")"; grep -m1 '^tools:' "$f" || echo "(not declared)"; done

# Permission list
cat <R>/<S> | python3 -m json.tool | sed -n '/allow/,/]/p'

# Action verbs appearing in role text
grep -rnoE "git (log|status|diff|commit|merge|worktree)|swift build|xcodebuild|bash scripts|grep -rn" <R>/<A>/
```

### Decision rule

**All three must hold for it to count as a gap**:
1. The role text explicitly requires the action (not "may" but "must / should").
2. The role's `tools:` declaration has no matching tool (e.g. no `Bash`).
3. The `allow` list in the settings file has no matching command either.

If one is missing, it is not a gap. Common false positives:
- The role declares the `Grep` tool and the text also mentions `grep -rn` → **not a gap**; the Grep tool covers it.
- `allow` contains `Bash(swift:*)` and the text says "build" → not a gap.

### Typical incident in this class

A role says "read git only to confirm working-tree state, do not commit", and `tools:` has no `Bash`. The executor entering that role can only read files, so **it invents a "the working tree is clean" conclusion** — it cannot read `git status` and still has to answer. That is more dangerous than an error.

---

## 2. Semantic drift (template residue)

Role definitions, permission config and system md carry traces of **another stack**.

### How to look

```bash
# First confirm which stack this project is
ls <R>/{package.json,go.mod,Cargo.toml,pyproject.toml} <R>/*/Package.swift 2>/dev/null

# Then look for tokens that do not belong to it
grep -rniE "pnpm|npm install|yarn|node_modules|\.next/|\.nuxt/|webpack|vite|coverage/|__pycache__|go mod|cargo build" <R>/<A>/ <R>/AGENTS.md <R>/CLAUDE.md <R>/<S> 2>/dev/null
```

### Decision rule

A token belongs to stack A, and the project has **no marker file for stack A at all** → template residue.

**Must be excluded**: projects that genuinely use several stacks at once (e.g. a Swift client plus Node build scripts). Then it is not residue.

### Typical incident in this class

A Swift macOS project's role definitions say `pnpm install` and `Bash(pnpm:*)`, the deny list bans `.next/` `.nuxt/` `coverage/` `out/`, and the design role is still discussing "the login flow". **These are not typos — they are a whole template moved over unedited.** The executor runs `pnpm install` as written, gets stuck on "command not found", and then finds its own way around.

**Why this class should be fixed first**: it pollutes three places at once — role text, permission config, acceptance criteria. One fix has to touch every site.

---

## 3. Boundary overlap

Two roles can edit the same class of file, or both can make the same decision.

### How to look

```bash
# Writable paths each role declares
grep -rnE "only .?git add|writable|commit boundary|allowed to write|output" <R>/<A>/*.md

# The same paragraph appearing in several role files (multiple sites)
# Use the duplication section of inventory.py, or:
awk 'length>40 && !/^\||^#|^>|^---/ {print}' <R>/<A>/*.md | sort | uniq -d
```

### Decision rule

Two roles both have write access to **the same path** → overlap. Typical: `designer` and `developer` can both edit `design/`; `director` and `rd-manager` can both edit the settings file.

**Note**: a shared **read-only** input is not overlap. Everyone reading `HANDOFF.md` (the handoff file) is design intent, not a defect.

### Options for handling (do not jump straight to "must split")

| Option | When to choose it |
|---|---|
| Converge on a single owner | The file has a clear owner and the other party only "touches it in passing" |
| Keep the overlap but add arbitration | Both genuinely need it; coordinate via a "whoever changes first reports it" rule |
| Split by content | Different sections of one file belong to different roles (the section boundaries must be marked inside the file) |

---

## 4. Boundary gap

Nothing owns a given matter.

### How to look

Write a list of "things this kind of project must have someone in charge of" and ask "who owns it" for each:

- [ ] Config changes (the settings file, the role definitions themselves)
- [ ] Cross-role arbitration (who rules when two roles' conclusions conflict)
- [ ] Retrospectives (who writes them, where, how often)
- [ ] Handoff file maintenance (who keeps it from going stale)
- [ ] Dependency and build-entry changes
- [ ] External position (who may say "ready to release")
- [ ] Acceptance criteria (who sets the criterion, who executes it)

```bash
for k in config settings.json arbitration retro handoff acceptance release; do
  printf "%-12s " "$k"; grep -rl "$k" <R>/<A>/ | tr '\n' ' '; echo
done
```

### Decision rule

A must-own matter is only *mentioned* across **all** role files and never *assigned* → gap.

**The three most easily missed**: config changes, retrospectives, arbitration. All three are classic cases of "looks like everyone's job, actually nobody's".

### Typical incident in this class

Retrospectives are written into `designer`'s role definition, and `designer` is one of the subjects being reviewed — **reviewing itself**. Meanwhile `director` also has a paragraph of retrospective duty. Both exist, so neither counts.

---

## 5. Protocol contradiction

Two rules negate each other, or one file contradicts itself.

### How to look

```bash
# Find multiple statements of the same fact
grep -rn "forbidden to commit\|must not commit\|commit immediately\|commit after updating" <R>/<A>/ <R>/AGENTS.md <R>/docs/handoff/ 2>/dev/null

# Find old "undecided" sentences that may already have been ruled on (the most deceptive class)
grep -rn "undecided\|pending ruling\|pending confirmation" <R>/docs/ <R>/<A>/ 2>/dev/null | head -40
```

### Decision rule

Two rules give opposite requirements for **the same action** → contradiction.

**Watch especially for "closed but the old sentence was never deleted"**: in one file, an earlier part says "closed (round N)" while a later section still says "undecided, must be settled before implementation". This is the most expensive class, because it makes the executor do the right thing under the old reading and still be marked wrong.

### Handling principle

A contradiction is not "pick one and execute" — it is **reported to whoever can rule on it**. An executor picking one is making the owner's decision for them.

---

## 6. Traceability break

What should be recorded is not recorded, is recorded in a directory that gets ignored, or is recorded without an evidence level.

### How to look

```bash
# Do the key output directories exist, and are they empty
for d in docs/prd qa-reports docs/feedback docs/governance docs/retrospectives; do
  [ -d "<R>/$d" ] && echo "$d: $(find "<R>/$d" -type f | wc -l) files" || echo "$d: missing"
done

# Will ignore rules swallow these directories
git -C <R> check-ignore -v docs/retrospectives/ 2>/dev/null

# Are handoff / ruling files actually in the repo
git -C <R> ls-files docs/handoff docs/governance | head
```

### Decision rule

1. A role definition requires "output lands in X", and X does not exist or is empty → break.
2. X exists but is ignored by `.gitignore` → **a more hidden break**: present locally, absent from the repo, lost when you change machines.
3. Ruling / acceptance records carry no evidence level (`measured` / `per X's report` / `inferred`) → break. Without a level, later readers cannot tell whether they may cite it.

### Typical incident in this class

The retrospective directory is ignored wholesale by `.gitignore`, on the grounds that "it holds multi-megabyte conversation-export PDFs". As a result **retrospectives never reach the repo**, which directly conflicts with the system md's "produce a retrospective at the end of every milestone". The correct fix is to narrow the ignore rule (ignore only the PDFs), not to cancel retrospectives.

---

## Appendix: how to handle false positives

**A rule that misfires trains people to ignore rules.** If six of ten review findings are noise, the reader skips the whole set — and the four real ones get skipped with it.

So before each finding goes into the report, ask: **"could this be my mistake?"** If so, either add evidence, or downgrade it to "to be confirmed" and state what would confirm it.

Better to miss three real ones than to add one false one.
