# Failure Modes

Every item here is a failure that actually happened on a real run. Each is written as
**symptom → why it is dangerous → what to do instead**. Read this before the first
extraction in a new workspace; several of these produce output that looks correct.

## 1. "The logs don't exist" — usually a search-scope error

**Symptom.** Two consecutive runs concluded the input was absent, reported zero files, and
produced nothing. Both were wrong: the eight daily logs existed the whole time at an
absolute path in a *different* project directory. The searches had been confined to the
current workspace.

**Why it is dangerous.** A confident "no input" is indistinguishable from a correct one.
The task gets reported as blocked, the real corpus goes unread, and the same conclusion is
re-derived on the next attempt because it was written down as fact.

**What to do.** Before reporting absence:

1. If the request names a path, test *that exact absolute path* first.
2. Only then search the workspace.
3. When reporting absence, state the exact paths searched. "Not found in X" is a fact;
   "does not exist" is a conclusion the search may not support.

## 2. Evidence-chain pollution: never let derived text into the source corpus

**Symptom.** The request was "classify excerpts from project A's logs and append them to
`sources/`". Appending succeeds. The next extraction run then quotes those excerpts as
"verbatim source text".

**Why it is dangerous.** `sources/` is the only evidence base. Once curated excerpts live
there, the next run's quotes point at the previous run's product. The
`support_count >= 2` gate is then satisfied by one original sentence and one paraphrase of
it — the gate still passes, and the rule it was meant to block gets promoted. Nothing in
the output looks wrong.

**What to do.** Keep derived material out of the source corpus. Stage it in `out/` and let
a human move it, or put it in a clearly separate directory (`sources/excerpts/`) with the
status recorded. If a human explicitly orders the append, do it and record in the report
that the corpus now contains derived text, so the next run knows to discount it.

## 3. Contradictory instructions: satisfy the stricter one, and say so

**Symptom.** One message said *"`sources/` is read-only, products go only to `out/`"* and,
four lines later, *"append the result to `sources/`"*. Both cannot hold.

**Why it is dangerous.** Silently picking either side is wrong. Picking "append" violates
an explicit constraint. Picking "don't write" delivers nothing and looks like refusal.
Repeated over several runs, it becomes a stalemate where the task is never done.

**What to do.**

1. Do the work. Produce the full deliverable.
2. Put it where the stricter constraint allows (`out/staged-sources/`).
3. In the report, state the conflict verbatim, state which side was chosen and why, and
   give the exact one-line command that completes the other reading.
4. If you already wrote to the protected location, revert it and say so. Reverting costs
   nothing when the originals were empty; concealing it costs the corpus's credibility.

## 4. One quote is not a rule

**Symptom.** A well-written rule with `support_count: 1` and `status: active`.

**Why it is dangerous.** Prose does not show the count. A reader cannot tell a pattern from
a single remark. In a corpus of agent logs, single remarks are the majority, and most are
situational — promoting them produces a "governance manual" that describes one bad day.

**What to do.** Enforce the gate mechanically (`lint_output.py` rejects it). Move the item
to `review_handoff` with a note on what second piece of evidence would promote it.

## 5. Re-citation is not corroboration

**Symptom.** Two evidence ids, same `source_file`, same `quote`, slightly different
`locator`.

**Why it is dangerous.** It satisfies the count while carrying one observation. This is the
most common way the gate gets defeated without anyone intending it.

**What to do.** Count independence by `(source_file, quote)`. `lint_output.py` warns on
duplicates. Genuine independence means a *different statement* in a *different place*.

## 6. Line numbers decay while you work

**Symptom.** A report cites `L60/L194/L232/L195`; all four are wrong. The file was being
edited during the run, so the numbers had already moved by the time they were written down.

**Why it is dangerous.** A wrong locator is worse than no locator: it looks checkable, and
whoever checks it concludes the quote was fabricated.

**What to do.** Cite section headings and a short quote as the primary anchor; treat line
numbers as a convenience. If the source may change during the run, re-derive locators at
the end. Never cite a line number in a document that is itself being edited.

## 7. Verbatim means verbatim

**Symptom.** Quotes that are close, tidied, or trimmed of the qualifier that carried the
meaning — e.g. dropping 本次只录入 ("recorded this time only") from a ruling about who
decides what.

**Why it is dangerous.** The qualifier is usually the whole finding. Tidying turns
"the director ruled and the executor only recorded it" into "the director ruled".

**What to do.** Copy exactly. Mark internal elision with `…`. Keep the words that limit
scope (only / except / unless / pending). If a quote must be shortened, shorten at a
sentence boundary, not inside the qualifier.

## 8. Empty input must stop the run, not be filled

**Symptom.** Zero-byte source files, and an output that still has the right shape.

**Why it is dangerous.** Placeholder values are indistinguishable from findings downstream.

**What to do.** `inventory.py scan` exits 2 when nothing has content. Treat that as a hard
stop. Write `insufficient_evidence` into the slot, never a plausible value.

## 9. A successful write is not a correct write

**Symptom.** The tool reports success; the file is truncated, duplicated, or still the old
version.

**Why it is dangerous.** Verification gets skipped precisely when the operation was
supposed to be verified — a read-only claim, a hash record, a hash backfill.

**What to do.** Verify by re-reading state, not by trusting the success message:
`inventory.py diff --baseline` for read-only claims, byte counts for appends, hash
comparison for backfills.

## 10. Do not overwrite an existing deliverable

**Symptom.** A report from an earlier run already exists at the target path.

**Why it is dangerous.** The earlier run's findings and its stated caveats vanish; the new
file looks like the only account, and its scope looks like the whole history.

**What to do.** Append a new dated section and state explicitly that earlier sections were
not modified. If the new analysis supersedes the old conclusion, say which conclusion is
superseded — do not delete it silently.
