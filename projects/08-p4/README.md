# ESP32-P4 Ethernet and CAN · ESP32-P4 双网口与 CAN

**首板调试** · [主页故事](https://leoxsir.github.io/#08-p4) · [所有项目](https://github.com/Leoxsir/Leoxsir.github.io/tree/main/projects)

## 两个网口都亮了，数据去哪了？

电脑上两个网口都显示 100M，可这只说明外面的线连通了。我还得沿着 ESP32-P4 和交换芯片之间的 RMII 接口，确认数据有没有真正送进去。板子偶尔还会复位，我把这个问题单独拿出来测。

## 设计

ESP32-P4 通过 RMII 连接 KSZ8863。板上还包括 C6、CAN 和存储接口。工厂测试与专项诊断分别记录。

## 我怎么检查

区分外部网口协商与 CPU 端口收发。把发送使能、时钟和收发数据的观察结果与日志时间对应。另用独立工程记录看门狗和复位现象。

## 代码摘录

[reset_reason.h](reset_reason.h)

从 ESP32-P4 看门狗测试工程的 main.c 提取复位原因映射，供 ESP-IDF 5.5.5 工程使用。包含头文件后调用 `reset_name(esp_reset_reason())`。它只解释芯片记录的原因，不能单独确认外部看门狗动作。

## 还要确认什么

两个外部端口已显示 100M。CPU 发包路径与间歇性复位仍在排查，尚无统一结论。

---

**Both Ethernet links are up. Where are the packets?**

Both Ethernet ports showed 100 Mbps on the PC. That left a different question open. Did frames from the ESP32-P4 reach the switch over RMII? I split the intermittent resets into a separate watchdog test.
