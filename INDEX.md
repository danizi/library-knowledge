# 卡片索引

按领域浏览；新建或移动卡片后请同步更新本页。  
费曼学习法产物根目录：`feynman-artifacts/` · 概念卡模板（费曼：问/答/一句话/例或类比/易错）：`[.workbench/skills/feynman-card/templates/card.md](.workbench/skills/feynman-card/templates/card.md)` · 编排：`[.workbench/README.md](.workbench/README.md)`

卡片文件名写成 `编码 标题.md`，层级用点号，例如 `ACT-001.01 Activity生命周期.md`。路径含空格时，链接写成 `[标题](<feynman-artifacts/Android/<章>/cards/编码 标题.md>)`，用 `<>` 包真实路径。

> `feynman-artifacts/Android|AI|Web|Tools|Python` 下概念卡正面是问、一句话、一个例子。答、类比、易错、相关、参考折叠。句子一句一个事实。  
> `demos/js/` 仍是练习场，不成概念卡。  
> 学习法和固定项目文档在 `.workbench/knowleddge/`，不占领域编号。  
> 工作台正文在 `.workbench/`。学习技能在 `.workbench/skills/`。直接使用 `feynman-mode`。

---

## 工作台

- [工作台说明](.workbench/README.md)
- [feynman-mode](.workbench/skills/feynman-mode/SKILL.md) — 学习入口
- [Cursor 入口](.cursor/skills/feynman-mode/SKILL.md) — 同上，给 Cursor 发现
- [feynman-forge](.workbench/skills/feynman-forge/SKILL.md) — 熟读方法篇后造费曼技能
- [feynman-select](.workbench/skills/feynman-select/SKILL.md)
- [feynman-audit](.workbench/skills/feynman-audit/SKILL.md)
- [feynman-source](.workbench/skills/feynman-source/SKILL.md)
- [feynman-compress](.workbench/skills/feynman-compress/SKILL.md)
- [feynman-card](.workbench/skills/feynman-card/SKILL.md)
- [feynman-recall](.workbench/skills/feynman-recall/SKILL.md)
- [feynman-layout](.workbench/skills/feynman-layout/SKILL.md) — 新建领域或章时建目录
- [feynman-workbench](.workbench/skills/feynman-workbench/SKILL.md) — 核对或补齐看板
- [lookup](.workbench/skills/lookup/SKILL.md)
- [draft](.workbench/skills/draft/SKILL.md)
- [commit](.workbench/skills/commit/SKILL.md)
- [review](.workbench/skills/review/SKILL.md)
- [practice](.workbench/skills/practice/SKILL.md)
- [daily-briefing](.workbench/skills/daily-briefing/SKILL.md) — 每日新闻简报
- [impeccable](.workbench/skills/impeccable/SKILL.md) — 改界面。技能文件当前不在磁盘上
- [概念卡模板](.workbench/skills/feynman-card/templates/card.md)
- [过程卡模板](.workbench/skills/draft/templates/runbook.md)
- [学习计划模板](.workbench/skills/draft/templates/plan.md)
- [题库模板](.workbench/skills/draft/templates/quiz.md)
- [错题库模板](.workbench/skills/draft/templates/miss.md)

## 固定文档

- [费曼学习法](.workbench/knowleddge/费曼学习法.md) — 本库学习行为准则；**仍待审查**
- [学习方法总表](.workbench/knowleddge/学习方法总表.md) — 三个难点对应哪套方法；各篇均 **仍待审查**
  - [主动回忆](.workbench/knowleddge/主动回忆.md)
  - [间隔重复](.workbench/knowleddge/间隔重复.md)
  - [交错练习](.workbench/knowleddge/交错练习.md)
  - [刻意练习](.workbench/knowleddge/刻意练习.md)
  - [自我解释与精细提问](.workbench/knowleddge/自我解释与精细提问.md)
  - [概念图](.workbench/knowleddge/概念图.md)
  - [按章学习路线](.workbench/knowleddge/按章学习路线.md)
