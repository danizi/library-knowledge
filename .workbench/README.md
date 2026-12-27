# 工作台

本目录是仓库里的工作台。技能都在这里。正式卡片在 `feynman-artifacts/`。看板在 `feynman-workbench/`。工作流合同在根目录 [`AGENTS.md`](../AGENTS.md)。

## 用法

直接使用 `feynman-mode`。`feynman-mode` 打开一份剧本，再按步调用费曼叶子和库务叶子。

新内容先慢慢起草骨架：领域、章、前缀、目录、计划、题库、错题库。每一步等确认。

「教我」「讲清楚」「忘了」是你自己讲，再让听众判断听懂没有。

| 你要做的事 | 入口 |
|------|--------|
| 开新内容、慢慢起草骨架 | `feynman-mode` |
| 自己讲、审查、督促、晋升、默答、整章 | `feynman-mode` |
| 造费曼技能 | `feynman-forge` |
| 每日新闻简报 | `daily-briefing` |
| 改界面 / critique / polish | `impeccable`（技能文件当前不在磁盘上） |

## 目录

```text
.workbench/
├── README.md
├── knowleddge/费曼学习法.md
└── skills/         # 技能正文、剧本和拟稿模板
```

| 目录 | 作用 |
|------|------|
| `knowleddge/` | 费曼学习法正文。给人读。`feynman-forge` 先读这一篇。 |
| `skills/` | 全部技能正文。入口 `skills/feynman-mode/SKILL.md`。剧本在 `skills/feynman-mode/playbooks/`。Cursor 入口挂在 `.cursor/skills/feynman-mode` |
| `skills/feynman-card/templates/` | 概念卡 |
| `skills/draft/templates/` | 过程卡、闪念、学习计划、题库、错题库 |

## 落盘

- 新领域或新章 → 直接使用 `feynman-mode`。`feynman-layout` 只建 `cards/` `track/` `demos/`
- 概念卡 → 复制 `skills/feynman-card/templates/card.md` 到 `feynman-artifacts/<领域>/[章/]cards/`
- 过程卡 → 复制 `skills/draft/templates/runbook.md`
- 学习计划、题库、错题库 → 复制 `skills/draft/templates/plan.md`、`quiz.md`、`miss.md` 到 `track/`
- 看板 → `python3 feynman-workbench/kanban_server.py`。缺看板时由 `feynman-workbench` 核对或补缺
- 晋升后更新根目录 `INDEX.md`
