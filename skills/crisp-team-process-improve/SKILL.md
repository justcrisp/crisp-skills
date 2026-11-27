---
name: crisp-team-process-improve
description: "Improve a multi-agent team's process — read the work records (daily notes, retrospectives, handoff decisions, ruling log, git log) alongside the role md and system md, extract improvement actions that can actually land, and force them into three columns (add / subtract / replace) with a cost and an expiry condition each. The core stance is that the main engine of process improvement is not adding rules but removing duplication and replacing mechanisms. Use it for periodic retrospectives, governance-rule iteration, role-system adjustment, and post-incident improvement. Triggers: 过程改进, 团队复盘, 流程优化, 总结经验, 治理规则更新, 复盘出改进项."
version: "1.0.0"
license: MIT
---

# Multi-Agent Team Process Improvement

One line: **the main engine of process improvement is not "adding rules" — it is "removing duplication and replacing mechanisms".**

When a team goes wrong, the first reflex is almost always to add a rule. But every added rule adds one more site to maintain, one more justification that will expire, and one more chance to "change one place and leave five". In a realistic improvement mix, subtraction and replacement usually pay better than addition — and they take more judgement, which is exactly why they get skipped.

## 1. When to use / when not to use

**Use**:
- After a milestone or a batch of tasks, to summarise "how next time is different".
- The same error appears a second time, and you need to tell a people problem from a mechanism problem.
- The team was just restructured (roles split / merged / renamed) and you need to check no new contradictions were left behind.
- The governance rules keep growing and you need to judge what to delete and what to replace.

**Don't use**:
- You only want to know "what happened this week" (that is a status report, not improvement).
- An incident just happened and the cause is not yet clear (locate first, improve later).
- You want to score a person or an agent (process improvement targets mechanisms, not individuals).

## 2. Five hard rules

**R1 The default is not "add".** Every improvement proposal must first answer "can this be subtracted" and "can this be replaced"; only when neither can be answered is "add" allowed. Reason: addition carries an ongoing cost (each new rule is one more site), while subtraction and replacement are usually one-off costs.

**R2 Two of the same kind make a pattern.** Once is an incident; twice is a pattern. A signal seen only once must be written as "single occurrence, to be watched" and must not become a rule — otherwise the rule base fills up with coincidences.

**R3 Every action must state its cost.** Writing "what to do" without "what happens if it is not done" outsources the priority to the reader, and the reader will schedule it last. Test: after writing, ask "if the reader schedules this last, what is lost?" If you cannot answer, the cost is missing — the detail is not.

**R4 An action must land on "which section of which file".** "Strengthen the handoff" is not executable; "in the system md (`AGENTS.md`) §5.2, change 'commit immediately' to 'write first, then commit, noting the handoff doc was updated'" is.

**R5 After changing, sweep the downstream sites.** Changing one sentence = changing all of its sites. After the change, grep for that term / that section number once and judge every hit. **If you did not sweep, the change is not finished.**

## 3. Process

### Phase 0 Gather material (run the script first, don't read the logs first)

```bash
python3 "$SKILL_DIR/scripts/collect_signals.py" <repo-root> --memory <work-records-dir> --json /tmp/sig.json
```

The script scans four kinds of material and extracts nine classes of process signal: reverted decisions / rework / contradictions / staleness / duplicate sites / lessons / unverified claims / structural change / stopping and escalating. It marks anything seen ≥2 times as a pattern candidate.

**Value ranking of the four kinds of material** (the script can find them, but a human must rank them):

| Priority | Material | Why it is worth the most |
|---|---|---|
| 1 | **Reverted decisions** (overruled / voided / withdrawn) | Shows the premises were misjudged when the decision was made — that is a process problem, not an execution error |
| 2 | **Rework and redo records** | The same thing was done twice; the root cause is always one of "unclear criterion / insufficient input / distorted handoff" |
| 3 | **Contradictions and staleness** | They make the executor follow the wrong one of two rules, and **be marked wrong even when doing it right** |
| 4 | Tasks that went smoothly | Used only to confirm "what works", never to find problems |

> **Reading logs by hand remembers the smooth parts.** That is why the script scans first — it only recognises signals, not moods.

### Phase 1 Filter signals → attribute causes

Attribute each "pattern candidate" once, and it **must land on one of five layers**:

