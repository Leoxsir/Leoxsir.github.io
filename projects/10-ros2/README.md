# Robot Head ROS 2 · 机器人头 ROS 2

**接口文档** · [主页故事](https://leoxsir.github.io/#10-ros2) · [所有项目](https://github.com/Leoxsir/Leoxsir.github.io/tree/main/projects)

## 怎么让应用和机器人头说上话？

整理机器人头的 ROS 2 接口时，我先从应用开发者的角度想了两个问题。假如我只想知道它现在在做什么，该订阅哪个话题？想让它做件事，又该调用哪个服务？我按这些问题整理了节点和接口。

## 设计

RDK S100、TogetheROS.Bot 和 ROS 2 Humble 构成运行环境。Python 节点采用 Python 3.10。

## 我怎么检查

按功能域区分节点的输入和输出。持续状态对应订阅关系，请求与响应对应服务调用。对接时还要核对消息类型、方向和失败返回。

## 还要确认什么

本次整理覆盖接口边界，不包含部署镜像和整机联调报告。

---

**How does an app talk to a robotic head?**

I organized the robot head’s ROS 2 integration guide around two questions. Which topic tells me what the robot is doing? Which service do I call to request an action? That became a guide to the nodes and their responsibilities.
