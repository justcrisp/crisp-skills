# Add / subtract / replace pattern library

Read this table first to decide which column applies, then read the matching section for how to do it.

| Symptom | Column | Why |
|---|---|---|
| Nobody owns something | **Add** | A boundary gap can only be closed by adding a role or a duty |
| The same class of judgement keeps going wrong | **Add** (a criterion) | Add a criterion, not an explanation |
| A check that could be automated is left to memory | **Add** (script / guard) | A check kept in someone's head will be missed |
| Two state sources coexist | **Subtract** | Two will inevitably diverge; whichever you keep, the other must go |
| The same duty written in two places | **Subtract** | Keep one, and name the "single producer" |
| A rule's justification depends on a fact that will change | **Subtract** or **Replace** | Either make the justification permanent, or delete it |
| Config carries traces of another stack | **Subtract** | Template residue pollutes text, permissions and criteria at once |
| One role carries two classes of judgement | **Replace** (split) | Mixed together, both classes suffer |
| Role name does not match the actual duty | **Replace** (rename + redefine) | A wrong name keeps misleading later readers |
| Method does not match its premises (e.g. "test-first" with no test target) | **Replace** (the method) | A method whose premise fails becomes empty words |
| Mechanism does not match the runtime | **Replace** or **Disable** | Disabling needs a restore condition, or someone re-enables it on their own |
| Something that should be recorded lands in an ignored directory | **Replace** (the site) | Replace the site; do not cancel the record |

---

## 1. Add

### 1.1 Add a role

**Only for a "boundary gap".** Test: list the must-own matters (config changes, cross-role arbitration, retrospectives, handoff maintenance, acceptance criteria, external position) and ask "who owns it" for each. The line nobody was assigned to is the reason to add a role.

**Three mandatory contents for a new role**:

| Item | Why it must be there |
|---|---|
| **What it does not do** | With only "what it does", the new role spreads into other people's territory. A boundary is defined by what it does not do |
| **Stop conditions** | Under what circumstances it must stop and escalate instead of deciding alone |
| **Output site** | Where its output is written. A role with no output site scatters its output into conversations |

**Cost**: one more role = one more definition to maintain, one more handoff path, one more citation that will expire. Past seven roles, first suspect that the task should be split rather than the role.

### 1.2 Add a criterion (not an explanation)

**Only when "the same class of judgement keeps going wrong".** The criterion must have the form "if you see X, it passes / fails" — never "X should be watched".

| Weak criterion | Good criterion |
|---|---|
| The handoff must be complete | The receiver can state "what was done last round, what is next" from the handoff file alone, and it matches the git log |
| Be careful not to break the design | After the change, render a screenshot and compare frame by frame with the baseline; any difference caused by terminology changes must be explainable one by one |
| Commits must be clean | Before committing, check that the staging area contains 0 PDFs / build artifacts / third-party directories |

**Cost**: every criterion needs someone to execute it. Adding a criterion without assigning an executor is adding noise.

### 1.3 Add a script / guard

**Only when "the check is mechanically decidable".** A check kept in someone's head will be missed, especially under time pressure.

**Test**: can this check be written as "input → yes/no"? If yes, it should be a script; if not (it needs intent), leave it to a human.

**Cost**: scripts misfire too. A script that misfires is worse than none — it trains people to skip the whole set. So before shipping, a script must be run once against a real repository, with every false positive reviewed.

---

## 2. Subtract

### 2.1 Delete the second state source

**Symptom**: a handoff file + a "last session summary" cache + a "current progress" board, all three describing the same thing.

**Why it must be subtracted**: three state sources do not check each other, they diverge. After the divergence nobody knows which one is right, so every time you have to re-judge — slower than having only one.

**How**: keep the one that "carries state"; downgrade the rest to "queue only" or delete them. Criterion: any state change **must be written first** to the surviving one; no other file may record state.

**Note**: before deleting, confirm nothing else references it. After deleting, sweep downstream once.

### 2.2 Delete duplicated paragraphs (converge on a single producer)

**Symptom**: the same rule appears in six role files.

**First tell the two kinds of duplication apart**:

