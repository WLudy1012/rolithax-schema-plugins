# WorldEdit 版本与蓝图格式

点击查询可查看插件版本，以及三个常见蓝图格式在当前实例注册的别名。蓝图加载错误只有进入所订阅的日志时才会显示。

两个动作分别执行 **worldedit version** 和 **schematic formats**。面板无需玩家站位，也没有粘贴、保存、删除蓝图或修改世界的按钮。

格式依据是 WorldEdit 7.3.19 的 [版本命令](https://github.com/EngineHub/WorldEdit/blob/7.3.19/worldedit-core/src/main/java/com/sk89q/worldedit/command/WorldEditCommands.java)、[蓝图命令](https://github.com/EngineHub/WorldEdit/blob/7.3.19/worldedit-core/src/main/java/com/sk89q/worldedit/command/SchematicCommands.java) 和 [英文资源](https://github.com/EngineHub/WorldEdit/blob/7.3.19/worldedit-core/src/main/resources/lang/strings.json)。构建后缀会随版本行一并展示。新版或其他实现额外注册的格式可在原始日志查看。

## 验证

样本按 WorldEdit 7.3.19 的英文输出构造，附有伪造聊天和未授权动作。测试覆盖原生解析、回放与命令生成。 Daemon 需要把服务端命令结果写入面板订阅的日志。

```sh
rolithax-schema-sdk test plugins/worldedit
```

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
