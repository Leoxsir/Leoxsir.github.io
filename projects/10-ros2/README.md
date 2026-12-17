# 灵泽前台机器人 ROS 2 接口

**接口文档** · [主页故事](https://leoxsir.github.io/#10-ros2) · [所有项目](../)

## 前台机器人要怎么接进别人的系统？

做灵泽的二次开发文档时，我换了个角度看机器人。假如我只想知道它现在在做什么，该订阅哪个话题？想让它做件事，又该调用哪个服务？我按这些问题整理了节点和接口。

## 设计

RDK S100、TogetheROS.Bot 和 ROS 2 Humble 构成运行环境。Python 节点采用 Python 3.10。

## 我怎么检查

按功能域区分节点的输入和输出。持续状态对应订阅关系，请求与响应对应服务调用。对接时还要核对消息类型、方向和失败返回。

## 还要确认什么

本次整理覆盖接口边界，不包含部署镜像和整机联调报告。

---

**How does another app talk to a reception robot?**

I wrote the Lingze integration notes around two questions. Which topic tells me what the robot is doing? Which service do I call to request an action? That became a guide to the nodes and their responsibilities.
