# 工作台

本目录是仓库里的工作台。技能都在这里。正式卡片在 `feynman-artifacts/`。看板在 `feynman-workbench/`。工作流合同正文在 [`skills/feynman-mode/contract.md`](skills/feynman-mode/contract.md)。根目录 [`AGENTS.md`](../AGENTS.md) 只给宿主发现。

## 用法

原则技能面向所有领域。任何入口适用时，先读 [`skills/feynman-mode/contract.md`](skills/feynman-mode/contract.md) 的「原则」表，再打开对应技能。

直接使用 `feynman-mode`。匹配表和原则表只写在 [`skills/feynman-mode/contract.md`](skills/feynman-mode/contract.md)。`feynman-mode` 按合同打开一份剧本或点名技能，再按步调用技能。

新内容先慢慢起草骨架：领域、章、前缀、目录。每一步等确认。

「教我」「讲清楚」「忘了」是你自己讲，再让听众判断听懂没有。做一张卡按 `learn`：写标题、查有没有、建立骨架、入看板、说人话、抓卡壳、编故事、收卡。查已有卡时扫卡片目录，不查 `INDEX.md`。

| 你要做的事 | 入口 |
|------|--------|
| 本仓库里的工作 | `feynman-mode` |
| 开新内容、慢慢起草骨架 | `feynman-mode` |
| 自己讲、审查、督促、晋升、默答、整章 | `feynman-mode` |
| 造费曼技能 | `feynman-forge` |
| 每日新闻简报 | `feynman-mode` 或 `daily-briefing` |
| 改界面 / critique / polish | `impeccable`（技能文件当前不在磁盘上） |

## 目录

```text
.workbench/
├── README.md
├── knowleddge/
└── skills/         # 技能正文、剧本和拟稿模板
    ├── feynman-mode/contract.md  # 工作流合同正文
    └── feynman-forge/费曼学习法.md
```

| 目录 | 作用 |
|------|------|
| `skills/feynman-mode/contract.md` | 工作流合同正文。技能读这里。 |
| `skills/feynman-forge/费曼学习法.md` | 费曼学习法正文。给人读。`feynman-forge` 先读这一篇。 |
| `knowleddge/` | 其他固定项目文档。简报 HTML 也写在这里。 |
| `skills/` | 全部技能正文。入口 `skills/feynman-mode/SKILL.md`。剧本在 `skills/feynman-mode/playbooks/`。Cursor 入口挂在 `.cursor/skills/feynman-mode` |
| `skills/feynman-card/templates/` | 概念卡 |
| `skills/draft/templates/` | 过程卡、闪念 |

## 落盘

- 新领域或新章 → 直接使用 `feynman-mode`。「建立骨架」由 `feynman-layout` 只建 `cards/` `demos/`
- 概念卡 → 复制 `skills/feynman-card/templates/card.md` 到 `feynman-artifacts/<领域>/[章/]cards/`。先写空卡，讲清后再收描述
- 过程卡 → 复制 `skills/draft/templates/runbook.md`
- 看板 → `python3 feynman-workbench/kanban_server.py`。看板扫卡片目录。缺看板时由 `feynman-workbench` 核对或补缺
- 查已有卡 → 扫 `feynman-artifacts/**/cards/*.md`。不要查 `INDEX.md`
