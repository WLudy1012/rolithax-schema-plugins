# Plan 玩家分析状态

查看 Plan 启用情况、数据库工作状态与事务队列，确认 Web 服务是否已监听。

授权后可发送只读的 plan info，用于确认数据库状态和事务队列。Web 端口来自启动日志，面板不显示日志里的站点地址。Web 服务日志晚于断线或缺失时，面板仍按已接收的输出显示；从代理统一供页时，可在代理上检查实际地址。

## 样本范围

平台为 Plan for Bukkit，样本基线为 5.9-SNAPSHOT。使用对应源码的默认英文格式合成日志并回放，含聊天反例。面板显示最近匹配的日志数据。其他版本、翻译和自定义格式需要各自样本。

默认夹具使用去除 Minecraft 颜色码的日志。新版引擎还会回放 `samples/raw-console.log` 中保留颜色码的原始输出。

## 上游依据

- [Plan 英文启动日志](https://github.com/plan-player-analytics/Plan/blob/a6a76f9f5864901b21bdebeb7622cec71fbcae37/Plan/common/src/main/java/com/djrapitops/plan/settings/locale/lang/PluginLang.java)
- [Plan 信息查询回显](https://github.com/plan-player-analytics/Plan/blob/a6a76f9f5864901b21bdebeb7622cec71fbcae37/Plan/common/src/main/java/com/djrapitops/plan/commands/subcommands/PluginStatusCommands.java)
- [Plan 默认英文查询字段](https://github.com/plan-player-analytics/Plan/blob/a6a76f9f5864901b21bdebeb7622cec71fbcae37/Plan/common/src/main/java/com/djrapitops/plan/settings/locale/lang/CommandLang.java)

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
