---
name: feynman-forge
description: >-
  熟读费曼学习法后，一次创建费曼学习所需的技能。
  用户说 造费曼技能、创建费曼技能、feynman-forge 时使用。
  日常学习不要调用本技能。
---

# 造费曼技能

先读 `.workbench/knowleddge/费曼学习法.md`。没有这篇，停止，不要凭记忆造技能。

本技能只做两件事：熟读方法篇；按方法篇一次造齐下面的技能。造完就停。学习过程中不要用本技能补洞。

方法正文给人读。不要把方法篇抄进技能里代替原文。

## 要造的技能

每个技能只做一件事。已经存在且职责相同，就跳过。不要改名充数。

| 技能 | 只做这一件事 | 对上方法 |
|---|---|---|
| `feynman-select` | 选定一件事，写出标题和一句「问」 | 第 1 步 |
| `feynman-audit` | 听用户假装教。小孩、初中生、专业领域者判断听懂没有 | 讲给另一个人 |
| `feynman-source` | 按卡壳回出处。只报告对不上的句子 | 第 3 步 |
| `feynman-compress` | 压成一句话。压不动就建议拆卡 | 第 4 步 |
| `feynman-card` | 把用户已经讲过的内容装进概念卡。不代写「答」 | 四步落到卡上 |
| `feynman-recall` | 只给用户看「问」。用户讲完再对「答」 | 准则第 7 条 |
| `feynman-layout` | 建或核对 `feynman-artifacts` 骨架 | 产物目录 |
| `feynman-workbench` | 建或核对 `feynman-workbench` 看板产物 | 产物目录 |

听众角色只写在 `feynman-audit` 里。不要给每个听众单独造技能。

查找、拟稿、落盘、审卡、练习、入口，不是本技能要造的费曼步骤。

## 怎么造

1. 把技能表交给用户。用户确认前，不要写 `SKILL.md`。
2. 确认后，把每个技能写到 `.workbench/skills/<名字>/SKILL.md`。
3. 需要口头叫到时，把技能挂进 `feynman-mode`。
4. 回报已造、已跳过、仍待确认的技能。

不要清空已有的 `feynman-artifacts/` 和 `feynman-workbench/`。
