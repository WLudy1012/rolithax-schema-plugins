# Forge 启动诊断

查看 Forge、Minecraft 和 MCP 版本，记录崩溃报告编号并查询在线玩家。

用版本行核对启动环境。服务端输出崩溃报告编号时可用于定位对应报告。上方启动状态只反映已经匹配的服务端日志。

使用 Rolithax Schema SDK 3。按需为当前实例授予查询权限。查询在点击面板按钮后发送。未收到相应输出时继续显示等待状态。

## 样本和兼容范围

Minecraft Forge 样本基线为 47.2.0（MC 1.20.1）。测试回放上游格式构造的英文样本，覆盖正常输出和聊天伪造。自定义日志格式、其他语言和未列版本缺少这一组验证。

`samples/raw-console.log` 保留原生日志外层。带日期、毫秒和 Java logger 的完整日志需要支持该前缀的新版解析器。若宿主已剥离此前缀，则直接按正文匹配。

## 格式依据

- [Minecraft Forge 1.20.x 的 ForgeMod 启动与崩溃报告](https://github.com/MinecraftForge/MinecraftForge/blob/1.20.x/src/main/java/net/minecraftforge/common/ForgeMod.java#L345)

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