| Layer | Symptom | Typical fix |
|---|---|---|
| **Role definition** | A role is asked to do what it cannot, or two roles can both do the same thing | Add capability / split the role / tighten the boundary |
| **Protocol** | Two rules negate each other, or a rule's justification no longer holds | Replace the rule / delete the rule |
| **Config** | Permissions, tools or paths are misconfigured | Change the config |
| **Tooling** | A check that could be automated is left to human memory | Write a script / add a guard |
| **Human judgement** | The same class of judgement keeps going wrong | Add a criterion (not an explanation) |

**Attribute wrongly and the fix is necessarily wrong.** A common error: attributing a "protocol contradiction" to "human judgement" and therefore adding "please stay consistent" — which amounts to doing nothing.

### Phase 2 Generate actions (three columns, mandatory — filling only one is not allowed)

Every candidate action must go into exactly one of the three columns, and **all three must be attempted** (even if the result is "nothing to subtract / replace here" plus a reason):

| Column | When to use | Common forms |
|---|---|---|
| **Add** | Missing capability, missing criterion, missing place to record | Add a role, a criterion, a script, a section |
| **Subtract** | Duplication, contradiction, a justification that no longer holds | Delete a state source, a duplicated paragraph, an expired rule, template residue |
| **Replace** | Name no longer matches the job, one role with several jobs, premises changed | Split a role, redefine a role, replace a mechanism, replace a site, rename a method |

The full pattern library is in `references/action-catalog.md`.

### Phase 3 Four-question filter

Run each action through four questions; **if any one cannot be answered, downgrade it to "to be confirmed"**:

1. **Who is hurt?** Which role takes an extra step, or loses a piece of information, because of this action?
2. **What is the cost?** One-off cost + ongoing cost (the latter is the one most often forgotten).
3. **What is the criterion?** How do you know it took effect? It must be an observable behaviour change, not "it should get better".
4. **What is the expiry condition?** Under what circumstances does this action become false or redundant?

**Question 4 matters most.** If a rule's justification depends on a fact that will change, the rule becomes a falsehood once the fact changes. Example: a prohibition whose justification reads "there are currently N undecided deletions" becomes false the moment those deletions are committed — the correct form is "a historical lesson + keep permanently".

### Phase 4 Record it

| Action type | Where it lands |
|---|---|
| Role definition change | The role md + the role table in the system md (**both must change**) |
| Rule change | The corresponding section of the system md + every role md that cites that section |
| Ruling / overruling | The ruling log under the governance directory (with ruling owner, date, basis, and the list of collateral updates) |
| Mechanism change | The system md + the affected role md + the Next section of the handoff file (`HANDOFF.md`) |

**Do three things while recording**:
1. List every site (which files this one change touches).
2. After changing, grep once and judge each hit.
3. Write "swept, N hits, handled as follows" in the record — **not writing it means you did not sweep**.

### Phase 5 Review (the first thing next round)

Landing an improvement is not the same as it taking effect. At the start of the next round, check:

- [ ] Did the action actually change behaviour? (Find one concrete case, do not just check whether the sentence is in the file)
- [ ] Did it create a new contradiction? (Changing A often makes "this file does not change X" false)
- [ ] Did an entry quietly expire? (Does the criterion still hold? Are the premises still there?)

## 4. Anti-patterns

| Anti-pattern | Why it is dangerous |
|---|---|
| Filling only the "add" column | The rule base grows without limit, every rule needs maintenance, and eventually nobody reads them |
| One rule per incident | The rule base fills with coincidences, the false-positive rate rises, and **a rule that misfires trains people to ignore rules** |
| Writing "strengthen", "improve", "optimize" | No criterion, so whether it took effect cannot be verified |
| Changing files without sweeping downstream | Change one place, leave five — worse than not changing, because it looks changed |
| Attributing a mechanism problem to a person | Adding "please note" and moving on; the same error next time |
| Improvement items with no owner and no timing | They stay "to do" forever |

## 5. Self-check after producing

- [ ] All three columns were attempted; "subtract" and "replace" are not empty (or the reason for being empty is written)
- [ ] Every pattern candidate has a cause, and the cause lands on one of the five layers
- [ ] Every action has a criterion and an expiry condition
- [ ] Every action has a cost, and not an unfalsifiable one like "communication cost rises"
- [ ] The recording list covers every site, and the sweep result is written down
- [ ] The text contains no "strengthen", "improve", "optimize" standing alone
