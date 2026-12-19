# CoreProtect 方块审计

输入玩家名后，点击查询方块记录。**co lookup u: 玩家 t:15m a:block** 只读审计数据库，范围为单个玩家、当前实例的各个世界和最近 15 分钟。面板显示最近匹配的 16 行放置或破坏记录，完整回显和坐标仍在原始控制台。面板不执行回滚、恢复、清理或许可状态查询。

动作与查询回显依据为 CoreProtect 24.0 的 [命令文档](https://github.com/PlayPro/CoreProtect/blob/v24.0/docs/commands.md) 和 [查询实现](https://github.com/PlayPro/CoreProtect/blob/v24.0/src/main/java/net/coreprotect/command/lookup/StandardLookupThread.java)。

## 验证

样本按 CoreProtect 24.0 的英文输出构造，附有伪造聊天和未授权动作。测试覆盖原生解析、回放与命令生成。 Daemon 需要把服务端命令结果写入面板订阅的日志。

```sh
rolithax-schema-sdk test plugins/coreprotect
```

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
