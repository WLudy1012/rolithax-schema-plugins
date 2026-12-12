# BlueMap 渲染概览

点击「查询渲染状态」会运行只读的 `bluemap` 命令。启动日志区保留最近的地图名和内置 Web 服务状态。使用独立 Web 服务时，内置服务可能没有启动记录。

回放样本按 BlueMap 5.31 的 Paper、Spigot 启动日志和英文状态输出编写，覆盖运行、暂停、缺少资源和聊天干扰。渲染线程空闲只表示采样时没有正在处理的任务。旧版状态输出及改写日志的包装层需另行验证。

- [BlueMap 命令与权限](https://bluemap.bluecolored.de/wiki/getting-started/Commands.html)
- [5.31 状态命令](https://github.com/BlueMap-Minecraft/BlueMap/blob/v5.31/common/src/main/java/de/bluecolored/bluemap/common/commands/commands/StatusCommand.java)
- [5.31 Paper 启动日志](https://github.com/BlueMap-Minecraft/BlueMap/blob/v5.31/implementations/paper/src/main/java/de/bluecolored/bluemap/bukkit/BukkitPlugin.java)
