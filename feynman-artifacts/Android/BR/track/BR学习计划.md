# Broadcast 学习计划 · 6 天稳妥

目标：**6 天内**把 BroadcastReceiver 高频点走完。每天约 **3 h**，到点停。  
原则：Demo 不过不写卡；卡写完必须 **15 分钟默答**。

日程用 **D0–D5**。题库用 **BR1–BR10**（避免和 ACT「B 档加分」撞号）。卡片用 **BR-001.xx**。  
切线：「教我 SVC D1」/「教我 CP D1」/「教我 ACT D2」/「教我 FG D3」。

配套：[BR面试题库](BR面试题库.md) · [BR错题库](BR错题库.md)  
Demo 目录：`feynman-artifacts/Android/BR/demos/`  
命名：`br-d{日程天}-{主题}`（如 `br-d2-dynamic`）。

## 学习重点

必学：动态注册和注销成对出现（D1）、清单里的接收器在新系统上默认收不到大部分隐式广播（D4 的系统广播边界）、权限和导出（D2）。

知道即可：一个接收器挂多个 filter，或拆成多个接收器。能选一种说清即可。

不必深挖：`LocalBroadcastManager`。高票教程还在用，官方现在的替代是应用内的其他回调，不要把它当成新代码的默认写法。开机自启连着 Service，放在和 SVC 的交界知道即可。

## 读过的材料

- https://developer.android.com/develop/background-work/background-tasks/broadcasts

## 常见坑

