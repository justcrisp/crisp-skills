<div align="center">

# Crisp Skills

**给「人 + agent」工程团队的一套治理库。**

十一个可移植的 skill，让多 agent 项目保持诚实——决策可追溯，规则可引用，交接不丢线索，
而所有者（Owner）的注意力花在判断上，不花在杂务上。

[![validate](https://github.com/justcrisp/crisp-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/justcrisp/crisp-skills/actions/workflows/validate.yml)

**11 个 skill** · **MIT 许可** · **Agent Skills 格式**

[English](README.md) · **简体中文**

[为什么](#为什么有这个库) · [库的结构](#库的结构) · [流程全景](#落在研发流程的哪一步) · [面向谁](#面向谁) · [安装](#安装) · [用法](#用法) · [Crisp Labs](#crisp-labs) · [贡献](CONTRIBUTING.md)

</div>

---

> 本文件是 [`README.md`](README.md) 的中文版。**两处不一致时，以英文版为准**——它是原文，
> 这份是译文。skill 名、字段名、路径一律保留英文原样，它们是标识符，不是可翻译的词。

## 为什么有这个库

多 agent 项目很少因为模型不够强而失败。它们按七种可预测的方式失败，每一种在这里都有一个
skill——**都是先出事、后写的**，不是先想出来的。

| 失效 | 长什么样 | Skill |
|---|---|---|
| **上下文坍塌** | A 把工作摘要给 B，B 再摘要给 C，那条真正的约束在中间某一层消失了。 | [`agent-handoff`](skills/crisp-agent-handoff/) |
| **决策蒸发** | 几个月的日志都在，却没人能回答「哪些已经定了、哪些还欠着、哪些还在争」。 | [`decision-extractor`](skills/crisp-decision-extractor/) |
| **规则变成传说** | 人人都「知道」规则，没人能引用一条。三个月后出现两个版本，而且互相矛盾。 | [`governance-extractor`](skills/crisp-governance-extractor/) |
| **所有者成为瓶颈** | 每个小边界都变成一次提问，团队里唯一的那个人整天在回答写好的规则早已回答过的事。 | [`role-bootstrap`](skills/crisp-role-bootstrap/) ＋ 四个 `*-governance` |
| **组织设计不可见** | 角色重叠，仲裁无人负责，团队是被意外重组掉的，不是被设计出来的。 | [`team-org-review`](skills/crisp-team-org-review/) |
| **流程腐化** | 同一个事故每两周重演一次，而流程里没有任何东西有能力发现它。 | [`team-process-improve`](skills/crisp-team-process-improve/) |
| **「完成」只是一句声明** | 报告里每一条都标着完成，而从记录上没人能判断其中任何一条是否真的进了基准分支。 | [`team-execution-review`](skills/crisp-team-execution-review/) |

这个库里的每一个 skill 都是从一次真实的生产运行里抽出来的：一个人类所有者、七个 agent 角色、
十一个里程碑，以及一个必须在流程被拆掉重建的同时继续交付的代码库。这些失效在 skill 里
**是带停止条件的规则**，不是故事。

更长的版本见 [`docs/background.md`](docs/background.md)；这个库刻意拒绝做什么，见
[`docs/intent.md`](docs/intent.md)。

### 更大的图景：大公司病，100 倍速

信息每往上走一层就掉一部分。会议取代决策。每条规则都有两个版本。升级上报成了默认动作。
责任被稀释到没有人拥有那一句话。同一个事故每年重演一次，每次都被处理得很得体。

任何超过一定规模的组织都有这个病，而且通常归咎于人——政治、ego、职业激励、避险。

**agent 团队一样都没有。** 没有 ego，没有职业，没有政治，不怕被追责。可是一个七 agent 的
团队**在一周之内**把它全部复现了一遍。

这就是这个库背后那个不太舒服的结论：**大公司病主要不是人的问题，是信息与权限的架构问题。**
人的弱点会放大它，但不会产生它。agent 在四个具体方向上让它更快显形——记忆默认归零、
每次会话从失明开始、提问对提问者是免费的而对所有者是昂贵的、流畅度没有上限——正因如此，
它们把**结构性**的成因暴露得特别快。

也就是说，药方双向可移植。交接、账本、可引用的规则、决策权、组织复盘：没有一条是 AI 的想法。
它们是一个正常运转的组织在「把架构写下来」而不是「装在脑子里」时会做的事。

完整分析与「症状 → skill」对照表：[`docs/background.md`](docs/background.md#the-disease-this-is-really-about)。

## 库的结构

### 第一层 —— 能活过一次会话的状态

| Skill | 产出 | 什么时候用 |
|---|---|---|
| **[crisp-agent-handoff](skills/crisp-agent-handoff/)** | 一个 `handoff_envelope`（YAML）：已完成的工作带 `do_not_redo`，剩余工作带验收判据，≤5 条可验证的下一步，以及有约束力的前提 | 任务在会话之间转手，或一段共享对话链接需要被接管 |
| **[crisp-decision-extractor](skills/crisp-decision-extractor/)** | 一份决策账本：✅ 已定 / 📋 欠着 / ❓ 有争议，每一行都带原文引用和 `〔文件 Lnn〕` 定位符 | 把带日期的日志变成交接材料，或审计一份已有的决策记录 |
| **[crisp-governance-extractor](skills/crisp-governance-extractor/)** | `rules[]` ＋ 证据索引 ＋ 一份可读手册；一条规则需要**≥2 条独立证据**，否则进复核队列 | 从日志里挖权限、升级、容忍度、质量底线类规则——并且证明没有一条是编的 |

### 第二层 —— 不需要每轮重新解释的角色

| Skill | 治理什么 | 它回答的核心问题 |
|---|---|---|
| **[crisp-role-bootstrap](skills/crisp-role-bootstrap/)** | 任何把角色定义放在仓库里的角色 | 「读我的角色、读状态、三行告诉我我欠什么——然后开工」 |
| **[crisp-director-governance](skills/crisp-director-governance/)** | 调度、排序、仲裁 | 谁定什么、导演什么时候必须停止上报，以及一条改规则的裁定如何真的落进一个「每条路径都属于某个角色」的仓库 |
| **[crisp-dev-exec-governance](skills/crisp-dev-exec-governance/)** | 实现 | 开发执行者可以自己定什么，以及必须停手的三种情况 |
| **[crisp-design-exec-governance](skills/crisp-design-exec-governance/)** | 设计执行 | 冻结的规格里哪些可以自决，遇到相抵时怎么挂起而不是悄悄解决 |
| **[crisp-feedback-exec-governance](skills/crisp-feedback-exec-governance/)** | 外部进来的用户反馈 | 四条边界、六段报告，以及「反馈永不自动派单」这条 |

### 第三层 —— 团队本身

| Skill | 回答什么 |
|---|---|
| **[crisp-team-org-review](skills/crisp-team-org-review/)** | 这张组织图成立吗？五维打分、最致命的一条，然后把一个真实任务在角色之间走一遍 |
| **[crisp-team-process-improve](skills/crisp-team-process-improve/)** | 流程在哪里腐化？读工作记录对照角色定义，给出带归属和关闭条件的动作 |
| **[crisp-team-execution-review](skills/crisp-team-execution-review/)** | 计划到底执行得怎么样——以及为什么会这样？六个维度从产物打分，然后把偏差归因到某个成因（计划太乐观、判据不可执行、执行能力、无边界发散、外部闸门），附六个能区分它们的测试；记录不足以区分时写 `cannot attribute`。交付物是一份成品文档：第一页就是结论、归因和优化摘要 |

**分层回答的是「丢的是什么」，回答不了「我什么时候该拿它」。** 后一个问题——哪个 skill 属于
交付循环里的哪一刻、跳过它会出什么事、以及从症状反查 skill——在 [`docs/flow.md`](docs/flow.md)，
下一节是它的节本。**干活时留着那一页就够了。**

## 落在研发流程的哪一步

三层结构回答的是「丢的是什么东西」；下面这张图回答另一个问题：**在一条真实的交付循环里，
哪一步该拿哪个 skill。**

```text
  ┌─ 贯穿 ─────────────────────────────────────────────────────┐
  │ role-bootstrap · 每一次会话、每一个角色，开工之前          │
  │ 「我是谁 · 我欠什么 · 我交付什么」                         │
  └────────────────────────────────────────────────────────────┘

  ① 接手 ─► ② 定义 ─► ③ 设计 ─► ④ 实现 ─► ⑥ 验收 ─► ⑦ 复盘
            ▲                                       │
            └──────────── 下一个里程碑 ─────────────┘

  ⑤ 交接 不是一步——它挂在上面每一个箭头上（agent-handoff）

  平行线（永不进入上面这条链）
  用户反馈 ─► feedback-exec-governance ─► 账本 ─► 所有者裁定 ─► 也许回到 ②
```

三件容易被搞错的事：

1. **贯穿那条不是一步。** `role-bootstrap` 在**每一次**会话、**每一个**阶段的开始都跑。
   它是唯一一个「不做也看不出问题、但代价全在对话里」的 skill。
2. **⑤ 在箭头上，不在两步之间。** 交接是一次转移，不是一个阶段。任何一步都可能被打断，
   信封是打断之后还活着的那部分。
3. **回环才是重点。** ⑦ 喂给 ②。一份以文档结束、没人排期的复盘，是一份报告，不是流程。

各步的「要出什么事 → 用哪个 skill → 手里留下什么」，以及「按症状反查」的索引，见
[`docs/flow.md`](docs/flow.md)。**本节是节本，与 `docs/flow.md` 不一致时以那份为准。**

## 面向谁

| 如果你是这样 | 为什么合适 |
|---|---|
| **你的项目比一个人的记忆大** | 多模块、多里程碑、多个贡献者。这个库的存在就是为了接住你接不住的那部分。 |
| **你要的是可控，不是最快** | 每个 skill 都拿一点速度换「以后查得到」。如果速度是唯一指标，这些检查会像税。 |
| **你愿意把东西写下来** | 产物**就是**文档——一个信封、一本账本、一张规则表。如果写这件事不会发生，这里没有一样能成立。 |
| **你并不完全相信 AI** | **这是最合适的读者，不是最不合适的。** 这个库从不要求你信任模型。它要求模型交出出处、原句和检查方式，然后你逐行核，一句都别信。 |
| **你接手了一个项目，或者要交出去一个** | 交接和决策账本是换所有者之后唯一还活着的两份产物。 |
| **你必须向外部证明过程** | 审计、客户复核、监管、外包交付。带定位符的账本是证据，一段叙述不是。 |
| **同一个问题反复回来** | 那说明有条规则从没被写成可用的形式，不说明有人老是忘。 |

以及诚实的另一半：

| 如果你是这样 | 为什么帮不上 |
|---|---|
| 一次会话就能把活干完 | 开销比活本身还大。 |
| 周五之前要一个 demo | 采用是刻意按周铺开的；十一个一起装，等于什么都没装。 |
| 你不会维护写下来的产物 | 整个库就是这些产物。 |
| 你想让 AI 替你做判断 | 按设计它不做。它接手记账，好让人继续掌握判断。 |
| 你在找一个更强的 prompt | 这不是 prompt 包。prompt 是对模型调的，产物是对流程调的。 |

> 如果你对 AI 的不信任是「我宁可不用」——这个库不适合你。
> 如果你对 AI 的不信任是「我要能查它」——它就是为你写的。

## 安装

skill 就是一个普通目录：一个带 YAML frontmatter 的 `SKILL.md`，外加可选的
`references/`、`scripts/`、`assets/`。

```bash
git clone https://github.com/justcrisp/crisp-skills.git
cp -R crisp-skills/skills/* ~/.your-agent/skills/
```

多数 agent 运行时靠读 frontmatter 里的 `name` 和 `description` 发现 skill，所以不需要注册步骤。
如果你的运行时有一个 skill 目录，指向 `skills/`；如果它一次只收一个，那就只拷你要的那些。

**最小可用集。** 如果别的都不装，就装 `agent-handoff` 和 `role-bootstrap`。这两个覆盖了
代价最大的两种失效：会话之间丢状态，以及每一轮都要重新解释角色。

## 用法

### 决策表

| 你正要…… | 用 |
|---|---|
| 把一个做了一半的任务交给另一个 agent 或会话 | `agent-handoff` |
| 几周日志之后问「我们到底定了什么」 | `decision-extractor` |
| 把一条大家反复吵的规则写下来 | `governance-extractor` |
| 在一个已经定义了角色的仓库里，以某个角色的身份开始一轮 | `role-bootstrap` |
| 判断某个 agent 能不能自己干，还是必须上报 | 那个角色的 `*-governance` skill |
| 重组团队 | `team-org-review` |
| 发现同一个事故又发生了 | `team-process-improve` |

### 一段完整的序列

```text
会话 1   governance-extractor   → rules[] 带证据，弱的进复核队列
         role-bootstrap         → 每个角色开始加载自己的规则，而不是等人告诉
会话 2   dev-exec-governance    → 实现推进；只在点名的三种情况下停手
         agent-handoff          → 信封把状态带到会话 3
会话 3   decision-extractor     → 什么关掉了、什么还欠着，变成账本
每周     team-process-improve   → 哪些信号在重复出现
每月     team-org-review        → 这张组织图还是我们设计的那张吗
```

### 所有 skill 共用的设计规则

1. **你查不了的规则不算规则。** 这个库里每一条规范性陈述都附一个通过/不通过的检查、
   一个停止条件，或一个脚本。
2. **拿不出原句，就等于没发生。** 断言必须带文件、定位符和原文引用。没有引用，就没有断言。
3. **两条独立证据胜过一条强观点。** 单个观察只能变成复核项，永远不会变成规则。
4. **空着是诚实的；填满的和事实无法区分。** 源头没说的，输出就写 `UNKNOWN` /
   `insufficient_evidence`。
5. **结构胜过叙述。** 信封、账本、规则表能活过摘要；叙述不能。

## 仓库结构

```text
skills/            十一个 skill，每个自包含
docs/              background、intent、architecture、flow、getting-started
scripts/           validate-skills.py —— frontmatter、结构、链接、泄漏检查
.github/           issue 模板，以及跑校验脚本的 CI
```

## Crisp Labs

Crisp Labs 是一个**产品公司内部的虚拟组织**——不单设编制，不单设场地。成员就是已经在交付
产品的那批人。

它扮演两个角色：

- **一个收集点。** 日常开发里发现的问题——三周后没人能引用的决策、交接时掉掉的约束、
  存在两个版本的规则——在这里被写下来一次，写成下一个项目可以直接复用的形式，
  而不是以同样的代价再被发现一遍。
- **一个杠杆点。** 它坐在产品团队和工具之间，所以这里流程上的一点改动，一次推动所有项目。

它在琢磨的问题是：**当团队的大部分由 agent 组成、而必须有一个人类对结果负责时，
工程流程长什么样？**

我们不造 agent 框架。我们造它周围那层无聊的东西——交接、账本、规则集、复盘——因为项目
恰恰死在那层。这里的一切都先用于真实工作，再发布。

完整介绍、维护者与我们的工作方式：[`TEAM.md`](TEAM.md)。

## 贡献

bug 报告、新 skill、反例，都欢迎。先读 [`CONTRIBUTING.md`](CONTRIBUTING.md)——新增一条
**规则**的门槛是刻意设高的，新增一个**失效模式**的门槛是刻意设低的。

## 许可

MIT。见 [`LICENSE`](LICENSE)。