- [知识看板](feynman-workbench/kanban.html) — 网页。先运行 `python3 feynman-workbench/kanban_server.py`。点开可看详情，普通编辑和 Markdown 可切换。不回写正式卡

---

## Android

### ACT · Activity

- [ACT 学习计划 · 7 天稳妥](feynman-artifacts/Android/ACT/track/ACT学习计划.md)
- [ACT 面试题库](feynman-artifacts/Android/ACT/track/ACT面试题库.md)
- [ACT 错题库](feynman-artifacts/Android/ACT/track/ACT错题库.md) — 只记你答歪过的，复习优先于题库全表
- Demo（命名：`act-d{天}-主题`；与 `fg-d*` / `svc-d*` / `br-d*` / `cp-d*` 各算各的）
  - [act-d0-hello](feynman-artifacts/Android/ACT/demos/act-d0-hello/)（D0）
  - [act-d1-two-screens](feynman-artifacts/Android/ACT/demos/act-d1-two-screens/)（D1）
  - [act-d2-lifecycle-log](feynman-artifacts/Android/ACT/demos/act-d2-lifecycle-log/)（D2）
  - [act-d3-intent-extra](feynman-artifacts/Android/ACT/demos/act-d3-intent-extra/)（D3）
  - [act-d4-survive-rotate](feynman-artifacts/Android/ACT/demos/act-d4-survive-rotate/)（D4）
  - [act-d5-host-fragment](feynman-artifacts/Android/ACT/demos/act-d5-host-fragment/)（D5）
- [ACT-001 Activity](<feynman-artifacts/Android/ACT/cards/ACT-001 Activity.md>)
  - [ACT-001.01 Activity生命周期](<feynman-artifacts/Android/ACT/cards/ACT-001.01 Activity生命周期.md>)
  - [ACT-001.02 Intent与传参](<feynman-artifacts/Android/ACT/cards/ACT-001.02 Intent与传参.md>)
  - [ACT-001.03 配置变更与状态](<feynman-artifacts/Android/ACT/cards/ACT-001.03 配置变更与状态.md>)
  - [ACT-001.04 启动模式与任务栈](<feynman-artifacts/Android/ACT/cards/ACT-001.04 启动模式与任务栈.md>)



### FG · Fragment

- [FG 学习计划 · 11 天稳妥](feynman-artifacts/Android/FG/track/FG学习计划.md)
- [FG 面试题库](feynman-artifacts/Android/FG/track/FG面试题库.md)
- [FG 错题库](feynman-artifacts/Android/FG/track/FG错题库.md)
- Demo（交界工程在 ACT 目录；FG 自有 `fg-d*`）
  - [act-d5-host-fragment](feynman-artifacts/Android/ACT/demos/act-d5-host-fragment/)（D0 · 交界，工程仍在 ACT 目录）
  - [fg-d1-backstack](feynman-artifacts/Android/FG/demos/fg-d1-backstack/)（D1）
  - [fg-d2-dialog-fragment](feynman-artifacts/Android/FG/demos/fg-d2-dialog-fragment/)（D2）
  - [fg-d3-fragment-transaction](feynman-artifacts/Android/FG/demos/fg-d3-fragment-transaction/)（D3）
  - [fg-d4-view-lifecycle](feynman-artifacts/Android/FG/demos/fg-d4-view-lifecycle/)（D4）
  - [fg-d5-fragment-result](feynman-artifacts/Android/FG/demos/fg-d5-fragment-result/)（D5）
  - [fg-d6-nested-fragment](feynman-artifacts/Android/FG/demos/fg-d6-nested-fragment/)（D6）
  - [fg-d7-fragment-args](feynman-artifacts/Android/FG/demos/fg-d7-fragment-args/)（D7）
  - [fg-d8-navigation](feynman-artifacts/Android/FG/demos/fg-d8-navigation/)（D8）
  - [fg-d9-viewpager2](feynman-artifacts/Android/FG/demos/fg-d9-viewpager2/)（D9）
