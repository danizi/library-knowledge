# 工作台合同

本文件是工作流合同的正文。技能读这里，不读根目录 `AGENTS.md` 里的细则。

根目录 [`AGENTS.md`](../../../AGENTS.md) 只给宿主发现。宿主先打开本文件，再按本文件工作。本文件缺失时停止，不要凭记忆补合同。

编排说明：[`README.md`](../../README.md)

工作台正文只放在 `.workbench/`。技能正文在 [`skills/`](../)。剧本在 `skills/feynman-mode/playbooks/`，剧本不是技能。需要技能时打开 `.workbench/skills/<name>/SKILL.md`。Cursor 从 [`.cursor/skills/feynman-mode`](../../../.cursor/skills/feynman-mode/SKILL.md) 发现入口，该路径指向同一份技能。

## 入口

直接使用 `feynman-mode`。`feynman-mode` 匹配一份剧本，或打开匹配表点名的技能。每个技能只做一件事。用户不必手写技能顺序。

入口面向所有领域。费曼是当前默认学习方法。卡片是学习产物里的一种。

新内容先慢慢起草骨架。领域、章、前缀、目录分步起草，用户确认后再落盘。

用户已经说出动作时，按下表匹配。

| 优先级 | 说法 | 打开 |
|------|------|------|
| P0 | 我要学、我要学习、入门、新建学习、开一门 | `start` |
| P1 | 整章、多日、跨章、教我整章 | `figure-it-out` |
| P2 | 默答、帮我做、没有对上的大活 | `figure-it-out` |
| P3 | 做知识卡、输出卡、给了题目、教我、讲清楚、忘了、我来讲、教我 D2、教我 ACT D2 | `learn` |
| P4 | 审卡、卡片纠错 | `review-card` |
| P5 | 审 demo、代码审查、demo 纠错 | `review-demo` |
| P6 | 督促我、周检 | `coach` |
| P7 | 整理 memory、晋升 | `promote` |
| P8 | 验收过程卡、冷启动、按 runbook 检查 | `verify-runbook` |
| P9 | 每日新闻简报、今日简报、GitHub 热门、今日热门项目 | `daily-briefing` |

短语同时出现时，上面的优先。裸「教我」也进 `learn`。直接调用 `feynman-mode` 进 `learn`。用户要开一门、且还没有题目时，进 `start`。「教我」「讲清楚」「忘了」是用户自己讲，再由 `feynman-audit` 来听。没有对上的工作进 `figure-it-out`。`teach` 只转到 `learn`。

| 说法 | Skill |
|------|--------|
| 造费曼技能 | `feynman-forge` |
| 改界面 / critique / polish | `impeccable` |

`impeccable` 的技能文件当前不在磁盘上。用户没要求恢复之前，不要假装还能改界面。

## 原则

任何领域、任何入口，适用时先读完整原则技能，再继续工作。一条原则改了决定时，回复里用一句话点名。没改决定就不提。原则技能关掉自动调用，由本合同点名后打开。

原则冲突时：第一次出现的专业词白话要留下。裁剪上下文时，留下当前步骤的验收事实、这句白话，以及用户确认前要看的草稿。用户要靠它做决定的事实也要留下。

| 原则 | 何时读 |
|------|--------|
| 少说废话 | 写回复、卡片、文档或技能正文。打开 `.workbench/skills/principle-cut-filler/SKILL.md` |
| 黑话先讲白话 | 回复或讲解里第一次出现专业词。打开 `.workbench/skills/principle-plain-on-first-use/SKILL.md` |
| 上下文裁剪 | 要读长文件、长对话或批量查找。打开 `.workbench/skills/principle-guard-context/SKILL.md` |
| 减少阅读负担 | 塑造或审查回复、卡片、文档、技能或代码。打开 `.workbench/skills/principle-minimize-reader-load/SKILL.md` |

## 技能

| 层 | 路径 | 职责 |
|----|------|------|
| 入口 | `.workbench/skills/feynman-mode/SKILL.md` | 匹配口令，打开剧本或点名技能，按需加载原则 |
| 原则 | `.workbench/skills/principle-*/SKILL.md` | 一条约束只写一件事。任何领域适用时加载 |
| 剧本 | `.workbench/skills/feynman-mode/playbooks/` | 只写步骤顺序 |
| 造技能 | `.workbench/skills/feynman-forge/SKILL.md` | 熟读方法篇后一次造齐费曼技能 |
| 费曼技能 | `.workbench/skills/feynman-*/SKILL.md` | 写标题、听讲人话、抓卡壳、编故事、建立骨架、入看板、压缩、装卡、默答 |
| 库务技能 | `.workbench/skills/lookup|draft|commit|review|practice/` | 查找、拟稿、落盘、审查、练习 |
| 工作台技能 | `.workbench/skills/daily-briefing/` | 简报 |

