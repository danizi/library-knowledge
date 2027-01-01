---
name: feynman-workbench
description: >-
  创建或核对 feynman-workbench 看板产物。仅在入口或用户明确调用时使用。
disable-model-invocation: true
---

# 入看板

先读 `.workbench/skills/feynman-mode/contract.md`。

保证这些产物在 `feynman-workbench/`：

- `kanban.html`
- `kanban_server.py`
- 服务跑起来之后才会出现的 `kanban.sqlite`

已经存在时，只核对，不重做，不清空数据库。

缺文件时，先报告缺哪一份。用户确认后，才补缺失的看板文件。不要另起一套目录名。

看板扫 `feynman-artifacts/**/cards/*.md`。`kanban_server.py` 用 `feynman-artifacts/` 找仓库根。`INDEX.md` 还在时，看板仍可读索引里的练习和待建项。查重不要读 `INDEX.md`。

点名了一张卡时，核对该卡文件是否已经在 `cards/` 下。文件已在，看板就能看到。空卡也算入看板。

启动命令：`python3 feynman-workbench/kanban_server.py`。

不要回写正式卡。不要改 `feynman-artifacts/` 里的 Markdown。