- [FG-001 Fragment](<feynman-artifacts/Android/FG/cards/FG-001 Fragment.md>)
  - [FG-001.01 Fragment生命周期](<feynman-artifacts/Android/FG/cards/FG-001.01 Fragment生命周期.md>)
  - [FG-001.02 DialogFragment](<feynman-artifacts/Android/FG/cards/FG-001.02 DialogFragment.md>)
  - [FG-001.03 Fragment回退栈](<feynman-artifacts/Android/FG/cards/FG-001.03 Fragment回退栈.md>)
  - [FG-001.04 Fragment通信](<feynman-artifacts/Android/FG/cards/FG-001.04 Fragment通信.md>)
  - [FG-001.05 Fragment与Activity关联](<feynman-artifacts/Android/FG/cards/FG-001.05 Fragment与Activity关联.md>)
  - [FG-001.06 Fragment事务](<feynman-artifacts/Android/FG/cards/FG-001.06 Fragment事务.md>)
  - [FG-001.07 viewLifecycleOwner](<feynman-artifacts/Android/FG/cards/FG-001.07 viewLifecycleOwner.md>)
  - [FG-001.08 嵌套Fragment](<feynman-artifacts/Android/FG/cards/FG-001.08 嵌套Fragment.md>)
  - [FG-001.09 Fragment传参与状态](<feynman-artifacts/Android/FG/cards/FG-001.09 Fragment传参与状态.md>)
  - [FG-001.10 Navigation与Fragment](<feynman-artifacts/Android/FG/cards/FG-001.10 Navigation与Fragment.md>)
  - [FG-001.11 ViewPager2与Fragment](<feynman-artifacts/Android/FG/cards/FG-001.11 ViewPager2与Fragment.md>)



### SVC · Service

- [SVC 学习计划 · 8 天稳妥](feynman-artifacts/Android/SVC/track/SVC学习计划.md)
- [SVC 面试题库](feynman-artifacts/Android/SVC/track/SVC面试题库.md)
- [SVC 错题库](feynman-artifacts/Android/SVC/track/SVC错题库.md)
- Demo（命名：`svc-d{天}-主题`，目录 `SVC/demos/`；待建）
  - svc-d0-hello … svc-d5-workmanager-boundary（按计划待建）
- 卡片（待建）
  - SVC-001 Service
  - SVC-001.01 生命周期
  - SVC-001.02 绑定与 Binder
  - SVC-001.03 前台 Service
  - SVC-001.04 后台限制与 WorkManager



### BR · BroadcastReceiver

- [BR 学习计划 · 6 天稳妥](feynman-artifacts/Android/BR/track/BR学习计划.md)
- [BR 面试题库](feynman-artifacts/Android/BR/track/BR面试题库.md)
- [BR 错题库](feynman-artifacts/Android/BR/track/BR错题库.md) — 题号 **BR1–**，勿与 ACT「B 档」混淆
- Demo（命名：`br-d{天}-主题`，目录 `BR/demos/`；待建）
  - br-d0-hello … br-d4-local-vs-system（按计划待建）
- 卡片（待建）
  - BR-001 BroadcastReceiver
  - BR-001.01 动态注册
  - BR-001.02 有序与权限
  - BR-001.03 本地广播与替代



### CP · ContentProvider

- [CP 学习计划 · 5 天稳妥](feynman-artifacts/Android/CP/track/CP学习计划.md)
- [CP 面试题库](feynman-artifacts/Android/CP/track/CP面试题库.md)
- [CP 错题库](feynman-artifacts/Android/CP/track/CP错题库.md)
- Demo（命名：`cp-d{天}-主题`，目录 `CP/demos/`；待建）
  - cp-d0-hello … cp-d3-permission（按计划待建）
- 卡片（待建）
  - CP-001 ContentProvider
  - CP-001.01 CRUD 与 Cursor
  - CP-001.02 权限与导出



### BT · Bluetooth

