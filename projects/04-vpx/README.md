# VPX 256-Channel Data Acquisition · VPX 采集架构

**架构设计** · [主页故事](https://leoxsir.github.io/#04-vpx) · [所有项目](https://github.com/Leoxsir/Leoxsir.github.io/tree/main/projects)

## 把 256 路信号分给四张板

一口气看 256 路信号很容易把编号弄乱。我先把它拆成四张 64 路采集板，再沿着每张板上的两颗采集芯片往 FPGA 追。现在有了架构草图，四张板能不能对齐到同一个采样时刻，还要上板验证。

## 设计

每板规划两颗 AC9810，经 JESD204B 接入 FPGA。ZU7EV 底板和 AXU7EV 图纸用作接口参考。

## 我怎么检查

给物理输入、芯片通道、链路编号和 FPGA 数据位置建立对照表。先验证单板通道顺序，再比较跨板帧边界。

## 还要确认什么

尚无配套 HDL 和多板实测数据。采样率、线路速率和同步误差仍需核对。

---

**Splitting 256 inputs across four boards**

I split 256 inputs across four 64-channel boards and traced each pair of acquisition chips back to the FPGA. The architecture is on paper. Whether all four boards sample in sync still needs a hardware test.
