# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

推断：单文件静态 HTML/CSS/JS，双击即可打开。用户要求看板以网页交付；本仓库没有前端框架，已有的网页成品是单页 HTML。技术栈没有单独再问一轮。

## Users

维护这份个人知识库的人，在自己的 Mac 上复习 Android、Web、Tools 卡片。一次只处理学习状态：还没写、正在学、等审查、自己确认能默答。

## Product Purpose

把知识库里的卡片放进一块可过滤、可编辑的看板上，并在卡片里直接展示图片、时序图和 UML。成功是：打开页面就能按状态找到卡，改完仍在，正式 Markdown 不被改写。

## Positioning

状态来自仓库里已经写下的证据（待建、仍待审查、已有正文），不是一张空白便利贴墙。图是卡片上的插件，点开就能改源码并重画。

## Operating Context

本地打开 `feynman-workbench/kanban.html`。正式卡在 `feynman-artifacts/Android|AI|Web|Tools|Python/`，索引入口是 `INDEX.md`。学习状态四列：未开始、在学、待审查、已掌握。编辑结果留在这台浏览器。

## Capabilities and Constraints

- 过滤：搜索、领域、类型，三条件同时生效。
- 编辑：标题、状态、领域、类型、标签，以及正文 / 图片 / 时序图 / 类图 / 流程图 / 状态图。拖到另一列等于改状态。
- 插件是一张登记表，图由对应插件绘制。
- 不回写 `feynman-artifacts/` 下的正式卡。
- 快照不把「已经写了」标成「已掌握」。已掌握开始是空的，由人自己拖入。
- 未决：要不要以后把浏览器里的修改导回某张卡。当前不做。

## Brand Commitments

视觉跟随苹果系统界面：旧金山 / 苹方、系统色、分组底、标准控件。这是用户明确指定的约束。

## Evidence on Hand

- `feynman-artifacts/` 下已有的正式卡。
- `INDEX.md` 与卡片文首的「仍待审查 / 仍待审卡 / 待建」。
- 没有任何人称「已掌握」的记录。示例图是为了展示插件，须标成示例。

## Product Principles

- 状态跟仓库证据走，不替用户宣布已经会了。
- 看板上的修改留在浏览器，正式卡仍走原来的审查。
- 过滤先于把所有卡堆在一列里。
- 图是卡片内容，跟着卡片走，不铺在页面背景上。
- 新的一种图，登记一个插件，而不是改卡片结构。