- [BT 学习计划 · 12 天稳妥](feynman-artifacts/Android/BT/track/BT学习计划.md)
- [BT 面试题库](feynman-artifacts/Android/BT/track/BT面试题库.md)
- [BT 错题库](feynman-artifacts/Android/BT/track/BT错题库.md) — 只记你答歪过的，复习优先于题库全表
- Demo（命名：`bt-d{天}-主题`；与 `act-d*` / `fg-d*` / `svc-d*` / `br-d*` / `cp-d*` 各算各的）
  - [bt-d0-hello](feynman-artifacts/Android/BT/demos/bt-d0-hello/)（D0）
  - [bt-d1-adapter](feynman-artifacts/Android/BT/demos/bt-d1-adapter/)（D1）
  - [bt-d2-permission](feynman-artifacts/Android/BT/demos/bt-d2-permission/)（D2）
  - [bt-d3-scan](feynman-artifacts/Android/BT/demos/bt-d3-scan/)（D3）
  - [bt-d4-scan-settings](feynman-artifacts/Android/BT/demos/bt-d4-scan-settings/)（D4）
  - [bt-d5-connect](feynman-artifacts/Android/BT/demos/bt-d5-connect/)（D5）
  - [bt-d6-read](feynman-artifacts/Android/BT/demos/bt-d6-read/)（D6）
  - [bt-d7-write](feynman-artifacts/Android/BT/demos/bt-d7-write/)（D7）
  - [bt-d8-notify](feynman-artifacts/Android/BT/demos/bt-d8-notify/)（D8）
  - [bt-d9-classic](feynman-artifacts/Android/BT/demos/bt-d9-classic/)（D9）
- [BT-001 蓝牙](<feynman-artifacts/Android/BT/cards/BT-001 蓝牙.md>) — **仍待审查**
  - [BT-001.01 蓝牙权限](<feynman-artifacts/Android/BT/cards/BT-001.01 蓝牙权限.md>) — **仍待审查**
  - [BT-001.02 BLE扫描](<feynman-artifacts/Android/BT/cards/BT-001.02 BLE扫描.md>) — **仍待审查**
  - [BT-001.03 GATT读写](<feynman-artifacts/Android/BT/cards/BT-001.03 GATT读写.md>) — **仍待审查**
  - [BT-001.04 经典蓝牙对照](<feynman-artifacts/Android/BT/cards/BT-001.04 经典蓝牙对照.md>) — **仍待审查**
  - [BT-001.05 清单声明](<feynman-artifacts/Android/BT/cards/BT-001.05 清单声明.md>) — **仍待审查**
  - [BT-001.06 扫描设置](<feynman-artifacts/Android/BT/cards/BT-001.06 扫描设置.md>) — **仍待审查**
  - [BT-001.07 连接与关闭](<feynman-artifacts/Android/BT/cards/BT-001.07 连接与关闭.md>) — **仍待审查**
  - [BT-001.08 写特征](<feynman-artifacts/Android/BT/cards/BT-001.08 写特征.md>) — **仍待审查**
  - [BT-001.09 通知](<feynman-artifacts/Android/BT/cards/BT-001.09 通知.md>) — **仍待审查**



### NFC · NFC

- [NFC 学习计划 · 10 天稳妥](feynman-artifacts/Android/NFC/track/NFC学习计划.md)
- [NFC 面试题库](feynman-artifacts/Android/NFC/track/NFC面试题库.md)
- [NFC 错题库](feynman-artifacts/Android/NFC/track/NFC错题库.md) — 只记你答歪过的，复习优先于题库全表
- Demo（命名：`nfc-d{天}-主题`；与 `act-d*` / `bt-d*` 各算各的）
  - [nfc-d0-hello](feynman-artifacts/Android/NFC/demos/nfc-d0-hello/)（D0）
  - [nfc-d1-adapter](feynman-artifacts/Android/NFC/demos/nfc-d1-adapter/)（D1）
  - [nfc-d2-dispatch](feynman-artifacts/Android/NFC/demos/nfc-d2-dispatch/)（D2）
  - [nfc-d3-view](feynman-artifacts/Android/NFC/demos/nfc-d3-view/)（D3）
  - [nfc-d4-read](feynman-artifacts/Android/NFC/demos/nfc-d4-read/)（D4）
  - [nfc-d5-foreground](feynman-artifacts/Android/NFC/demos/nfc-d5-foreground/)（D5）
  - [nfc-d6-write](feynman-artifacts/Android/NFC/demos/nfc-d6-write/)（D6）
  - [nfc-d7-hce](feynman-artifacts/Android/NFC/demos/nfc-d7-hce/)（D7）
