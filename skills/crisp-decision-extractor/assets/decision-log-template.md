# Decision Log — YYYY-MM-DD

> **Source**: N dated logs under `<path/to/logs>/`, covering `YYYY-MM-DD` ~
> `YYYY-MM-DD` (state it explicitly when a day in that range has no log).
> **Evidence format**: each entry ends with a `〔file Lnn〕` locator; the line
> number points into the log's own text and can be checked directly.
> **Scope**: only "who settled what / who owes what / what is still unsettled";
> <this run's exclusion note>.
> **Due dates**: recorded as the source states them; a trigger condition with no
> date is written `no date given (trigger: …)` — never supplied on the source's
> behalf.

---

## ✅ Settled decisions

### 1. <topic group, e.g. product structure and form>

**Decision 1: <one-sentence conclusion, start with a verb>**
> <verbatim source text; ellipsis allowed>
> 〔YYYY-MM-DD.md L123〕

**Decision 2: <one-sentence conclusion>**
> <source text A>〔YYYY-MM-DD.md L45〕; <source text B>〔YYYY-MM-DD.md L67〕

### 2. <second group, e.g. governance and process>

**Decision 3: <one-sentence conclusion>**
> <source text>
> 〔YYYY-MM-DD.md L89〕

---

## 📋 Open actions

> Note: <how many items in this range have an explicit due date, and how many
> carry only a trigger condition. Do not draft dates on the source's behalf.>

**Action 1: <action>**
- Owner: **<role/person>** | Due: **<date / no date given (trigger: X)>**
- Source: 「…」〔YYYY-MM-DD.md L123〕

**Action 2: <action>**
- Owner: **unspecified** | Due: **no date given**
- Source: 「…」〔YYYY-MM-DD.md L456〕

---

## ❓ Contested points

**Question 1: <phrase it as a question>**
- Positions: <A holds …> vs <B holds …>
- Status: **unsettled / closed / partially resolved**. <the source basis>〔YYYY-MM-DD.md L789〕

**Question 2: <phrase it as a question>**
- Positions: <…>
- Status: **closed**. <the ruling's own words>〔YYYY-MM-DD.md L101〕

---

## Appendix: <optional. Judgements worth remembering that fit none of the three buckets>

1. **<judgement>** — <one-sentence explanation>〔YYYY-MM-DD.md L234〕
2. **<judgement>** — <one-sentence explanation>〔YYYY-MM-DD.md L567〕

<!--
Usage notes (delete this comment before delivering):
- Keep the ✅ / 📋 / ❓ prefixes on the three section headings — they are the
  agreed convention with the user.
- Closed disputes stay under ❓, marked "closed"; do not move them to ✅.
- Every entry needs at least one 「」 quote and one 〔file Lnn〕 locator; run
  verify_locators.py when done.
- The 「」 and 〔〕 delimiters are load-bearing: scripts/verify_locators.py parses
  them, so keep them even when the log itself is written in English.
- The date in the filename is the run date, not the log date.
-->
