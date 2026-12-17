# ESP32-S3 Resistance Meter · 六路电阻采集

**已打板焊接，待校准** · [主页故事](https://leoxsir.github.io/#03-resistance) · [所有项目](https://github.com/Leoxsir/Leoxsir.github.io/tree/main/projects)

## 六路电阻，怎么让它们读得一样准？

这块板最初想做八路，后来我把它精简成六路，也拿掉了 IMU 和存储卡。板子已经焊好，接下来我想拿同一颗标准电阻轮流接六个通道，看它们各自偏了多少。

## 设计

ESP32-S3 的 ADC1 负责 CH1 到 CH6，激励和采集分开。四层板通过 USB-C 提供充电和下载接口。

## 我怎么检查

保留每路的原始码、空载值、标准阻值及换算结果。用同一颗标准电阻轮换通道，才能区分通道偏差和样品差异。

## 还要确认什么

核对软排线与连接器实配情况，补齐六路误差表。

---

**Can six channels agree on one resistor?**

I trimmed an eight-channel design down to six inputs and left off the IMU and SD card. The board is assembled. Next I want to move one reference resistor across all six inputs and compare the readings.