- [NFC-001 NFC](<feynman-artifacts/Android/NFC/cards/NFC-001 NFC.md>) — **仍待审查**
  - [NFC-001.01 清单声明](<feynman-artifacts/Android/NFC/cards/NFC-001.01 清单声明.md>) — **仍待审查**
  - [NFC-001.02 三种Action](<feynman-artifacts/Android/NFC/cards/NFC-001.02 三种Action.md>) — **仍待审查**
  - [NFC-001.03 网址标签](<feynman-artifacts/Android/NFC/cards/NFC-001.03 网址标签.md>) — **仍待审查**
  - [NFC-001.04 读NDEF](<feynman-artifacts/Android/NFC/cards/NFC-001.04 读NDEF.md>) — **仍待审查**
  - [NFC-001.05 前台分发](<feynman-artifacts/Android/NFC/cards/NFC-001.05 前台分发.md>) — **仍待审查**
  - [NFC-001.06 写NDEF](<feynman-artifacts/Android/NFC/cards/NFC-001.06 写NDEF.md>) — **仍待审查**
  - [NFC-001.07 HCE对照](<feynman-artifacts/Android/NFC/cards/NFC-001.07 HCE对照.md>) — **仍待审查**



### V · View / UI / Compose

- [V-001 View的定义](<feynman-artifacts/Android/V/cards/V-001 View的定义.md>)
- [V-002 盒子模型](<feynman-artifacts/Android/V/cards/V-002 盒子模型.md>)
- [V-003 坐标系](<feynman-artifacts/Android/V/cards/V-003 坐标系.md>)
- [V-004 Widget](<feynman-artifacts/Android/V/cards/V-004 Widget.md>)
- [V-005 Jetpack Compose](<feynman-artifacts/Android/V/cards/V-005 Jetpack Compose.md>)
  - [V-005.01 Preview注解](<feynman-artifacts/Android/V/cards/V-005.01 Preview注解.md>)
  - [V-005.02 声明式与命令式对比](<feynman-artifacts/Android/V/cards/V-005.02 声明式与命令式对比.md>)
  - [V-005.04 Compose 核心 API 分类](<feynman-artifacts/Android/V/cards/V-005.04 Compose 核心 API 分类.md>)
    - [V-005.04.01 Modifier](<feynman-artifacts/Android/V/cards/V-005.04.01 Modifier.md>)



### PD · 工程与资源

- [PD-001 工程文件目录](<feynman-artifacts/Android/PD/cards/PD-001 工程文件目录.md>) — 易错已补「Open Gradle 根」；**仍待审卡**
  - [PD-001.01 res资源文件夹](<feynman-artifacts/Android/PD/cards/PD-001.01 res资源文件夹.md>)
    - [PD-001.01.01 drawable目录](<feynman-artifacts/Android/PD/cards/PD-001.01.01 drawable目录.md>)
      - [PD-001.01.01.01 状态列表的使用](<feynman-artifacts/Android/PD/cards/PD-001.01.01.01 状态列表的使用.md>)
      - [PD-001.01.01.02 View状态常量](<feynman-artifacts/Android/PD/cards/PD-001.01.01.02 View状态常量.md>)
      - [PD-001.01.01.03 形状可绘制对象](<feynman-artifacts/Android/PD/cards/PD-001.01.01.03 形状可绘制对象.md>)
    - [PD-001.01.02 values目录](<feynman-artifacts/Android/PD/cards/PD-001.01.02 values目录.md>)
      - [PD-001.01.02.01 记一次主题样式重构](<feynman-artifacts/Android/PD/cards/PD-001.01.02.01 记一次主题样式重构.md>)
  - [PD-001.02 res资源文件夹下命名规范](<feynman-artifacts/Android/PD/cards/PD-001.02 res资源文件夹下命名规范.md>)
  - [PD-001.03 AndroidManifest清单文件](<feynman-artifacts/Android/PD/cards/PD-001.03 AndroidManifest清单文件.md>)



