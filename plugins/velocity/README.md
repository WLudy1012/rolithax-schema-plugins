# Velocity 代理概览

查看代理启动、监听地址、后端连接事件和在线总人数。

选择运行 Velocity 的代理实例。可读取规范化控制台消息，更新后的 Schema 引擎还识别默认终端格式 `[HH:mm:ss INFO]: …`。后端 Paper 实例的控制台不会返回代理人数。

## 可用的命令

- `glist`，查询代理在线人数。

点击查询前需为目标实例授予对应命令。面板显示最近一条匹配的输出，状态来自日志。样本使用英文，正向、空结果和聊天干扰场景由原生解析器回放。

## 上游依据

- [启动与退出](https://github.com/PaperMC/Velocity/blob/dev/3.0.0/proxy/src/main/java/com/velocitypowered/proxy/VelocityServer.java)
- [监听日志](https://github.com/PaperMC/Velocity/blob/dev/3.0.0/proxy/src/main/java/com/velocitypowered/proxy/network/ConnectionManager.java)
- [后端连接标记](https://github.com/PaperMC/Velocity/blob/dev/3.0.0/proxy/src/main/java/com/velocitypowered/proxy/connection/backend/VelocityServerConnection.java)
- [在线人数查询](https://github.com/PaperMC/Velocity/blob/dev/3.0.0/proxy/src/main/java/com/velocitypowered/proxy/command/builtin/GlistCommand.java)
- [英文资源](https://github.com/PaperMC/Velocity/blob/dev/3.0.0/proxy/src/main/resources/com/velocitypowered/proxy/l10n/messages.properties)
- [终端布局](https://github.com/PaperMC/Velocity/blob/dev/3.0.0/proxy/src/main/resources/log4j2.xml)

## 启动过程与故障导航

面板顶部“启动过程”由代理日志驱动：显示生命周期、启动进度、启动阶段、启动里程碑、故障建议。进度是阶段检查点的近似值，未收到相应日志时保持等待；故障建议只是只读排查提示，不会自动修改配置或发送命令。
