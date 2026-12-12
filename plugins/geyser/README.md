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
