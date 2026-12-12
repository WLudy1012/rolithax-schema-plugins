# Purpur TPS 与卡顿诊断

查询 5 秒、1 分钟、5 分钟及 15 分钟 TPS，查看监视器记录的 Purpur 版本。

在当前实例授权后点击「查询 TPS」，向服务端发送无参数的只读命令 tps。TPS 按服务端返回顺序显示，星号保留原输出。只有监视器输出版本行之后，卡顿诊断区才显示对应的构建信息。

## 样本范围

平台为 Purpur，样本基线为 1.21.11。使用对应源码的默认英文格式合成日志并回放，含聊天反例。面板显示最近匹配的日志数据。其他版本、翻译和自定义格式需要各自样本。

## 上游依据

- [Purpur 的 TPS 控制台输出](https://github.com/PurpurMC/Purpur/blob/f57bd8659b5c3cbaf03984ee5a8ecdcc0849040a/purpur-server/paper-patches/files/src/main/java/org/spigotmc/TicksPerSecondCommand.java.patch)
- [Purpur 监视器版本日志](https://github.com/PurpurMC/Purpur/blob/f57bd8659b5c3cbaf03984ee5a8ecdcc0849040a/purpur-server/paper-patches/files/src/main/java/org/spigotmc/WatchdogThread.java.patch)
