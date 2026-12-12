# spark 负载诊断

通过实例控制台运行只读的 `spark tps`，分别显示服务端进程和整机 CPU。TPS 与 MSPT 结果保留在近期输出中，便于核对具体采样窗口。为当前实例授予查询权限后，点击面板按钮即可发送命令。

以 spark 1.10 的服务端命令实现为基线，样本使用 Paper、Spigot 的英文控制台格式。回放覆盖 CPU 分项、TPS 与 MSPT 回显和聊天干扰。服务端缺少 tick 耗时统计时，报告可能只有部分指标。使用 RCON 或自定义日志格式前，先检查 Daemon 能否收到命令回显。

- [spark 命令指南](https://spark.lucko.me/docs/Command-Usage)
- [TPS 与 MSPT](https://spark.lucko.me/docs/guides/TPS-and-MSPT)
- [英文输出实现](https://github.com/lucko/spark/blob/593fdae560f7bf2e380f2705f7927a6b8326a239/spark-common/src/main/java/me/lucko/spark/common/command/modules/HealthModule.java)
