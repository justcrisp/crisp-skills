# Changelog

All notable changes to this library are recorded here. Skills are versioned individually
in their own frontmatter; this file records the skill-level bumps and the reason for each.

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) · Versioning:
[SemVer](https://semver.org/).

---

## [Unreleased]

### Added

- **`docs/background.md` — "The disease this is really about."** Frames the six failure
  modes as an accelerated reproduction of big-company disease (information degrading as it
  climbs, meetings replacing decisions, duplicate rules, escalation as default, fiefdoms,
  recurring incidents). Argues the structural point: an agent team removes ego, politics
  and career incentives, so when the same symptoms appear in a week, the cause cannot be
  human nature — it is information-and-authority architecture. Includes a
  symptom → agent-team manifestation → structural cause → skill mapping table, and the
  four properties of agents that make the structural causes visible faster.
- **README — "Who this is for."** Two tables: who the library fits (large scope, wanting
  controllability, willing to write artifacts, distrustful of AI, inheriting or handing
  over a project, needing to prove process, recurring questions) and who it does not
  (one-session tasks, demo deadlines, no written artifacts, wanting AI to make the
  judgement, looking for a prompt).

### Changed

- README gained a short "bigger picture" section between the failure table and the library
  catalogue, linking to the full analysis.
- **Corrected what Crisp Labs is.** It was described as "a small research group", which is
  wrong: Crisp Labs is a **virtual organisation inside a product company** — no separate
  headcount or budget, members drawn from the teams already shipping the product. It serves
  as the collection point for problems found in day-to-day development, and as the leverage
  point the company leans on to build products with AI. `TEAM.md` and the README section
  were rewritten; the research question itself is unchanged and now appears verbatim in
  both places.
- **Organisation name is `Crisp Labs` (plural).** Every occurrence in `README.md`,
  `TEAM.md`, `CHANGELOG.md` and `LICENSE` was singular before the first public push; the
  README anchor moved with the heading (`#crisp-lab` → `#crisp-labs`). Nothing else about
  the organisation changed.

---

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
