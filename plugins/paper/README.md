# Paper 运行概览

从启动、停止、玩家进出和 list 命令响应展示运行概况，唯一命令为 `list`。Schema 2、YAML 引擎。

本面板使用 Paper/Spigot 常见英文 Minecraft 日志格式。fixtures 是人工构造的 1.21.1 示例，不代表所有版本已经真服测试。定制日志前缀、翻译后的 list 输出或代理服可能需要新规则。进出列表是最近事件，在线名单只取最近一次 list 响应；不会根据缺失的日志推测当前在线数。

```sh
rolithax-schema-sdk check .
rolithax-schema-sdk replay . fixtures/logs.txt fixtures/expected.json
```

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
