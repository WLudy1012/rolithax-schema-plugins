# WorldEdit 版本与蓝图格式

点击查询可查看插件版本，以及三个常见蓝图格式在当前实例注册的别名。蓝图加载错误只有进入所订阅的日志时才会显示。

两个动作分别执行 **worldedit version** 和 **schematic formats**。面板无需玩家站位，也没有粘贴、保存、删除蓝图或修改世界的按钮。

格式依据是 WorldEdit 7.3.19 的 [版本命令](https://github.com/EngineHub/WorldEdit/blob/7.3.19/worldedit-core/src/main/java/com/sk89q/worldedit/command/WorldEditCommands.java)、[蓝图命令](https://github.com/EngineHub/WorldEdit/blob/7.3.19/worldedit-core/src/main/java/com/sk89q/worldedit/command/SchematicCommands.java) 和 [英文资源](https://github.com/EngineHub/WorldEdit/blob/7.3.19/worldedit-core/src/main/resources/lang/strings.json)。构建后缀会随版本行一并展示。新版或其他实现额外注册的格式可在原始日志查看。

## 验证

样本按 WorldEdit 7.3.19 的英文输出构造，附有伪造聊天和未授权动作。测试覆盖原生解析、回放与命令生成。 Daemon 需要把服务端命令结果写入面板订阅的日志。

```sh
rolithax-schema-sdk test plugins/worldedit
```
