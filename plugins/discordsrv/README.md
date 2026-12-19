# DiscordSRV 桥接状态

根据 DiscordSRV 和 JDA 的英文事件显示身份验证、WebSocket 建立、初始化与断开状态。控制台频道反馈只显示配置问题。`discordsrv help` 是只读查询，完整回显位于原始日志。

回放样本以 1.30.5 的实现为基线，覆盖连接、令牌被拒、断线和聊天伪装。样本没有真实令牌和 Discord 账户数据，格式核对使用合成日志。

- [DiscordSRV 命令指南](https://docs.discordsrv.com/commands/)
- [1.30.5 断线处理](https://github.com/DiscordSRV/DiscordSRV/blob/v1.30.5/src/main/java/github/scarsz/discordsrv/listeners/DiscordDisconnectListener.java)
- [1.30.5 频道提示](https://github.com/DiscordSRV/DiscordSRV/blob/v1.30.5/src/main/java/github/scarsz/discordsrv/util/LangUtil.java)

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
