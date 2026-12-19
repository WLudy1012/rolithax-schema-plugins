# spark 负载诊断

通过实例控制台运行只读的 `spark tps`，分别显示服务端进程和整机 CPU。TPS 与 MSPT 结果保留在近期输出中，便于核对具体采样窗口。为当前实例授予查询权限后，点击面板按钮即可发送命令。

以 spark 1.10 的服务端命令实现为基线，样本使用 Paper、Spigot 的英文控制台格式。回放覆盖 CPU 分项、TPS 与 MSPT 回显和聊天干扰。服务端缺少 tick 耗时统计时，报告可能只有部分指标；只有 TPS 输出时查询状态也会更新为“已返回 TPS 采样”。使用 RCON 或自定义日志格式前，先检查 Daemon 能否收到命令回显。

- [spark 命令指南](https://spark.lucko.me/docs/Command-Usage)
- [TPS 与 MSPT](https://spark.lucko.me/docs/guides/TPS-and-MSPT)
- [英文输出实现](https://github.com/lucko/spark/blob/593fdae560f7bf2e380f2705f7927a6b8326a239/spark-common/src/main/java/me/lucko/spark/common/command/modules/HealthModule.java)

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
