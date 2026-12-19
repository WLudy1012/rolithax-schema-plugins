# NeoForge 启动诊断

查看 NeoForge 与 Minecraft 版本并识别 FancyModLoader 启动错误。

区分 NeoForge 初始化、游戏服务端启动和 FML 启动错误。FML 错误只展示首行。只有产生错误的启动链使用此格式时才会有结果。

使用 Rolithax Schema SDK 3。按需为当前实例授予查询权限。查询在点击面板按钮后发送。未收到相应输出时继续显示等待状态。

## 样本和兼容范围

NeoForge 样本基线为 21.1.210（MC 1.21.1）、26.2.x（版本行）。测试回放上游格式构造的英文样本，覆盖正常输出和聊天伪造。自定义日志格式、其他语言和未列版本缺少这一组验证。

`samples/raw-console.log` 保留原生日志外层。带日期、毫秒和 Java logger 的完整日志需要支持该前缀的新版解析器。若宿主已剥离此前缀，则直接按正文匹配。

## 格式依据

- [NeoForge 1.21.1 启动版本](https://github.com/neoforged/NeoForge/blob/1.21.1/src/main/java/net/neoforged/neoforge/common/NeoForgeMod.java#L489)
- [NeoForge 26.2.x 启动版本](https://github.com/neoforged/NeoForge/blob/26.2.x/src/main/java/net/neoforged/neoforge/common/NeoForgeMod.java#L499)
- [FancyModLoader 启动异常](https://github.com/neoforged/FancyModLoader/blob/main/loader/src/main/java/net/neoforged/fml/startup/Entrypoint.java#L56)

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
