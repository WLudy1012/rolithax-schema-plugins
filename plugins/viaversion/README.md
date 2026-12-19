# ViaVersion 协议检查

显示检测到的游戏协议与最近的在线客户端版本分组。

在安装 ViaVersion 的 Paper 或 Spigot 实例使用。版本分组是查询日志中的最近记录，重复查询可能出现重复项。查询的每行包含版本、人数和玩家名。收到空列表时清空分组。

## 可用的命令

- `viaversion list`，查询客户端版本分组。

点击查询前需为目标实例授予对应命令。面板显示最近一条匹配的输出，状态来自日志。样本使用英文，正向、空结果和聊天干扰场景由原生解析器回放。

## 上游依据

- [服务器协议探测](https://github.com/ViaVersion/ViaVersion/blob/master/common/src/main/java/com/viaversion/viaversion/ViaManagerImpl.java)
- [映射加载完成日志](https://github.com/ViaVersion/ViaVersion/blob/master/common/src/main/java/com/viaversion/viaversion/protocol/ProtocolManagerImpl.java)
- [客户端分组格式](https://github.com/ViaVersion/ViaVersion/blob/master/common/src/main/java/com/viaversion/viaversion/commands/defaultsubs/ListSubCmd.java)
- [命令与安装](https://github.com/ViaVersion/ViaVersion/wiki/Installation)

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
