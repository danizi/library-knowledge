---
name: feynman-mode
description: >-
  费曼学习入口。用户直接调用 feynman-mode，或说出学习动作时使用。
  新内容先慢慢起草骨架。用户说 我要学、我要学习、入门、新建学习、开一门、
  教我、讲清楚、忘了、我来讲、审卡、卡片纠错、审 demo、代码审查、
  demo 纠错、督促我、周检、整理 memory、晋升、更新索引、验收过程卡、冷启动、
  按 runbook 检查、默答、帮我做、输出卡、整章、多日、跨章 时也使用。
---

# 费曼学习入口

先读 `AGENTS.md`。匹配一份剧本。把剧本步骤写入待办。从 `.workbench/skills/<name>/SKILL.md` 加载当前步骤点名的叶子。按剧本的「回复」收束。

用户直接调用本技能。新内容打开 `start`，慢慢起草内容骨架。用户已经说出更具体的学习动作时，再按下表匹配。

不要让用户列出技能。不要在这里复述叶子技能的正文。

剧本就在本文件旁边。打开 `playbooks/<name>.md`。剧本不是技能。

日常学习不要调用 `feynman-forge`。`feynman-forge` 只在造技能时使用。

## 匹配

短语同时出现时，上面的优先。

| 优先级 | 用户说 | 剧本 |
|---|---|---|
| P0 | 直接调用 `feynman-mode` 且要开新内容；或说 我要学、我要学习、入门、新建学习、开一门 | `start` |
| P1 | 整章、多日、跨章、教我整章 | `figure-it-out` |
| P2 | 默答、帮我做、输出卡，或没有对上的剧本 | `figure-it-out` |
| P3 | 教我、讲清楚、忘了、我来讲。包括 教我 D2、教我 ACT D2 | `teach` |
| P4 | 审卡、卡片纠错 | `review-card` |
| P5 | 审 demo、代码审查、demo 纠错 | `review-demo` |
| P6 | 督促我、周检 | `coach` |
| P7 | 整理 memory、晋升、更新索引 | `promote` |
| P8 | 验收过程卡、冷启动、按 runbook 检查 | `verify-runbook` |

裸「教我」仍打开 `teach`。随后由 `lookup` 使用合同里的当前学习线。「教我」「讲清楚」「忘了」都是用户自己讲，再由听众来听。

## 叶子

只加载当前步骤点名的叶子：

- `lookup`
- `draft`
- `commit`
- `review`
- `practice`
- `feynman-select`
- `feynman-audit`
- `feynman-source`
- `feynman-compress`
- `feynman-card`
- `feynman-recall`
- `feynman-layout`
- `feynman-workbench`

## 扩展

- 新口令：加一份剧本，并把触发短语写进本说明。
- 再造费曼技能：先确认方法篇，再改 `feynman-forge`，然后重新生成。不要直接改生成后的费曼叶子。
