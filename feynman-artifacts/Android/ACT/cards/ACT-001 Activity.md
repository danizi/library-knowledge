---
tags: [Android, ACT, Activity]
---

# Activity

Activity 是必须在清单里登记的系统窗口。View 绘制内容。Fragment 是窗口里的隔断。

掌握目标：能讲清：系统根据什么识别一个 Activity。

关联卡：
- [PD-001.03 AndroidManifest清单文件](<../../PD/cards/PD-001.03 AndroidManifest清单文件.md>) — 登记与 `exported`
- [V-001 View的定义](<../../V/cards/V-001 View的定义.md>) — 窗里谁在画
- [FG-001 Fragment](<../../FG/cards/FG-001 Fragment.md>) — 窗里的隔断，不是另一栋楼
- [FG-001.05 Fragment与Activity关联](<../../FG/cards/FG-001.05 Fragment与Activity关联.md>) — 宿主管理窗口。单 Activity 的原因见 A9
- [AAP-001 Android 架构模式](<../../_misc/cards/AAP-001 Android 架构模式.md>) — Activity 属于界面层，要瘦
- [ACT-001.01 Activity生命周期](<./ACT-001.01 Activity生命周期.md>) — 这扇窗怎么活
- [ACT-001.02 Intent与传参](<./ACT-001.02 Intent与传参.md>) — 窗口之间怎么送信
- [ACT-001.03 配置变更与状态](<./ACT-001.03 配置变更与状态.md>) — 旋转谁死谁活；杀进程怎么办
- [ACT-001.04 启动模式与任务栈](<./ACT-001.04 启动模式与任务栈.md>) — 信送到哪一个实例
