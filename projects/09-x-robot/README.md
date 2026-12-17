# X-Robot Head Board · X-Robot 头部主板

**多版设计复核** · [主页故事](https://leoxsir.github.io/#09-x-robot) · [所有项目](https://github.com/Leoxsir/Leoxsir.github.io/tree/main/projects)

## 给机器人的眼睛和耳朵做一块板

摄像头、麦克风、屏幕和姿态传感器都要挤进机器人头部。翻旧测量记录时，我发现几版板子的供电方案变过。现在我先把每条记录对应到具体板次，再逐项检查相机和音频。

## 设计

以 ESP32-S31 为中心，核对摄像头、音频、LCD、IMU 与存储的连接。六层板布局规则、原理图与物料表需要按版本配套。

## 我怎么检查

先用充电与电源路径辨认板次，再按电源域、时钟、摄像头、音频的顺序记录检查结果。早期板卡的读数不能直接用于新板。

## 还要确认什么

待确认末版 PCB 对应的整机固件和实测记录。

---

**A board for a robot’s eyes and ears**

Fitting the camera, microphones, display and motion sensor into one head took several board revisions. The power design changed along the way, so I match measurements to their board revision before looking at camera and audio behavior.
