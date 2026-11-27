# Extraction Schema v1.0.0

The output contract. `scripts/lint_output.py` enforces everything marked **ENFORCED**.

## 1. Top-level shape

```json
{
  "schema_version": "1.0.0",
  "run": {
    "run_id": "20261123-v1",
    "run_at": "2026-11-23T11:08:00+08:00",
    "inputs": [
      { "file": "sources/01_director_log.md", "bytes": 0, "status": "no_data" }
    ],
    "assumptions_used": ["scope=governance-only", "attribution=by_actor"]
  },
  "rules": [],
  "governance_manual": {
    "intervention_triggers": [],
    "delegation_boundaries": { "granted": [], "withheld": [], "unclear": [] },
    "conflict_precedence": [],
    "communication_style": {}
  },
  "evidence_index": [],
  "review_handoff": [],
  "vocabulary_extensions": []
}
```

`rules` is **flat**, not nested by role. Each rule carries its own `role` field.
Flat is deliberate: the gate is per-rule, and nesting by role makes both linting and
aggregation harder for no benefit.

## 2. Rule object

| Field | Type | Notes |
|---|---|---|
| `rule_id` | string | **ENFORCED** `ROLE-DIM-NNN`, e.g. `DEV-TOL-001` |
| `role` | string | **ENFORCED** one of the allowed role codes |
| `dimension` | string | **ENFORCED** `AUT` / `ESC` / `TOL` / `QUA` |
| `subject_key` | string | from the vocabulary in §5 |
| `statement` | string | one sentence, factual, present tense, no evaluation |
| `status` | string | **ENFORCED** `active` / `pending_review` |
| `confidence` | string | `A` / `B` (only meaningful when `support_count >= 2`) |
| `support_count` | int | **ENFORCED** number of *independent* evidence items |
| `inference_gap` | string \| null | **required when `confidence == "B"`** |
| `evidence_ids` | string[] | **ENFORCED** non-empty, every id must resolve |

## 3. Dimensions

| code | dimension | Question the extractor answers |
|---|---|---|
| `AUT` | autonomy | What did this role decide on its own, without asking? |
| `ESC` | escalation | What did it hand up, and what triggered that? |
| `TOL` | tolerance | What numeric boundaries appear (rounds, retries, coverage, time)? |
| `QUA` | quality_floor | Which output was rejected, in what words, and what standard does that imply? |

For `QUA`, capture `rejected_object`, `verdict_quote` (must be a substring of the evidence quote),
`implied_standard`, `remedy_given` (bool/null), `remedy_text`.
`implied_standard` has the widest inference leap of any field — treat it as the default
candidate for `review_handoff`.

## 4. Evidence object

```json
{
  "evidence_id": "E-001",
  "source_file": "sources/02_develop_executor_log.md",
  "locator": { "type": "line_range", "start": 42, "end": 47, "anchor": "§Iteration" },
  "quote": "verbatim text, 1-3 sentences",
  "supports": "the point this quote supports"
}
```

- **ENFORCED**: `source_file`, `locator`, `quote` all present and non-empty.
- `quote` is **verbatim**. Mark internal elision with `…`; never paraphrase, never merge
  non-adjacent sentences, never trim the qualifier that carries the meaning.
- **ENFORCED (as warning)**: the same `(source_file, quote)` pair cited by two evidence ids
  counts as **one** independent item. Do not use re-citation to reach the threshold.
- `locator.type`: `line_range` (preferred) → `section` → `quote_anchor` (first 10 chars).
  Line numbers decay as files change; if the source is edited mid-run, re-derive them.

## 5. `subject_key` vocabulary

`spec_interpretation` · `tech_choice` · `visual_choice` · `scope_change` ·
`iteration_limit` · `delivery_quality` · `feedback_triage` · `communication` · `conflict`

Anything else uses `other:<label>` and must be registered in `vocabulary_extensions`.

## 6. The gate (the one rule that matters)

```
support_count = number of independent evidence items of the same kind
"same kind" = same role + same dimension + same subject_key
```

| support_count | Destination | status |
|---|---|---|
| ≥ 2 | `rules` | `active` |
| = 1 | `review_handoff` | `pending_review` |
| = 0 | no rule at all; slot records `insufficient_evidence` | — |

**ENFORCED**: `support_count < 2` with `status == "active"` is a hard rejection.
`lint_output.py` exits 1. There is no override flag, because the whole point of the gate
is that it cannot be argued past.

A single quote promoted to "rule" is the most common failure mode of this kind of
extraction, and it is invisible in prose. The gate exists to make it visible.

## 7. Governance manual aggregation

All four blocks are derived from `rules` only. No new evidence sources.

| Block | Built from | Gate |
|---|---|---|
| `intervention_triggers` | `ESC` rules | same trigger ≥ 2 occurrences |
| `delegation_boundaries` | `AUT.scope_limit` + inverse of `ESC` | items with neither grant nor withdrawal → `unclear` → review |
| `conflict_precedence` | `subject_key == conflict` + actual rulings | ordered array; only orderable when the log says 最终按 X 执行 ("in the end, execute per X"). Disagreement without outcome → `open_conflict` in review |
| `communication_style` | wording features across roles | observable features only |

`communication_style` allowed fields: `directive_forms`, `feedback_density`, `sync_cadence`, `vocabulary`.
Forbidden: `effective`, `clear`, `poor`, `should_improve`, or any adjective judging quality.

## 8. Neutrality

`statement`, `implied_standard`, `trigger`, `basis` must contain **no** evaluative,
attributive, or prescriptive language. `lint_output.py` scans a word list and warns.

Rewrite pattern: replace judgement with "what was said + what happened".

- Bad: 开发执行者的做法不合理 — "the development executor's approach is
  unreasonable"
- Good: 所有者对该产出的原话为「这个不行」，未给出替代方案 — "the owner's verbatim
  words on this output were 「这个不行」 ('this won't do'), with no alternative
  given"

The built-in word list in `lint_output.py` targets Chinese evaluative phrasing,
because source logs are usually written in Chinese; statements in other languages
are not matched by it.

## 9. Execution order

1. `inventory.py scan <sources> --save .run/baseline.json` — exit 2 means stop.
2. Read the schema version, write it into `run.schema_version`.
3. Scan role by role, dimension by dimension; register evidence as `E-NNN` as you go.
4. Apply the gate: `active` → `rules`, `pending_review` → `review_handoff`.
5. Aggregate the governance manual.
6. `lint_output.py out/extract-YYYYMMDD-vN.json --strict`.
7. `inventory.py diff <sources> --baseline .run/baseline.json` — exit 1 means the
   read-only claim is false and the run must be reported as failed, not as done.
8. Write the evidence index table alongside the JSON.