| Type | Test | Handling |
|---|---|---|
| **Necessary redundancy** | Every execution path must be self-contained (e.g. "never `git add -A`" must be written once in every role that can commit) | **Keep.** But state in the system md that "the single authoritative wording is here" |
| **Copy-paste** | One duty written by two roles (e.g. retrospectives) | **Delete down to one site**, and name the single producer |

**Test**: is this paragraph "a constraint every role must obey" or "who does this particular thing"? The former may be redundant; the latter may not.

### 2.3 Delete expired rules

**Criterion (any one of the three → delete or change)**:
1. The rule's justification depends on a fact that has already changed ("there are currently N undecided deletions" → they are now committed).
2. The thing the rule protected no longer exists ("while the worktree is disabled…" → the worktree is back).
3. The rule negates another rule, and the other one was ruled later.

**How to change rather than delete**: swap a "fact-dependent justification" for a "fact-independent" one. Example:
- Before: "never `-A`, because there are currently N undecided deletions"
- After: "never `-A`. Historical lesson: one `-A` mixes undecided deletions with additions into a single commit, and it cannot be reverted cleanly"

### 2.4 Delete template residue

**Symptom**: the project is stack A, but the config carries stack B's package manager, build-output directories and business concepts.

**Why delete it first**: it pollutes three places at once — role text (following it runs the wrong command), permission config (allow/deny list the wrong things), acceptance criteria (checks written for the wrong stack). One fix has to touch every site.

**Test**: does the marker file for this token exist in the repo? If not → residue.

---

## 3. Replace

### 3.1 Split a role

**Symptom**: one role carries two classes of judgement (product definition + visual design; implementation + acceptance).

**Why split**: when two classes of judgement are mixed, the second gets eaten by the first — accepting your own implementation almost always passes.

**Test for splitting**: would these two classes of judgement reach opposite conclusions? If yes → must split. If no → do not split (splitting only adds handoff cost).

**Mandatory after splitting**: **move** the paragraphs belonging to the new role out of the old one — do not copy. Copying creates two sites.

### 3.2 Rename + redefine

**Symptom**: the role name implies duty A, but the role actually does B.

**Why change it**: a wrong name keeps misleading later readers, and the misleading is silent — nobody goes back to check whether name and duty agree.

**How**: rename + write one line in the definition, "this role does not own X (that is Y's)". Historical documents are not retro-renamed; annotate them with the "then-name" in parentheses.

### 3.3 Rename the method (align method with premises)

**Symptom**: the method name promises something the premises do not support. E.g. "test-first" in a project with no test target.

**How**: switch to a name the premises support ("verification-first"), and state the **restore condition** — under what circumstances the original method can come back.

**Why "just make do" is not enough**: a method whose name does not match reality makes people believe it was done when it was not. That is more dangerous than not doing it.

### 3.4 Replace / disable a mechanism

**Symptom**: the mechanism the flow depends on does not hold in the current environment (e.g. the flow is built on `worktree`, and `HEAD` has no code directory).

**How**: disable + **write the restore condition + write the substitute used while disabled**.

**Key**: disabling must state a restore condition, otherwise it is either disabled forever or someone re-enables it on their own. The restore condition must be executable: "`git ls-tree -d HEAD --name-only | grep -x src` produces output" beats "wait until the directory is fixed".

### 3.5 Replace the site

**Symptom**: something that should be recorded lands in a directory that ignore rules swallow (e.g. the retrospective directory is ignored wholesale by `.gitignore`).

**How**: **replace the site; do not cancel the record**. The common mistake is "if it cannot be stored, then do not write it" — which cancels the recording itself.

**Correct fix**: narrow the ignore rule (ignore only large files / sensitive files) so what should be committed can be.

---

## Appendix: three-column self-check

After writing the improvement list, count the three columns:

- "Add" is over 80% → you are probably taking the easy way out; go back and look for what should be subtracted and replaced.
- "Subtract" is the majority → confirm nothing depends on what you deleted (sweep downstream).
- "Replace" is the majority → confirm the new mechanism really runs **in the current environment** (not "should run").
