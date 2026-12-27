# Agent 入口

编排说明：[`.workbench/README.md`](.workbench/README.md)  
规则：[`.workbench/rules/kb-workflow.mdc`](.workbench/rules/kb-workflow.mdc)  
索引：[`INDEX.md`](INDEX.md)

本文件是宿主无关的工作流合同。规则正文在 `.workbench/rules/`。读不到这些规则文件的宿主，只靠本文件也能搜库、写卡、晋升。

工作台正文只放在 [`.workbench/`](.workbench/)。技能正文在 [`.workbench/skills/`](.workbench/skills/)。剧本在 `feynman-mode/playbooks/`，剧本不是技能。需要技能时打开 `.workbench/skills/<name>/SKILL.md`。Cursor 从 [`.cursor/skills/feynman-mode`](.cursor/skills/feynman-mode/SKILL.md) 发现入口，该路径指向同一份技能。

## 入口

直接使用 `feynman-mode`。`feynman-mode` 匹配一份剧本。叶子技能只做一件事。用户不必手写技能顺序。

新内容先慢慢起草骨架。领域、章、前缀、目录、计划、题库、错题库分步起草，用户确认后再落盘。

用户已经说出学习动作时，按下表匹配剧本。

| 优先级 | 说法 | 剧本 |
|------|------|------|
| P0 | 我要学、我要学习、入门、新建学习、开一门 | `start` |
| P1 | 整章、多日、跨章、教我整章 | `figure-it-out` |
| P2 | 默答、记错题、帮我做、输出卡、没有对上的大活 | `figure-it-out` |
| P3 | 教我、讲清楚、忘了、我来讲、教我 D2、教我 ACT D2 | `teach` |
| P4 | 审卡、卡片纠错 | `review-card` |
| P5 | 审 demo、代码审查、demo 纠错 | `review-demo` |
| P6 | 督促我、周检 | `coach` |
| P7 | 整理 memory、晋升、更新索引 | `promote` |
| P8 | 验收过程卡、冷启动、按 runbook 检查 | `verify-runbook` |

短语同时出现时，上面的优先。裸「教我」也进 `teach`。直接调用 `feynman-mode` 且要开新内容时，进 `start`。「教我」「讲清楚」「忘了」是用户自己讲，再由 `feynman-audit` 来听。

| 说法 | Skill |
|------|--------|
| 造费曼技能 | `feynman-forge` |
| 每日新闻简报 | `daily-briefing` |
| 改界面 / critique / polish | `impeccable` |

`impeccable` 的技能文件当前不在磁盘上。用户没要求恢复之前，不要假装还能改界面。

## 技能

| 层 | 路径 | 职责 |
|----|------|------|
| 入口 | `.workbench/skills/feynman-mode/SKILL.md` | 匹配口令，打开剧本 |
| 剧本 | `.workbench/skills/feynman-mode/playbooks/` | 只写步骤顺序 |
| 造技能 | `.workbench/skills/feynman-forge/SKILL.md` | 熟读方法篇后一次造齐费曼技能 |
| 费曼叶子 | `.workbench/skills/feynman-*/SKILL.md` | 选题、听讲、回出处、压缩、装卡、默答、建产物目录、建看板 |
| 库务叶子 | `.workbench/skills/lookup|draft|commit|review|practice/` | 查找、拟稿、落盘、审查、练习 |
| 工作台技能 | `.workbench/skills/daily-briefing/` | 简报 |

扩展规则：新口令加一份剧本。当前默认方法是费曼。再造费曼技能时，先确认方法篇，再调用 `feynman-forge`。方法正文放在 `.workbench/knowleddge/`，给人读。技能引用方法篇，不代替方法篇。

## 路径

| 层 | 路径 |
|----|------|
| 未审核 | `.workbench/memory/*.md`（不含 `absorbed/`） |
| 已吸收 | `.workbench/memory/absorbed/` |
| 概念卡模板 | `.workbench/skills/feynman-card/templates/card.md` |
| 其他模板 | `.workbench/skills/draft/templates/` |
| 固定文档 | `.workbench/knowleddge/` |
| 看板 | `feynman-workbench/` |
| 提示词 | `.workbench/prompts/` |
| 正式卡 | `feynman-artifacts/<领域>/[章/]cards/`（Android 按章；AI/Python/Web/Tools 同层） |
| 学习跟踪 | `feynman-artifacts/<领域>/[章/]track/`（计划、题库、错题） |
| 练习 | `feynman-artifacts/<领域>/[章/]demos/`；Web 为 `feynman-artifacts/Web/demos/js/` |
| 截图 | `feynman-artifacts/<领域>/assets/<编码>/`（按需） |
| 工作台 | `.workbench/` |

未审核只写 `.workbench/memory/`。已吸收的 Demo 笔记在 `absorbed/`，不再当未审核。学习法在 `.workbench/knowleddge/`，看板在 `feynman-workbench/`。Agent 提示词在 `.workbench/prompts/`。当前默认方法是费曼，正文见 [费曼学习法](.workbench/knowleddge/费曼学习法.md)。新领域或新章的目录只由 `feynman-layout` 按本表骨架创建。看板由 `feynman-workbench` 创建或核对。已有 `feynman-artifacts/` 和 `feynman-workbench/` 只沿用，不清空。

## 工作流

1. 直接使用 `feynman-mode`。先查 `INDEX.md` 与 `feynman-artifacts/` 下已有卡。
2. 新领域或新章：由 `start` 剧本慢慢起草内容骨架。确认后再建目录、再写跟踪文件。
3. 新想法只写 `.workbench/memory/`。学习法和固定项目文档写 `.workbench/knowleddge/`，不进领域卡。
4. 新建概念卡：用户先讲，再由 `feynman-card` 复制 `.workbench/skills/feynman-card/templates/card.md` 起草。句式按下面「概念卡合同」。过程卡用 `.workbench/skills/draft/templates/runbook.md`。学习计划、题库、错题库分别复制同目录的 `plan.md`、`quiz.md`、`miss.md`。
5. 审查、督促、晋升：由 `feynman-mode` 跑对应剧本。
6. 改正式卡或 INDEX 时说明「已晋升 / 仍待审查」。
7. 晋升须先过审卡 / 验收过程卡 / 审 demo。用户确认后才落盘，并更新 `INDEX.md`。未确认不删 memory，也不把未审核笔记当已验证真理写入正式卡。

## 概念卡合同

写或改 `feynman-artifacts/` 下的概念卡（有「问」的卡）时遵守。学习计划、面试题库、错题库、过程卡、`demos/`、代码和看板不要改成这套排版。

### 排版

正面三行，其余用 `<details>` 折叠：

1. **问：** 只问一件事。
2. **一句话：** 每句一个事实。
3. **例：** 一个具体例子。这里不写类比。

折叠顺序：答、类比（没有就删掉）、易错、相关、参考。

### ASD-STE100 短规则

- 一句一个事实，用句号结束。
- 用主动语态，写出动作的主体。
- 一个概念只用一个术语，不换近义词。
- 警告用「不要」开头，单独成句。
- 类比只放在「类比」。不写进问、答、一句话、例、易错。
- 不编造事实、接口或例子。
- 「答」用自己的话。不用链接列表、大段源码或「见官方文档」充当答案。

不合格：写入是异步的，要等回调才算设备收下，就像寄信。

合格：写入是异步的。设备侧结果在 `onCharacteristicWrite` 中。
