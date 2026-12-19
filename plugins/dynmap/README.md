# Dynmap 图块渲染

面板列出最近的全量、增量和半径渲染消息。只有世界级完成事件才显示「该世界的渲染完成」。`dynmap stats` 查询缓存命中率，`dynmap version` 查询核心和插件版本。

回放样本基于 3.7-beta-10 的英文控制台实现，覆盖进度、完成、版本、统计及聊天干扰。由玩家发起的任务可能只向发起人回显。收到历史事件时，进度未必代表当前仍有任务。

- [命令路由](https://github.com/webbukkit/dynmap/blob/v3.7-beta-10/DynmapCore/src/main/java/org/dynmap/DynmapCore.java)
- [渲染事件和缓存统计](https://github.com/webbukkit/dynmap/blob/v3.7-beta-10/DynmapCore/src/main/java/org/dynmap/MapManager.java)

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