### KT · Kotlin

- [KT-001 Kotlin](<feynman-artifacts/Android/KT/cards/KT-001 Kotlin.md>)
  - [KT-001.01 基本概念](<feynman-artifacts/Android/KT/cards/KT-001.01 基本概念.md>)
  - [KT-001.02 Flow 的使用](<feynman-artifacts/Android/KT/cards/KT-001.02 Flow 的使用.md>)



### AAP · 架构 / DP · 设计模式 / ERR · 踩坑

- [AAP-001 Android 架构模式](<feynman-artifacts/Android/_misc/cards/AAP-001 Android 架构模式.md>)
- [DP-001 设计模式](<feynman-artifacts/Android/_misc/cards/DP-001 设计模式.md>)
- [ERR-001 开发踩坑记录](<feynman-artifacts/Android/_misc/cards/ERR-001 开发踩坑记录.md>)



### 待建（原 INDEX 规划）

- 系统控件：RecyclerView / TabLayout
- 第三方库：AOP / Router

---



## AI

### AI · 应用

- [AI 学习计划 · 长期胜任路线](feynman-artifacts/AI/track/AI学习计划.md) — **仍待审查**（主线；含 GitHub 查询地址）
- [AI 练习册 · 14 天 Demo](feynman-artifacts/AI/track/AI练习册.md) — 可选，不当主课表
- [AI 面试题库](feynman-artifacts/AI/track/AI面试题库.md)
- [AI 错题库](feynman-artifacts/AI/track/AI错题库.md) — 只记你答歪过的
- Demo（命名：`ai-d{天}-主题`；与 `nfc-d*` / `bt-d*` 各算各的）
  - [ai-d0-hello](feynman-artifacts/AI/demos/ai-d0-hello/)（D0）
  - [ai-d1-loop](feynman-artifacts/AI/demos/ai-d1-loop/)（D1）
  - [ai-d2-read](feynman-artifacts/AI/demos/ai-d2-read/)（D2）
  - [ai-d3-deepseek](feynman-artifacts/AI/demos/ai-d3-deepseek/)（D3）
  - [ai-d4-tool](feynman-artifacts/AI/demos/ai-d4-tool/)（D4）
  - [ai-d5-graph](feynman-artifacts/AI/demos/ai-d5-graph/)（D5）
  - [ai-d6-keyword](feynman-artifacts/AI/demos/ai-d6-keyword/)（D6）
  - [ai-d7-chroma](feynman-artifacts/AI/demos/ai-d7-chroma/)（D7）
  - [ai-d8-ask](feynman-artifacts/AI/demos/ai-d8-ask/)（D8）
  - [ai-d9-docker](feynman-artifacts/AI/demos/ai-d9-docker/)（D9）
  - [ai-d10-avatar](feynman-artifacts/AI/demos/ai-d10-avatar/)（D10）
  - [ai-d11-android](feynman-artifacts/AI/demos/ai-d11-android/)（D11）
