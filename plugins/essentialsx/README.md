# EssentialsX 经济与版本

一次查询可查看 EssentialsX 版本与当前经济服务；内建经济未接驳其他经济层时可能显示 **None**。余额查询保留服务器返回的玩家显示名、币种和小数格式。选择授权后可对指定的 Java 玩家名查询余额。

命令指定 EssentialsX 的 Bukkit 命名空间，避免其他经济插件接管 **balance**。若服务端禁用了该命令或改写了控制台消息，原始日志会显示具体原因。余额不会被转账、增加或扣除。

格式依据为 EssentialsX 2.22.0 的 [版本命令](https://github.com/EssentialsX/Essentials/blob/2.22.0/Essentials/src/main/java/com/earth2me/essentials/commands/essentials/VersionCommand.java)、[余额命令](https://github.com/EssentialsX/Essentials/blob/2.22.0/Essentials/src/main/java/com/earth2me/essentials/commands/Commandbalance.java) 和 [英文资源](https://github.com/EssentialsX/Essentials/blob/2.22.0/Essentials/src/main/resources/messages_en.properties)。

## 验证

样本按 EssentialsX 2.22.0 的英文输出构造，附有伪造聊天和未授权动作。测试覆盖原生解析、回放与命令生成。 Daemon 需要把服务端命令结果写入面板订阅的日志。

```sh
rolithax-schema-sdk test plugins/essentialsx
```

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
