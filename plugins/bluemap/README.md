# BlueMap 渲染概览

点击「查询渲染状态」会运行只读的 `bluemap` 命令。启动日志区保留最近的地图名和内置 Web 服务状态。使用独立 Web 服务时，内置服务可能没有启动记录。

回放样本按 BlueMap 5.31 的 Paper、Spigot 启动日志和英文状态输出编写，覆盖运行、暂停、缺少资源和聊天干扰。渲染线程空闲只表示采样时没有正在处理的任务。旧版状态输出及改写日志的包装层需另行验证。

- [BlueMap 命令与权限](https://bluemap.bluecolored.de/wiki/getting-started/Commands.html)
- [5.31 状态命令](https://github.com/BlueMap-Minecraft/BlueMap/blob/v5.31/common/src/main/java/de/bluecolored/bluemap/common/commands/commands/StatusCommand.java)
- [5.31 Paper 启动日志](https://github.com/BlueMap-Minecraft/BlueMap/blob/v5.31/implementations/paper/src/main/java/de/bluecolored/bluemap/bukkit/BukkitPlugin.java)

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
