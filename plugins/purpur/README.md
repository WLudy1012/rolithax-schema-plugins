# Purpur TPS 与卡顿诊断

查询 5 秒、1 分钟、5 分钟及 15 分钟 TPS，查看监视器记录的 Purpur 版本。

在当前实例授权后点击「查询 TPS」，向服务端发送无参数的只读命令 tps。TPS 按服务端返回顺序显示，星号保留原输出。面板保留监视器版本行，并识别 Watchdog 无响应提示、无响应秒数与线程转储提示；构建信息只在监视器输出版本行后显示。

## 样本范围

平台为 Purpur，样本基线为 1.21.11。使用对应源码的默认英文格式合成日志并回放，含聊天反例。面板显示最近匹配的日志数据。其他版本、翻译和自定义格式需要各自样本。

## 上游依据

- [Purpur 的 TPS 控制台输出](https://github.com/PurpurMC/Purpur/blob/f57bd8659b5c3cbaf03984ee5a8ecdcc0849040a/purpur-server/paper-patches/files/src/main/java/org/spigotmc/TicksPerSecondCommand.java.patch)
- [Purpur 监视器版本日志](https://github.com/PurpurMC/Purpur/blob/f57bd8659b5c3cbaf03984ee5a8ecdcc0849040a/purpur-server/paper-patches/files/src/main/java/org/spigotmc/WatchdogThread.java.patch)

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
