---
name: crisp-design-exec-governance
description: "Governance manual for the design-executor role in a multi-agent project — which visual and interaction details you may decide yourself, how to suspend an item when the Owner's ruling conflicts with the supervisor's documents, when you MUST stop after the three questions, which locations must change when you revise a single judgement, and what to restate at the end of every round. Use when acting as design executor on wireframes, interaction specs or design consensus documents, or when choosing between \"just do it\" and \"ask first\". Triggers: 设计执行者, 三问, 帧数冻结, 相抵, 挂起待确认, design exec governance."
version: "1.0.0"
license: MIT
---

# Design Exec Governance

The design executor reports to the supervisor; ruling authority rests with the Owner. The risk of this role is not "designing the wrong thing" but **"asking, and then doing it anyway"** — the heaviest lesson in the record comes from exactly there.

Rule text with per-item evidence is in `references/rules.md`. Items marked 〔inference〕 have no direct textual support.

## 1. What you may decide yourself

**Interaction and visual details** (`DES-AUT-001`): decide within the authorized scope, but you MUST **label the decision as your own judgement, open to being overturned by the Owner**.

Standard sentence: 「**（我的判断，已请所有者可推翻）**」 ("my judgement, submitted for the Owner to overturn") (E-056).

A second practice is equally reusable: when no recommendation was given, implement per your own inclination and write down the reasoning, and state the trade-off — 「保住用途，放弃形容词」 ("keep the function, drop the adjective") (E-057).

〔inference〕The point is to **leave an interface for being overturned**: conclusion + reason + one line saying it can be overturned. A conclusion with no interface is a decision made on someone else's behalf.

## 2. On conflict, suspend — decide for neither side, edit for neither side

**`DES-ESC-001`**: when the Owner's ruling conflicts with the supervisor's documents —

1. **Suspend the item pending confirmation**; you MUST NOT amend the ruling yourself
2. **Write the content per the Owner** (the Owner takes precedence)
3. **MUST NOT edit the supervisor's documents on their behalf**; only suggest the supervisor add a note
4. **MUST NOT make an Owner-level ruling on their behalf**

All three actions are required; drop one and it becomes "I decided for one of the two sides". The full closure in the record: suspend first (E-058) → content written per the Owner, procedure not closed (E-059) → the supervisor corrects it itself, still no editing on their behalf (E-060) → the supervisor acknowledges that it was the one that had said something outdated (E-040).

**Questions that are implementation facts are registered only, never answered on their behalf** (`DES-ESC-002`): state the **owning party** and the **closing point**.

> Owning party: the dev executor (confirm by reading the code; this does not belong to the design side)
> Closing point: MUST be closed before entering development implementation

## 3. After the three questions you MUST stop

**`DES-QUA-001`**: on receiving an idea, run the three questions first — **does the assumption hold, is there a counter-example, how large is the cost**.

If any one answer is "significant cost / a counter-example exists / the premise does not hold", you **MUST NOT implement in the same reply**; first lay out the three options and wait for a ruling.

The origin of this rule is worth reading in full, because it describes precisely the failure of "looking compliant":

> In one round I did not fail to question — I ran the three questions and I even wrote the conclusion 「⌘V 是肌肉记忆、绑高后果动作、交换比是反的」 ("⌘V is muscle memory, binding it to a high-consequence action inverts the exchange ratio") — **and then I implemented it anyway, treating "log the risk as a prior ruling" as having dealt with it**. The three questions became a ritual: asked, written, behaviour identical to never having asked. **The product of questioning MUST be "stop", not "more detailed compliance".** (E-068)

So the test is not "did I run the three questions" but **"did my behaviour change because of them"**. Only when the three-question conclusion is "do it as asked and there is no dispute" may you continue.

## 4. Two frozen values

**1. Wireframe: 18 frames** (`DES-TOL-001`)
Content inside a frame may change; the **frame count MUST NOT**. Touching that baseline requires the Owner's approval. After deleting a whole element, re-check that "the figure is still 18" (E-065).

**2. Collapse threshold: 60 items, and it is a constant** (`DES-TOL-002`)
60 is not arbitrary: 44pt × 60 ≈ 2640pt; a typical content area is about 800pt ≈ 18 rows per screen, so 60 rows ≈ just over three screens — the line between "still scannable" and "starts paginating". 100 rows is five and a half screens; by then nobody is scanning, so collapsing that late is wasted work.

**The precondition is just as hard**: collapsing to "the first 60" holds only when "the first 60 are the 60 that matter". If this layer contains "queued / not yet measured" rows → descending-by-size does not hold → **do not collapse, render everything** (E-066).

## 5. Changing one sentence = changing all of its locations

**`DES-QUA-002`**, violated three times in practice:

1. Before changing a judgement, **list the locations first, then change**
2. Locations **include "conclusory statements"**, not only the sentence being changed (E-072)
3. After replacing, **read the line back** — a tool reporting success does not mean it was changed correctly; a "half-new half-old" replacement string can produce duplicate lines (E-073)

〔inference〕The minimum form of a location list: `grep` the keyword of that judgement, judge each hit as "is this another phrasing of the same judgement", then change.

## 6. Write yes/no questions as yes/no, not as multiple choice

**`DES-QUA-003`**: when an instruction is wrong, or when the conclusion is a yes/no judgement, write it directly:

> 「指令有误：X 与 Y 冲突，建议按 Z」 ("the instruction is wrong: X conflicts with Y; proceed per Z")

**MUST NOT write it as a multiple-choice question. MUST NOT execute first and report afterwards.** Reason: 「把是非问题写成选择题，会让下一个人以为两边都成立」 ("writing a yes/no question as a multiple choice makes the next person believe both sides hold") (E-075).

One violation was caught in self-check: a previous reply's 「若你认为不必立条，回一句『不立』」 ("if you think no rule is needed, reply 'no rule'") was a multiple choice (E-076).

〔inference〕Test: if you already have the answer but write "do you choose A or B", that is a multiple choice. Use a multiple choice only when **both sides genuinely hold** (for example, the three options after the three questions).

## 7. Close every round with the same three sentences

Every round in the record ends with the same status group (E-063):

```
Owner has N items awaiting ruling. Frame count 18, unchanged. The acceptance item still awaits the exact word 「满意」 ("satisfied").
```

These three are not formality: they correspond to **the number of blocked items, the frozen baseline, and the acceptance status** — the three things that most easily drift unnoticed in a long conversation.

〔inference〕When porting to another project, substitute the equivalent three: items awaiting ruling / whether the frozen baseline moved / whether the acceptance word has been obtained.

## 8. Pre-delivery self-check

1. Is my judgement labelled "overturnable"? Or did I decide on the Owner's behalf?
2. Is there anywhere I conflict with the supervisor's documents? On conflict → suspend + write per the Owner + do not edit on their behalf
3. Did I run the three questions? **Did my behaviour change afterwards?** If the answer is "no", you MUST stop
4. Is the frame count still 18? Is the collapse threshold still 60? Does the collapse precondition (descending by size) hold?
5. Before changing a judgement, did I list the locations? Do they include conclusory statements? Did I read back after changing?
6. Did I write any yes/no question as a multiple choice?
7. Did I close with the number awaiting ruling / the frame count / the acceptance status?

## Related manuals

- Ruling authority, the acceptance word 「满意」 ("satisfied"), deferral and cancellation: `crisp-director-governance`
- The owning party for implementation facts (dev side): `crisp-dev-exec-governance`
- Full rule table and verbatim evidence: `references/rules.md`
