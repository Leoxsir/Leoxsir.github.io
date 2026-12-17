# LoRa Gateway · LoRa 网关

**硬件审查** · [主页故事](https://leoxsir.github.io/#14-lora) · [所有项目](https://github.com/Leoxsir/Leoxsir.github.io/tree/main/projects)

## 给 LoRa 网关上 110 个器件找出处

对照 LoRa 网关的原理图和 PCB 时，我发现有 110 个器件在现有图纸里找不到对应的来源分组。它们未必放错了，也可能只是缺了几页图。先把这两种情况分清楚，才知道哪里真的要改。

## 设计

按 i.MX6UL 系列主控、SX1302 与 SX1250 接收部分、SX1262、蜂窝通信、以太网和 RTC 划分审查区域。

## 我怎么检查

用位号串起原理图、PCB、封装与元件表。对缺少来源分组的 110 个器件单独登记，区分缺页、版本不一致与真实设计差异。

## 还要确认什么

补齐同版图页后再复核。此次审查不包含 Linux 镜像或网关转发性能。

---

**Tracing 110 parts back to the schematic**

While comparing a LoRa gateway PCB against its schematic, I found 110 components whose source groups were missing from the available sheets. Before moving any parts, I need to know whether the problem is in the board or the drawing set.