扩展规则：新口令加一份剧本，或把已有技能写进本合同的「入口」表。新原则加一份 `principle-*` 技能，并写进本合同的「原则」表。入口按本合同加载，不另抄这两张表。当前默认方法是费曼。再造费曼技能时，先确认方法篇，再改 `feynman-forge`，然后重新生成。不要直接改生成后的费曼技能。方法正文放在 `.workbench/skills/feynman-forge/费曼学习法.md`，给人读。技能引用方法篇，不代替方法篇。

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
| 练习 | `feynman-artifacts/<领域>/[章/]demos/`；Web 为 `feynman-artifacts/Web/demos/js/` |
| 截图 | `feynman-artifacts/<领域>/assets/<编码>/`（按需） |
| 工作台 | `.workbench/` |

未审核只写 `.workbench/memory/`。已吸收的 Demo 笔记在 `absorbed/`，不再当未审核。学习法在 `.workbench/skills/feynman-forge/`，看板在 `feynman-workbench/`。Agent 提示词在 `.workbench/prompts/`。当前默认方法是费曼，正文见 [费曼学习法](../feynman-forge/费曼学习法.md)。新领域或新章的目录只由 `feynman-layout` 按本表骨架创建。看板由 `feynman-workbench` 创建或核对。已有 `feynman-artifacts/` 和 `feynman-workbench/` 只沿用，不清空。

查找已有卡时扫 `feynman-artifacts/**/cards/*.md`。对照文件名、`# 标题`、`tags`、`掌握目标`。不要查 `INDEX.md`。看板也扫卡片目录。`INDEX.md` 还在时，看板仍可用它补练习和待建项。

## 工作流

1. 直接使用 `feynman-mode`。学习时先扫卡片目录，判断这件事有没有卡。
2. 新领域或新章：由 `start` 剧本慢慢起草内容骨架。确认后再建目录。
3. 新想法只写 `.workbench/memory/`。学习法写 `.workbench/skills/feynman-forge/`。其他固定项目文档写 `.workbench/knowleddge/`。都不进领域卡。
4. 做一张卡按方法篇顺序：写标题、查有没有、建立骨架、入看板、说人话、抓卡壳、编故事、收卡。空卡由 `feynman-card` 复制 `.workbench/skills/feynman-card/templates/card.md` 起草。描述等用户讲过再写。句式按下面「概念卡合同」。过程卡用 `.workbench/skills/draft/templates/runbook.md`。建立骨架只由 `feynman-layout` 建 `cards/` 和 `demos/`。
5. 审查、督促、晋升：由 `feynman-mode` 跑对应剧本。
6. 改正式卡时说明「已晋升 / 仍待审查」。空卡写「起草中 · 仍待审查」。
7. 晋升须先过审卡 / 验收过程卡 / 审 demo。用户确认后才落盘。未确认不删 memory，也不把未审核笔记当已验证真理写入正式卡。

## 回复

每次回复都带下面几块。没有的块删掉。剧本另有收束句时，收束句并进这几块，不另起一套。回复格式写在入口技能里，合同只定必须有什么。

1. **汇总：** 当前目标。已经做到哪。还差什么。
2. **怎么做：** 达到这个目标的步骤。标出当前这一步。只写用户这一步要做的事。
3. **新卡：** 讲解里出现、库里还没有正式卡的专业概念。通知用户另建卡。当前卡不展开这些概念。没有新概念就删掉这一块。
4. **查到相近卡：** 查找吃不准时列出。没有就删掉这一块。
5. **本轮听众：** 抓卡壳时写本轮在听的那一个角色。还没讲人话就删掉这一块。

当前目标只装一件事。旁边的概念记进「新卡」，不追进当前讲解。状态用 ✅ ▶ ⏳ ❓ ⚠️。

## 查有没有

扫卡片文件。文字不完全相同，先归一错字和空格。`activit` 对上 `Activity`。`组建` 对上 `组件`。

- 同一概念：给出已有卡。问复习还是改卡。不要另建一张。
- 相近但不是同一件事：开新卡。旧卡留作关联卡。
- 吃不准：列出最像的 1 到 3 张。等用户选。
- 没有：开新卡。

## 概念卡合同

写或改 `feynman-artifacts/` 下的概念卡时遵守。过程卡、`demos/`、代码和看板不要改成这套排版。

### 排版

文件头写标签。正文按这个顺序：

1. `# 标题`。一个概念。
2. 空卡可加一行状态：`状态：起草中 · 仍待审查`。描述写好后删掉这一行。
3. 描述。用自己的话讲清这一件事。每句一个事实。空卡先写「待用户讲。」
4. `掌握目标：` 写能讲出什么。
5. `关联卡：` 下面用 Markdown 链接列出旁边的卡。路径含空格时用 `<>` 包住。没有关联卡就删掉这一段。

标签写在文件头：

```yaml
---
tags: [领域, 章, 标题]
---
```

### ASD-STE100 短规则

- 一句一个事实，用句号结束。
- 用主动语态，写出动作的主体。
- 一个概念只用一个术语，不换近义词。
- 警告用「不要」开头，单独成句。
- 不编造事实、接口或例子。
- 描述用自己的话。不用链接列表、大段源码或「见官方文档」充当描述。

不合格：写入是异步的，要等回调才算设备收下，就像寄信。

合格：写入是异步的。设备侧结果在 `onCharacteristicWrite` 中。
