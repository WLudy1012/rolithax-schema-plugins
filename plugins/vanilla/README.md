# Minecraft Java 原版运维

查看启动状态、在线玩家、世界难度和已启用的数据包。

面板提供三个只读命令：`list`、`difficulty` 和 `datapack list enabled`。难度按服务端反馈显示，数据包依赖完整的列表响应。

使用 Rolithax Schema SDK 3。按需为当前实例授予查询权限。查询在点击面板按钮后发送。未收到相应输出时继续显示等待状态。

## 样本和兼容范围

Minecraft Java Edition 样本基线为 1.21.1。测试回放上游格式构造的英文样本，覆盖正常输出和聊天伪造。自定义日志格式、其他语言和未列版本缺少这一组验证。

## 格式依据

- [Mojang 版本清单，选取 1.21.1 客户端的 assets/minecraft/lang/en_us.json](https://piston-meta.mojang.com/mc/game/version_manifest_v2.json)
