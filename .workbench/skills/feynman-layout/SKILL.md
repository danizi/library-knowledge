---
name: feynman-layout
description: >-
  创建或核对 feynman-artifacts 目录骨架。仅在 feynman-mode 或用户明确调用时使用。
disable-model-invocation: true
---

# 建产物目录

先读 `AGENTS.md`。用户确认后才建目录。

若仓库根上还没有 `feynman-artifacts/`，先建这个根目录。

一次只为一个领域或一章创建合同骨架：

- 同层领域：`feynman-artifacts/<领域>/cards/`、`track/`、`demos/`
- 按章领域：`feynman-artifacts/<领域>/<章>/cards/`、`track/`、`demos/`
- Web 的练习目录：`feynman-artifacts/Web/demos/js/`

空的 `cards/` 和 `demos/` 各放一个 `.gitkeep`，让 git 留下骨架。

卡片需要截图之前，不要建 `assets/`。
不要创建 demo 工程、卡片、计划或索引行。
不要覆盖已有路径。骨架已经存在时，报告路径并停止。
不要清空已有的卡、计划、题库、错题库和 demo。

返回已创建或已核对的路径。