- [AI-001 问答](<feynman-artifacts/AI/cards/AI-001 问答.md>) — **仍待审查**
  - [AI-001.01 工具调用](<feynman-artifacts/AI/cards/AI-001.01 工具调用.md>) — **仍待审查**
  - [AI-001.02 检索](<feynman-artifacts/AI/cards/AI-001.02 检索.md>) — **仍待审查**
  - [AI-001.03 头像视频](<feynman-artifacts/AI/cards/AI-001.03 头像视频.md>) — **仍待审查**
  - [AI-001.04 Android调用](<feynman-artifacts/AI/cards/AI-001.04 Android调用.md>) — **仍待审查**
  - [AI-001.05 运行脚本](<feynman-artifacts/AI/cards/AI-001.05 运行脚本.md>) — **仍待审查**
  - [AI-001.06 列表循环](<feynman-artifacts/AI/cards/AI-001.06 列表循环.md>) — **仍待审查**
  - [AI-001.07 读文件](<feynman-artifacts/AI/cards/AI-001.07 读文件.md>) — **仍待审查**
  - [AI-001.08 模型调用](<feynman-artifacts/AI/cards/AI-001.08 模型调用.md>) — **仍待审查**
  - [AI-001.09 计算器图](<feynman-artifacts/AI/cards/AI-001.09 计算器图.md>) — **仍待审查**
  - [AI-001.10 Chroma](<feynman-artifacts/AI/cards/AI-001.10 Chroma.md>) — **仍待审查**
  - [AI-001.11 三项返回](<feynman-artifacts/AI/cards/AI-001.11 三项返回.md>) — **仍待审查**
  - [AI-001.12 容器运行](<feynman-artifacts/AI/cards/AI-001.12 容器运行.md>) — **仍待审查**


---



## Web



### R · React

- [R-001 React](<feynman-artifacts/Web/cards/R-001 React.md>)
  - [R-001.01 环境搭建](<feynman-artifacts/Web/cards/R-001.01 环境搭建.md>) — 只留「为何 Vite」；**仍待审卡**
    - [R-001.01.01 跑起 Vite React](<feynman-artifacts/Web/cards/R-001.01.01 跑起 Vite React.md>) — 过程卡，**已晋升 · 仍待审查**
  - [R-001.02 基本语法](<feynman-artifacts/Web/cards/R-001.02 基本语法.md>)
  - [R-001.03 项目使用及说明](<feynman-artifacts/Web/cards/R-001.03 项目使用及说明.md>)



### 练习场（非卡片）

- [JS 学习计划](feynman-artifacts/Web/demos/js/JS学习计划.md)

---



## Tools

- [TL-001 VS Code Git](<feynman-artifacts/Tools/cards/TL-001 VS Code Git.md>)
  - [TL-001.01 git pull 分叉速查](<feynman-artifacts/Tools/cards/TL-001.01 git pull 分叉速查.md>)
- [TL-002 macOS 安装 Homebrew](<feynman-artifacts/Tools/cards/TL-002 macOS 安装 Homebrew.md>) — 只留「为何镜像、路径分两种」；**仍待审卡**
  - [TL-002.01 镜像安装 Homebrew](<feynman-artifacts/Tools/cards/TL-002.01 镜像安装 Homebrew.md>) — 过程卡，**已晋升 · 仍待审查**
- [TL-003 修改 Hosts](<feynman-artifacts/Tools/cards/TL-003 修改 Hosts.md>) — 只留「为何不生效」；**仍待审卡**
  - [TL-003.01 写入 Hosts 并刷新 DNS](<feynman-artifacts/Tools/cards/TL-003.01 写入 Hosts 并刷新 DNS.md>) — 过程卡，**已晋升 · 仍待审查**
- [TL-004 Cursor Canvas是什么](<feynman-artifacts/Tools/cards/TL-004 Cursor Canvas是什么.md>) — **仍待审查**
  - [TL-004.01 cursor怎么打开Canvas预览](<feynman-artifacts/Tools/cards/TL-004.01 cursor怎么打开Canvas预览.md>) — **仍待审查**
- [TL-005 Anthropic提示词结构](<feynman-artifacts/Tools/cards/TL-005 Anthropic提示词结构.md>) — **仍待审查**
- [TL-006 OpenAI提示词结构](<feynman-artifacts/Tools/cards/TL-006 OpenAI提示词结构.md>) — **仍待审查**
- [TL-007 macOS 截图](<feynman-artifacts/Tools/cards/TL-007 macOS 截图.md>) — **已晋升 · 仍待审查**
- [TL-008 VS Code 跑 Python](<feynman-artifacts/Tools/cards/TL-008 VS Code 跑 Python.md>) — **仍待审查**
  - [TL-008.01 配置 VS Code Python](<feynman-artifacts/Tools/cards/TL-008.01 配置 VS Code Python.md>) — 过程卡，**仍待审查**

