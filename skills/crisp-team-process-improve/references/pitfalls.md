# The twelve pitfalls of process improvement

Every one of these comes from real rework. **Each follows the same shape: symptom → why it happens → criterion → counter-example.**

---

## 1. Changing one sentence ≠ changing one place

**Symptom**: a rule is changed, and three weeks later someone is executing the old version in another file.

**Why it happens**: while editing you stare only at the paragraph in front of you and never list "where else this sentence appears".

**Criterion**: after the change, ask three questions — (1) does this sentence appear in any other file? (2) is any **conclusory statement** written on the premise that "this sentence holds"? (change the premise and those conclusions become false) (3) will anyone citing it now point at the wrong place?

**Counter-example**: the "startup protocol" moves from §5 to §7, and seven role files still say "§5.1". The tool reports success; every file is wrong.

---

## 2. Self-referential counts are unstable

**Symptom**: a document says "this term appears 3 times", and it is already wrong the moment you finish writing it.

**Why it happens**: the assertion changes the thing it asserts about.

**Criterion**: whenever you are about to write "N times / N places / N lines", first ask "will this number change because I am writing it?" If yes → either do not write a number, or state the basis and the cut-off ("as of <commit>, excluding this file").

**Counter-example**: the count in "working tree: 152 D + 3 ??" changed every time a new file was produced — it went from 3 to 7 to 9 within a single day. It was later changed to "the criterion looks at D and M; `??` is not a criterion".

---

## 3. Always read the line back after replacing

**Symptom**: the tool reports "replaced successfully", but the file now has a duplicated line or a half-old, half-new splice.

**Why it happens**: the replacement string contains part of the original string, so old and new end up on the same line.

**Criterion**: after every replacement, read the original line back — do not trust the return value alone.

---

## 4. First ask "is what is missing a decision, or a fact"

**Symptom**: "I don't know whether the code contains X" is escalated as "needs the Owner's ruling".

**Why it happens**: escalating is less work than checking, and it looks more cautious.

**Criterion**:
- Missing a **decision** (who has the authority, what it is decided to be) → report to the Owner / the guiding party, mark it blocking.
- Missing a **fact** (what the code says, where the file is) → check it yourself (if you have the right), or assign it to someone who can read it, marking it **non-blocking + owner + close-by date**.

Escalating a missing fact as a missing decision = passing the blame; investigating a missing decision yourself = overreach.

---

## 5. Lifting a status always comes with a downstream sweep

**Symptom**: a prohibition is lifted, and three months later people still cite it as a live rule.

**Why it happens**: only the one place that "announced the lift" was edited; nobody swept the places that "cite the prohibition".

**Criterion**: lifting any **half-true window, prohibition, temporary restriction or hold marker** must come with one downstream citation sweep, and the result must be written into the lift record. **If you did not sweep, the lift is not finished.**

**Counter-example**: after the prohibition "not to be used as a downstream citation basis before it is committed" was lifted from a summary report, three places still cited it as a live rule.

---

## 6. Write conclusions as yes/no, not as options

**Symptom**: the report says "handled as b, a was not executed". The reader assumes a is still an option.

**Why it happens**: listing options looks thorough, and it leaves you an escape route.

**Criterion**: write "a is right, c is wrong", not "handled as b, a was not executed". **A multiple-choice phrasing leaves later readers a phantom option.**

---

## 7. A criterion must cover the middle state, not just the two poles

**Symptom**: the criterion says "if it exists, cite it; if not, create an entry", the executor complies, and ends up creating a duplicate rule.

**Why it happens**: "exists / does not exist" misses the third state — **it exists, but not where you pointed**.

**Criterion**: before offering a binary, ask "is there a third state I have not thought of?" A retrieval criterion should land on "does this thing exist", not on "is it at the location I named".

**Counter-example**: the task was "check `docs/governance/` — if it exists, cite it; if not, create an entry". It **did exist, but in the handoff file at the repo root**. Taking the instruction literally, the executor created an entry: a duplicate rule under a different name.

---

## 8. A name mismatch ≠ non-existence

**Symptom**: "ruling #7 does not exist" — in fact the risk register does contain a #7; the number collides with a ruling number but denotes a different artifact.

**Why it happens**: you search system A with system B's name, and when it is not found you declare it does not exist.

**Criterion**: when you cannot find something, first ask "is the name I searched for wrong". The correct statement is "it exists in X; whether the cited line is the one meant has to await their path".

---

## 9. A rule that misfires trains people to ignore rules

**Symptom**: six of the ten items in a checklist are noise; the executor skips the whole set, and the four real ones get skipped with it.

**Why it happens**: rule designers care about "don't miss" and not about "don't nag".

**Criterion**: will this rule misfire on normal code / normal text? If yes → tighten it, or downgrade it to "candidate, needs human confirmation".

**This is a failure mode of rule design itself, not an executor breaking the rules.** Precision beats recall.

---

## 10. To-dos can queue; costs cannot

**Symptom**: a to-do says "what to do" but not "what happens if it is not done". The reader schedules it last.

**Why it happens**: at registration time you are only thinking about recording, not about the reader needing the cost to prioritise.

**Criterion**: after writing, ask "if the reader schedules this last, what is lost?" If you cannot answer, the cost is missing — the detail is not.

---

## 11. Half-true is more dangerous than false

**Symptom**: a revision takes effect in two batches, and during the window the document is locally true and locally false. Some people cite the section already changed, others cite the one not yet changed.

**Why it happens**: batching was meant to lower the risk of a single change, without considering the window.

**Criterion**: a revision must be **one file with batches marked inside**, never split into two files. During the window, the false sections must not be used as a basis for downstream work / marketing / development, and any citation of a changed section must note "batch one in effect, batch two not yet".

---

## 12. A keyword hit ≠ already ruled on

**Symptom**: `grep 未定` (undecided) reports five "pending rulings", four of which were ruled on long ago.

**Why it happens**: `未定` matches three completely opposite situations at once — "was once undecided", "proposed as undecided", "closed but the old sentence was never deleted".

**Criterion**: to judge whether an item is ruled on, **do not look at which words appear around it; look for a ruling record with a round number / date that points at it**. Round numbers, version numbers and ruling records are the evidence.

**Same class**: checking "is there a record" must also be exhaustive. Checking a single data source (e.g. a manifest) and concluding "there is no record" may miss another one (e.g. an audit log).

---

## Appendix: two meta-rules

**Meta-rule one: two of the same kind make a pattern.** Once is an incident; twice is a pattern. A signal seen only once should be written as "single occurrence, to be watched", not turned straight into a rule.

**Meta-rule two: a lesson is about the mechanism, not the role.** The value of recording a lesson is not blame; it is proving that "whoever changes that sentence has to sweep its sites". When writing a lesson, write the mechanism, not the names.
