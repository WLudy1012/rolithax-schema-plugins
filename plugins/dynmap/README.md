# Dynmap 图块渲染

面板列出最近的全量、增量和半径渲染消息。只有世界级完成事件才显示「该世界的渲染完成」。`dynmap stats` 查询缓存命中率，`dynmap version` 查询核心和插件版本。

回放样本基于 3.7-beta-10 的英文控制台实现，覆盖进度、完成、版本、统计及聊天干扰。由玩家发起的任务可能只向发起人回显。收到历史事件时，进度未必代表当前仍有任务。

- [命令路由](https://github.com/webbukkit/dynmap/blob/v3.7-beta-10/DynmapCore/src/main/java/org/dynmap/DynmapCore.java)
- [渲染事件和缓存统计](https://github.com/webbukkit/dynmap/blob/v3.7-beta-10/DynmapCore/src/main/java/org/dynmap/MapManager.java)
