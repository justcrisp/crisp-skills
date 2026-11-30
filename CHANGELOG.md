# Changelog

All notable changes to this library are recorded here. Skills are versioned individually
in their own frontmatter; this file records the skill-level bumps and the reason for each.

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) · Versioning:
[SemVer](https://semver.org/).

---

## [Unreleased]

### Added

- **`crisp-director-governance` `1.1.0`** — a new §4 **How a ruling lands in the
  repository** 〔inference〕. The manual covered who may decide and how a ruling must be
  worded, but not how it physically reaches the code. A ruling that changes the rules has
  **no path of its own**: every path belongs to a role, the role whose domain the file sits
  in is often forbidden to touch it, and escalation is documented in one direction only —
  so the executing side waits for the ruling to land while the Owner waits for a role to
  commit it, and both are obeying the rules. The fix is not commit rights (that breaks the
  single-writer invariant and leaves a permanent exception); it is separating `origin` from
  `role`, writing the ruling as an `origin=OWNER` record that lists its paths, having the
  **path owner** commit it, and landing it at the **dispatch gate** that already exists.
  Includes the tie-break (a pending ruling outranks the role's own hunks), the
  no-mixing rule, the ban on making the rule self-applying, and the scope requirement that
  keeps the gate from firing on ordinary work-in-progress. Recorded as a below-threshold
  lead in `references/rules.md`: one corpus supplied each failure mode once, and one corpus
  cannot supply two independent instances.
- **`crisp-team-execution-review` `1.1.0`** — a new §3 **Attribution**, placed between the
  verdict and the optimisation summary, with `references/attribution.md` behind it. Six
  dimensions said *how well* the plan was executed; nothing said *why*, and the two most
  common causes call for opposite fixes — an optimistic plan points at the estimator, an
  unexecutable criterion points at the plan template. Five candidate causes (optimistic
  plan, under-specified criteria, execution capability, unbounded divergence, external
  gate), each with a fingerprint it alone predicts, and six discriminating tests: T1
  date-vs-definition, T2 two executors one criterion, T3 was the added work necessary,
  T4 did the same mistake return, T5 the natural experiment, T6 the base rate.
  `cannot attribute` is a first-class result; the section is deliberately **not** a seventh
  score, because a 0–10 band cannot express "the record cannot separate these" and would
  be the number most likely to be invented and most likely to be acted on.
  `collect_execution_facts.py` gains one additive field, `stall_clusters`, so the external-gate
  fingerprint is visible without reading `items[]` by hand.
- **`crisp-team-execution-review` `1.0.0`** — assesses how well a team of agents executed
  its plan, and delivers a finished document in the format the request names (HTML, PDF,
  Markdown, DOCX). Fixed architecture: current state → verdict → optimisation summary →
  detailed assessment → detailed recommendations, so the reader can stop after page one and
  still know the verdict and what to change. Six dimensions — plan fidelity, criterion
  executability, deviation control, evidence density, rework and convergence, cadence —
  scored from artefacts with shared 0–10 anchors, and `n/e` for anything that cannot be
  evidenced. Bundles `collect_execution_facts.py`, which counts commits and reports per
  item, and explicitly refuses to score.
- **A seventh failure mode in `docs/background.md`**: *"Done" is a claim* — the failure
  that only becomes visible once the other six are survivable. An item reported merged,
  whose only commits on the base branch were the acceptance report and a handover note.
- **`docs/flow.md` — where each skill lands in a delivery cycle.** The layer model in
  `architecture.md` answers *what kind of thing is lost*; it does not answer *when do I
  reach for this*, and a library indexed only by layer is a library you consult after the
  fact. Seven stages (inherit → define → design → build → verify → review, with hand-over
  drawn on the arrows rather than as a stage, and a parallel lane for user feedback), each
  carrying **the failure it prevents** rather than a description of what the skill does.
  Includes a reverse index from symptom to skill, and the adoption order by cost of failure.
  The map and a condensed stage table also sit on the README front page — the diagram was
  reachable only through a link at first, which meant the page everyone lands on showed no
  picture at all. `docs/flow.md` keeps the detail and wins if the two disagree.
- **`README.zh-CN.md` — a Simplified Chinese README**, with a switcher in both files.
  Skill names, field names and paths stay in English on purpose: they are identifiers, not
  prose. The translation declares its precedence — where the two disagree, the English
  README wins — because a translated document that claims equal authority is two documents
  that will drift.
  Two shapes were tried. A single bilingual README was shipped first, with an in-page anchor
  instead of a second file, on the theory that a language switcher should not navigate away
  from the page you arrived at. It was reverted: a 500-line page that changes language
  halfway down reads as two documents stapled together, which is a worse first impression
  than one click. The navigation cost is the accepted price.

### Changed

- Library count 10 → 11 skills: README header, badge line, layout note, failure table and
  Layer 3 table; `docs/architecture.md` diagram and per-skill table.
- **`docs/architecture.md` ASCII box re-aligned.** Four content lines had been overflowing
  the right border since the first release — the Layer 1 name row by 3 characters, its
  artefact row by 1. The box is now a uniform 57-character field, and Layer 1's three skill
  names wrap onto two lines instead of running past the edge.

### Fixed

- **Three skill descriptions broke GitHub's YAML parser.** `crisp-design-exec-governance`,
  `crisp-feedback-exec-governance` and `crisp-role-bootstrap` carried an unquoted `Triggers: `
  inside `description`, which YAML reads as the start of a nested mapping; GitHub rendered
  each file behind a red *"mapping values are not allowed in this context"* banner. All three
  are now quoted.
- **The release gate could not have caught it.** `scripts/validate-skills.py` reads
  frontmatter with a deliberately lenient stdlib parser that strips `key: ` and joins the
  rest, so the offending `: ` was absorbed without complaint. A validator that parses more
  loosely than its consumer certifies exactly the files the consumer rejects. Added
  `check_yaml_safety`, which rejects an unquoted `: `, a trailing `:`, or an unquoted ` #`
  in any frontmatter value, and verified it fails on the old text before it passed on the new.
- **The skill count said "ten" in two places after the eleventh was added** —
  `README.md` ("installing all ten at once") and `getting-started.md` ("start with two
  skills, not ten", twice). Both now say eleven. The count appears in six places; the two
  that were stale were the two phrased as prose rather than as a number, which is the usual
  way a count drifts. The same drift left `README.md` claiming "six predictable ways" above
  a table of seven failure modes; `docs/background.md` already said seven.
- **`README.md` described `validate-skills.py` as a "frontmatter + language + link gate".**
  There is no language check in the script, and there never was — it validates frontmatter,
  structure, links, stdlib-only imports and leaked internals. Corrected rather than left as
  a claim a reader could disprove in one `grep`.

## [1.0.0] — 2026-11-27

First public release. Ten skills, extracted from a production multi-agent project and
re-written for general use.

### Added

**State layer**

- `crisp-agent-handoff` `1.0.0` — structured handoff envelope; separates completed work
  (`do_not_redo`) from remaining work; caps the chain at 3 hops and refuses at 4.
- `crisp-decision-extractor` `1.0.0` — decision ledger with three buckets (settled / owed /
  contested); every entry carries a verbatim quote and a locator; ships a locator verifier
  that must report 0 FAIL before delivery.
- `crisp-governance-extractor` `1.0.0` — rules mined from logs, gated at ≥2 independent
  pieces of evidence; a linter rejects gate violations and non-neutral wording; a snapshot
  diff proves the corpus was not modified.

**Role layer**

- `crisp-role-bootstrap` `1.0.0` — read the role definition, the state, the queue and the
  standing rules, then report in three lines before working. Formerly an
  internal-only skill; renamed and genericised for release.
- `crisp-director-governance` `1.0.0` — scheduling and arbitration rules, including the
  escalation boundary.
- `crisp-dev-exec-governance` `1.0.0` — implementation rules, self-decision scope, and the
  three cases that require stopping.
- `crisp-design-exec-governance` `1.0.0` — design-execution rules, including how to handle
  a conflict with a frozen specification instead of resolving it silently.
- `crisp-feedback-exec-governance` `1.0.0` — four boundaries, a six-part report, and the
  rule that feedback never auto-dispatches work.

**Team layer**

- `crisp-team-org-review` `1.0.0` — five-dimension org review, single most fatal finding,
  dry-run of a real task through the roles.
- `crisp-team-process-improve` `1.0.0` — recurring-signal detection against role
  definitions, with an action catalogue that requires an owner and a close condition.

**Documentation**

- `docs/background.md` — "The disease this is really about." Frames the six failure modes
  as an accelerated reproduction of big-company disease (information degrading as it climbs,
  meetings replacing decisions, duplicate rules, escalation as default, fiefdoms, recurring
  incidents). Argues the structural point: an agent team removes ego, politics and career
  incentives, so when the same symptoms appear in a week, the cause cannot be human nature —
  it is information-and-authority architecture. Includes a symptom → agent-team
  manifestation → structural cause → skill mapping table, and the four properties of agents
  that make the structural causes visible faster.
- README — "Who this is for." Two tables: who the library fits (large scope, wanting
  controllability, willing to write artifacts, distrustful of AI, inheriting or handing over
  a project, needing to prove process, recurring questions) and who it does not (one-session
  tasks, demo deadlines, no written artifacts, wanting AI to make the judgement, looking for
  a prompt).
- README — a short "bigger picture" section between the failure table and the library
  catalogue, linking to the full analysis.

### Changed from the internal versions

- All prose translated to English. Chinese is retained only in `Triggers:` lists and where
  the Chinese phrasing *is* the evidence being discussed.
- Product names, internal ruling ids, round numbers, absolute paths and dated log
  references removed throughout.
- Frontmatter normalised: `version` and `license: MIT` added; internal provenance fields
  dropped.
- `crisp-ds-role` renamed to `crisp-role-bootstrap`; its per-role input table genericised.
- Scripts: vendor-specific directory lists trimmed to capability names; Chinese signal
  lexicons translated to English equivalents, so the collector now matches English logs.

### Known limitations

- `crisp-team-process-improve`'s signal collector was calibrated against Chinese logs
  internally; the English lexicon is a direct translation and has not been re-calibrated
  against a large English corpus.
- `crisp-decision-extractor`'s locator format (`〔file Lnn〕`) is opinionated. If your logs
  do not use stable line-addressable files, the verifier will be noisy — see the skill's
  `references/extraction-rules.md` before adopting it.
- No skill in this library assumes a specific runtime. Where a capability is needed
  (shared-link reading, a skill loader), the skill names the capability and describes a
  fallback rather than naming a product.

---

[1.0.0]: https://github.com/justcrisp/crisp-skills/releases/tag/v1.0.0
