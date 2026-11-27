---
name: crisp-governance-extractor
description: >
  Extract owner-governance rules from multi-agent project logs into a structured,
  evidence-cited JSON plus a readable report. Use when the task is to mine daily
  memory logs or role-tagged source logs for who-has-authority, escalation
  triggers, tolerance limits, quality floors, and conflict-resolution precedence.
  Also use when a request asks to turn raw agent logs into rules with per-claim
  source citations, or to audit whether an existing rule set is actually
  supported by its sources. Triggers: "经验提取" ("extract lessons"),
  "治理规则提取" ("extract governance rules"), "从对话日志里提取规则" ("extract
  rules from conversation logs"), "归纳所有者介入与冲突裁决" ("summarize owner
  intervention and conflict rulings"), "把 sources 角色日志归类" ("classify the
  role logs under sources/"), "生成所有者治理手册" ("generate an owner governance
  manual"), "复盘多智能体协作边界" ("review multi-agent collaboration boundaries").
version: "1.0.0"
license: MIT
---

# Governance Extractor

Turn raw multi-agent project logs into a governance manual that can be audited: every
claim carries a file, a locator, and a verbatim quote, and nothing below the evidence
threshold is allowed to become a rule.

## What this produces

| Artifact | Location | Content |
|---|---|---|
| Extraction JSON | `out/extract-YYYYMMDD-vN.json` | flat `rules[]`, `evidence_index[]`, `governance_manual`, `review_handoff[]` |
| Evidence index | `out/extract-YYYYMMDD-vN.evidence.md` | one row per evidence id: file, locator, quote, supported point |
| Operation report | `out/report-YYYYMMDD.md` | inputs and hashes, scope and attribution choices, distribution, open questions |
| Review queue | `review/pending-confirmation.md` | items that failed the gate, plus any self-invented judgement call |

Read `references/schema.md` before writing the JSON — it is the contract the linter enforces.

## Five hard rules

1. **Read only.** `sources/` and `refs/` are never modified. Prove it with
   `inventory.py diff`, not with an assertion.
2. **Every claim carries three things**: source file, locator, verbatim quote. No quote, no
   claim.
3. **Fewer than 2 independent pieces of evidence is not a rule.** It goes to
   `review_handoff` with `status: pending_review`. `lint_output.py` rejects violations.
4. **No evaluation, no advice.** Restate what was said and what happened. Never judge
   whether a decision was right, and never propose a better practice.
5. **Empty input stops the run.** Write `insufficient_evidence`; never fill a slot with a
   plausible value.

## Workflow

Commands below use `$SKILL_DIR` for the skill's base directory, which is supplied when the
skill loads. Substitute it, or `cd` into that directory first.

### Step 1 — Locate the corpus before believing it is missing

Test the exact path named in the request first, even when it points outside the current
workspace. Only then search the workspace. When reporting absence, list the paths searched —
"not found in X" is a fact, "does not exist" is a conclusion the search may not support.

A request may name several corpora: daily memory logs (`memory/YYYY-MM-DD.md`) and
role-tagged source logs (`sources/01_director_log.md` …). Read both; they answer different
questions. Memory logs record what happened, source logs record what each role was told it
may do.

### Step 2 — Inventory and snapshot

```bash
python3 "$SKILL_DIR/scripts/inventory.py" scan <corpus-dir> --save .run/baseline.json
```

Exit 2 means no file has content — stop and report, do not extract. Keep the snapshot; it
is the only real proof of the read-only claim at Step 6.

### Step 3 — Fix scope and attribution, and declare both

Read `references/attribution.md`. Choose:

- **Scope** — governance-only (authority, boundaries, escalation, stopping, ruling nature)
  or everything including technical criteria. Governance-only is the default; it typically
  cuts volume by ~3.5× with no loss of governance signal.
- **Attribution** — by actor (default) or by constrained party.

Write both into `run.assumptions_used` and register them in `review_handoff`. They are
editorial choices, not findings, and a later run must be able to reproduce them.

### Step 4 — Extract by role, then by dimension

Walk each role through the four dimensions — `AUT` autonomy, `ESC` escalation, `TOL`
tolerance, `QUA` quality floor. Register evidence as `E-NNN` while reading; do not
reconstruct quotes afterwards from memory.

For `QUA`, work backwards from the rejection: find the sentence that refused an output,
quote it exactly, then state what standard the refusal implies. That implied standard has
the widest inference leap in the schema — expect it to land in `review_handoff`.

### Step 5 — Apply the gate, then aggregate

Count independent evidence per `(role, dimension, subject_key)`. Two or more → `rules` with
`active`. One → `review_handoff`. Zero → record the slot as `insufficient_evidence`.

Build `governance_manual` from the surviving rules only: intervention triggers from `ESC`,
delegation boundaries from `AUT` plus the inverse of `ESC`, conflict precedence from
`conflict` items that name an actual outcome, communication style from observable wording
features. Items that are neither granted nor withdrawn go to `unclear`, never to a guess.

### Step 6 — Lint, then prove nothing moved

```bash
python3 "$SKILL_DIR/scripts/lint_output.py" out/extract-YYYYMMDD-vN.json --strict
python3 "$SKILL_DIR/scripts/inventory.py" diff <corpus-dir> --baseline .run/baseline.json
```

The linter rejects gate violations, dangling evidence ids, malformed rule ids, and
non-neutral wording. The diff must report `UNCHANGED`; if it does not, the run failed the
read-only requirement and must be reported as failed rather than delivered.

Write the report last: inputs with hashes, the two declared choices, the distribution
table, the empty slots with their reasons, and every open question with the command or
evidence that would close it.

## Output placement

Write products to `out/`. When an instruction simultaneously demands writing into a
read-only corpus, stage the result under `out/staged-sources/`, state the conflict verbatim
in the report, and give the one-line command that completes the other reading. See
`references/pitfalls.md` §3.

Never overwrite an earlier report at the same path. Append a dated section and say which
earlier conclusions, if any, are superseded.

## Resources

| File | Read it when |
|---|---|
| `references/schema.md` | before writing the JSON; field definitions, the gate, output shape |
| `references/attribution.md` | at Step 3; scope and attribution choices, empty-slot handling |
| `references/pitfalls.md` | at the start of a new workspace; ten failure modes that produce plausible-looking wrong output |
| `scripts/inventory.py` | Step 2 and Step 6; inventory, snapshot, read-only proof |
| `scripts/lint_output.py` | Step 6; structural validation and neutrality scan |

## Stopping conditions

Stop and report instead of producing output when:

- every source file is empty, or no source file matches the requested window
- the schema version cannot be determined and no default is authorised
- a gate violation cannot be resolved by moving the item to review
- the read-only diff reports a change

A run that stops with a stated reason is usable. A run that fills gaps to look complete is
not — see `references/pitfalls.md` §8.
