# Automotive T-Box · 车载 T-BOX

**台架联调** · [主页故事](https://leoxsir.github.io/#12-tbox) · [所有项目](https://github.com/Leoxsir/Leoxsir.github.io/tree/main/projects)

## 拔掉存储卡，车上的盒子还能工作吗？

调试车载 T-BOX 时，存储卡有时初始化失败。我把本地存储和数据上报分开处理，目标是让盒子在没插卡时也能继续从车上读 CAN 数据，通过 4G 发回来。

## 设计

CH32V203 负责 CAN 采集，Air8000A 和 LuatOS 负责蜂窝链路。另有一套 S32K344 与 FS26 的前装记录仪方案，两套设计分开管理。

## 我怎么检查

把采集、存储和上报分开统计。无卡、存储挂载失败和网络中断时，分别核对采集计数、上报记录与本地写入状态。

## 代码摘录

[crc.lua](crc.lua)

从 Air8000A 的 util.lua 独立出 CRC-8 与 CRC-32 函数。使用 64 位整数的 Lua 5.3+ 可在本目录运行 `lua test_crc.lua` 验证标准样例与分片累积。代码不连接设备。

## 还要确认什么

已有台架诊断记录。最终板次和长时间报文完整性仍待统一核验。

---

**What if the memory card is missing?**

While debugging a vehicle T-BOX, I ran into memory cards that sometimes failed to initialize. I separated local storage from reporting so the box can keep reading CAN data and sending it over 4G even with no card installed.
