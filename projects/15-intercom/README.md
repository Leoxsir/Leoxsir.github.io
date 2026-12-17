# Android Tri-Mode Intercom · 安卓三模对讲终端

**方案与电路设计** · [主页故事](https://leoxsir.github.io/#15-intercom) · [所有项目](https://github.com/Leoxsir/Leoxsir.github.io/tree/main/projects)

## 把对讲机和耳机仓放在一起

在这款手持终端里，屏幕、前摄、对讲模块和耳机仓要共用有限的空间和电源。我比较了两款安卓模块，把界面和公网对讲留给安卓端，再单独梳理外设控制。现在画到了六页电路，实机通话还得等样机。

## 设计

方案选用 SC200E、CH32V203 和 DMR818S，外围包括 5 英寸屏、前摄、TWS 充电仓和主备电源。

## 我怎么检查

把六页电路中的位号与物料表、连接表对齐。分开核对 Android 侧的界面与公网对讲、辅助控制器的外设接口和对讲模块协议。

## 还要确认什么

模块版本、射频、主备电源切换与整机通话尚待样机验证。

---

**A walkie-talkie with an earbud case**

A screen, front camera, radio and earbud case share a handheld enclosure and power supply. I compared two Android modules, kept the UI and push-to-talk over cellular on Android, and mapped out peripheral control separately. The six-sheet design still awaits a prototype call test.