| 票 | 现象 | 链接 |
|----|------|------|
| 481 | 应用内广播找 LocalBroadcastManager | [8802157](https://stackoverflow.com/questions/8802157/how-to-use-localbroadcastmanager) |
| 344 | 开机广播里拉起 Service | [2784441](https://stackoverflow.com/questions/2784441/trying-to-start-a-service-on-boot-on-android) |
| 319 | 在 Service 里拿 Context | [6446221](https://stackoverflow.com/questions/6446221/get-context-in-a-service) |
| 293 | 不知道接收器现在有没有注册 | [2682043](https://stackoverflow.com/questions/2682043/how-to-check-if-receiver-is-registered-in-android) |
| 276 | 用广播监听网络开关 | [15698790](https://stackoverflow.com/questions/15698790/broadcast-receiver-for-checking-internet-connection-in-android-app) |
| 269 | 手机开机时把自己拉起来 | [6391902](https://stackoverflow.com/questions/6391902/how-do-i-start-my-app-when-the-phone-starts-on-android) |
| 167 | 代码里动态注册接收器 | [4805269](https://stackoverflow.com/questions/4805269/programmatically-register-a-broadcast-receiver) |
| 142 | 一个接收器要不要挂多个 filter | [9128103](https://stackoverflow.com/questions/9128103/broadcastreceiver-with-multiple-filters-or-multiple-broadcastreceivers) |

---

## 6 天总览

| 天 | 主题 | 产出 | 面试覆盖 |
|----|------|------|----------|
| D0 | 空工程 | `br-d0-hello` | — |
| D1 | 是什么 / Manifest 静态注册限制 | `BR-001` + br-d1 | BR1 BR2 |
| D2 | 动态注册 + 生命周期配对 | `BR-001.01` + br-d2 | BR3 BR4 |
| D3 | 有序广播 / 权限 / exported | `BR-001.02` + br-d3 | BR5 BR6 |
| D4 | 本地 vs 系统；替代方案 | `BR-001.03` + br-d4 | BR7 BR8 |
| D5 | 冲刺 + 错题 | 默答 BR1–BR8 | 全真 |

---

## 知识点总表

| 知识点 | 卡 | 天 | 状态 |
|--------|----|----|------|
| 是什么、Manifest 静态限制 | `BR-001` | D1 | **待建** |
| 动态注册与解绑 | `BR-001.01` | D2 | **待建** |
| 有序 / 权限 / exported | `BR-001.02` | D3 | **待建** |
| 本地广播与替代 | `BR-001.03` | D4 | **待建** |

---

## 每日日程

### D0 · 工程能跑（2 h）

| 时段 | 时长 | 任务 | 完成标准 |
|------|------|------|----------|
| 0:00–1:00 | 60 min | Demo `br-d0-hello/` | Run OK |
| 1:00–2:00 | 60 min | 扫 Manifest receiver 位 | 知道要登记/动态 |

**D0 验收**：`[ ]` Run OK

### D1 · 是什么 + 静态限制（3 h）

| 时段 | 时长 | 任务 | 完成标准 |
|------|------|------|----------|
| 0:00–0:25 | 25 min | 广播是系统/应用事件总线直觉 | |
| 0:25–1:35 | 70 min | Demo `br-d1-manifest/`：能发的隐式/显式对照 | 知道静态大多被限 |
| 1:35–2:05 | 30 min | 写 `BR-001 \| BroadcastReceiver.md` | |
| 2:05–2:25 | 20 min | 默答 BR1 BR2 | |
| 2:25–3:00 | 35 min | 审 demo | |

**D1 验收**：`[ ]` Demo `[ ]` 卡 `[ ]` 默答

### D2 · 动态注册（3 h）

| 时段 | 时长 | 任务 | 完成标准 |
|------|------|------|----------|
| 0:00–0:20 | 20 min | register / unregister 配对 | 防泄漏 |
| 0:20–1:30 | 70 min | Demo `br-d2-dynamic/`：Activity 内注册，销毁解绑 | |
| 1:30–2:00 | 30 min | 写 `BR-001.01 \| 动态注册.md` | |
| 2:00–2:20 | 20 min | 默答 BR3 BR4 | |
| 2:20–3:00 | 40 min | 审 demo | |

**D2 验收**：`[ ]` Demo `[ ]` 卡 `[ ]` 默答

### D3 · 有序 / 权限 / exported（3 h）

| 时段 | 时长 | 任务 | 完成标准 |
|------|------|------|----------|
| 0:00–0:25 | 25 min | 有序可中断；权限与导出 | |
| 0:25–1:35 | 70 min | Demo `br-d3-ordered-permission/` | |
| 1:35–2:05 | 30 min | 写 `BR-001.02 \| 有序与权限.md` | |
| 2:05–2:25 | 20 min | 默答 BR5 BR6 | |
| 2:25–3:00 | 35 min | 审 demo | |

**D3 验收**：`[ ]` Demo `[ ]` 卡 `[ ]` 默答

### D4 · 本地与替代（3 h）

| 时段 | 时长 | 任务 | 完成标准 |
|------|------|------|----------|
| 0:00–0:25 | 25 min | 进程内为何少用全局广播；Flow / EventBus 边界 | |
| 0:25–1:35 | 70 min | Demo `br-d4-local-vs-system/` | |
| 1:35–2:05 | 30 min | 写 `BR-001.03 \| 本地广播与替代.md` | |
| 2:05–2:25 | 20 min | 默答 BR7 BR8 | |
| 2:25–3:00 | 35 min | 审 demo | |

**D4 验收**：`[ ]` Demo `[ ]` 卡 `[ ]` 默答

### D5 · 冲刺（3 h）

BR1–BR8 全真；卡壳进错题库。选做 BR9–BR10。

**D5 验收**：`[ ]` ≥6/8 `[ ]` 错题库无未订正开口题

---

## 硬规则

1. 到点停。  
2. 卡 ≤30 min。  
3. 每天默答 ≥15 min。  
4. 不深挖：所有系统 Action 背名单。  
5. Studio 打开 `br-d*` 工程根。

---

## 和我怎么配合

| 你说 | 何时 |
|------|------|
| 「教我 BR D2」 | 输入 |
| 「帮我做」 / 「审 demo」 / 「输出 BR-001.01」 / 「默答 BR3」 / 「记错题」 | 闭环 |
| 「教我 SVC D1」等 | 切线 |

**现在进行到**：BR 线已建骨架，**等 SVC 开完或你点名**「教我 BR D0」。
