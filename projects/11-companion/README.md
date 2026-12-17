# ESP32 Companion Robot · ESP32 陪伴机器人

**双端工程** · [主页故事](https://leoxsir.github.io/#11-companion) · [所有项目](https://github.com/Leoxsir/Leoxsir.github.io/tree/main/projects)

## 喊一声之后，机器人在忙什么？

听见唤醒词只是第一步。ESP32 负责在本地听声音、收发音频，服务端接手后面的会话。调试时，我把两端的记录放在一起看，先分清是没听见、没传过去，还是回答还没播出来。

## 设计

PlatformIO 工程中的 AfeSrService 管理本地唤醒，AudioService 管理音频。服务端把会话 API、资源和外部集成分开。

## 我怎么检查

对照一次会话中的唤醒、首段音频上行、服务端响应和设备播放四个时间点。跨设备比较前先确认时间基准。

## 代码摘录

[pcm_gain.hpp](pcm_gain.hpp)

从 AudioService.cpp 提取 16 位 PCM 增益处理，改为逐样本复制以支持未对齐缓冲区，并处理溢出。输入为本机字节序，尾部单个字节保留。用 C++11 或更新版本编译，调用 `scalePcm16InPlace(data, bytes, gain)`。

## 还要确认什么

唤醒率、端到端延迟以及断网恢复均需复测。

---

**What happens after the wake word?**

Detecting a wake word is just the start. The ESP32 handles local listening and audio while the server manages the conversation. Comparing the two sides helps separate a missed wake word from a delayed upload or late playback.
