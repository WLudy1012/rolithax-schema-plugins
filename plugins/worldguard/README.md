# WorldGuard 区域查询

选择目标实例后，输入世界的实际名称与 WorldGuard 区域 ID。输入框接受常见的单段 ASCII 名称，例如 **world_nether** 和 **spawn-safe**。控制台查询始终需要显式指定世界和区域。

「查询 WorldGuard 版本」执行只读的 **wg version**；区域查询动作执行 **region info -u -w 世界 区域**，保留 UUID 输出以避免解析玩家名称。面板展示控制台最近出现的区域详情，标志来自区域自身配置。若需要判断某坐标的实际规则，还要考虑重叠区域、父区域与优先级。

格式依据为 WorldGuard 7.0.14 的 [区域命令](https://github.com/EngineHub/WorldGuard/blob/7.0.14/worldguard-core/src/main/java/com/sk89q/worldguard/commands/region/RegionCommands.java) 和 [区域详情](https://github.com/EngineHub/WorldGuard/blob/7.0.14/worldguard-core/src/main/java/com/sk89q/worldguard/commands/region/RegionPrintoutBuilder.java)。

## 验证

样本按 WorldGuard 7.0.14 的英文输出构造，附有伪造聊天和未授权动作。测试覆盖原生解析、回放与命令生成。 Daemon 需要把服务端命令结果写入面板订阅的日志。

```sh
rolithax-schema-sdk test plugins/worldguard
```

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
