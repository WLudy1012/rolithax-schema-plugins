# Floodgate 登录诊断

查看 Bedrock 登录活动、Floodgate 启动耗时和最近断开记录。

面板从安装 Floodgate 的 Bukkit 实例中读取日志，不需要控制台权限。登录 UUID 不进入显示字段。最近断开列表只含可见的日志记录，不能用来推断完整在线名单。

## 样本范围

平台为 Floodgate for Bukkit，样本基线为 2.2.5-SNAPSHOT。使用对应源码的默认英文格式合成日志并回放，含聊天反例。面板显示最近匹配的日志数据。其他版本、翻译和自定义格式需要各自样本。

## 上游依据

- [Floodgate Spigot 初始化](https://github.com/GeyserMC/Floodgate/blob/81b65ccb766bf8024858ebf3eefa6974056aecc5/spigot/src/main/java/org/geysermc/floodgate/SpigotPlugin.java)
- [Spigot 登录事件](https://github.com/GeyserMC/Floodgate/blob/81b65ccb766bf8024858ebf3eefa6974056aecc5/spigot/src/main/java/org/geysermc/floodgate/listener/SpigotListener.java)
- [Spigot 断开事件](https://github.com/GeyserMC/Floodgate/blob/81b65ccb766bf8024858ebf3eefa6974056aecc5/spigot/src/main/java/org/geysermc/floodgate/addon/data/SpigotDataAddon.java)
- [固定版本的英文消息](https://github.com/GeyserMC/languages/blob/df599a9bc9d7fce93a586591d6c0d625eefe4463/texts/en_US.properties)

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