---



## Python

### PY · Python

- [PY 学习计划 · 1 天速通](feynman-artifacts/Python/track/PY学习计划.md) — 有 Java/Kotlin；**仍待审查**
- [PY 面试题库](feynman-artifacts/Python/track/PY面试题库.md)
- [PY 错题库](feynman-artifacts/Python/track/PY错题库.md) — 只记你答歪过的，复习优先于题库全表
- Demo（命名：`py-d{天}-主题`；与 `ai-d*` / `tl-*` 各算各的）
  - [py-d0-hello](feynman-artifacts/Python/demos/py-d0-hello/)（D0）
  - [py-d1-syntax](feynman-artifacts/Python/demos/py-d1-syntax/)（D1）
  - [py-d2-collections](feynman-artifacts/Python/demos/py-d2-collections/)（D2）
  - [py-d3-oop](feynman-artifacts/Python/demos/py-d3-oop/)（D3）
  - [py-d4-module](feynman-artifacts/Python/demos/py-d4-module/)（D4）
  - [py-d5-files](feynman-artifacts/Python/demos/py-d5-files/)（D5）
- [PY-001 Python](<feynman-artifacts/Python/cards/PY-001 Python.md>) — **仍待审查**
  - [PY-001.01 语法差异](<feynman-artifacts/Python/cards/PY-001.01 语法差异.md>) — **仍待审查**
  - [PY-001.02 集合与推导式](<feynman-artifacts/Python/cards/PY-001.02 集合与推导式.md>) — **仍待审查**
  - [PY-001.03 类与dataclass](<feynman-artifacts/Python/cards/PY-001.03 类与dataclass.md>) — **仍待审查**
  - [PY-001.04 with与异常](<feynman-artifacts/Python/cards/PY-001.04 with与异常.md>) — **仍待审查**
  - [PY-001.05 模块与venv](<feynman-artifacts/Python/cards/PY-001.05 模块与venv.md>) — **仍待审查**
  - [PY-001.06 标准库入门](<feynman-artifacts/Python/cards/PY-001.06 标准库入门.md>) — **仍待审查**

---



## memory · 未审核

- [react语法学习](.workbench/memory/react语法学习.md) → 摘抄，不整篇晋升；能默答的一句再拆进 `R-001`

## memory · 已吸收

- [归档说明](.workbench/memory/absorbed/README.md) — 14 条 ACT/FG Demo 笔记。结论已在对应概念卡；D0 的「Open Gradle 根」写进了 PD-001 易错。不再当未审核。



## skills

- 直接使用 [feynman-mode](.workbench/skills/feynman-mode/SKILL.md)
- 造技能：[feynman-forge](.workbench/skills/feynman-forge/SKILL.md)
- 费曼叶子：[feynman-select](.workbench/skills/feynman-select/SKILL.md) / [feynman-audit](.workbench/skills/feynman-audit/SKILL.md) / [feynman-source](.workbench/skills/feynman-source/SKILL.md) / [feynman-compress](.workbench/skills/feynman-compress/SKILL.md) / [feynman-card](.workbench/skills/feynman-card/SKILL.md) / [feynman-recall](.workbench/skills/feynman-recall/SKILL.md) / [feynman-layout](.workbench/skills/feynman-layout/SKILL.md) / [feynman-workbench](.workbench/skills/feynman-workbench/SKILL.md)
- 库务叶子：[lookup](.workbench/skills/lookup/SKILL.md) / [draft](.workbench/skills/draft/SKILL.md) / [commit](.workbench/skills/commit/SKILL.md) / [review](.workbench/skills/review/SKILL.md) / [practice](.workbench/skills/practice/SKILL.md)
- [每日新闻简报](.workbench/skills/daily-briefing/SKILL.md)
- [改界面](.workbench/skills/impeccable/SKILL.md) — 技能文件当前不在磁盘上

