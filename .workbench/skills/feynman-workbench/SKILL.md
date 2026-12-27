---
name: feynman-workbench
description: >-
  创建或核对 feynman-workbench 看板产物。仅在 feynman-mode 或用户明确调用时使用。
disable-model-invocation: true
---

# 建看板

先读 `AGENTS.md`。

保证这些产物在 `feynman-workbench/`：

- `kanban.html`
- `kanban_server.py`
- 服务跑起来之后才会出现的 `kanban.sqlite`

已经存在时，只核对，不重做，不清空数据库。

缺文件时，先报告缺哪一份。用户确认后，才补缺失的看板文件。不要另起一套目录名。

看板从根目录 `INDEX.md` 读卡片。`kanban_server.py` 用 `INDEX.md` 和 `feynman-artifacts/` 找仓库根。

启动命令：`python3 feynman-workbench/kanban_server.py`。

不要回写正式卡。不要改 `feynman-artifacts/` 里的 Markdown。
