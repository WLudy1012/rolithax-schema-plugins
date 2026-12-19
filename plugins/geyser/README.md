# Geyser 基岩版接入

查看 Geyser 监听状态、Java 与基岩版兼容版本，查询当前会话。

选择运行 Geyser 的实例。支持 Spigot 插件前缀、Velocity 控制台的 geyser 标记和已规范化的无标记消息。会话人数来自命令回复，启动失败后仍可对照最近一次监听地址。

## 可用的命令

- `geyser list`，查询基岩版会话。
- `geyser version`，查询版本及更新。

点击查询前需为目标实例授予对应命令。面板显示最近一条匹配的输出，状态来自日志。样本使用英文，正向、空结果和聊天干扰场景由原生解析器回放。

## 上游依据

- [英文控制台资源](https://github.com/GeyserMC/languages/blob/master/texts/en_US.properties)
- [查询命令和权限](https://github.com/GeyserMC/GeyserWebsite/blob/master/wiki/geyser/commands.md)
- [会话统计命令实现](https://github.com/GeyserMC/Geyser/blob/master/core/src/main/java/org/geysermc/geyser/command/defaults/ListCommand.java)

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
