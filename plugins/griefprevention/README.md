# GriefPrevention 领地查询

查看启动时加载的领地数量，并通过控制台查询指定玩家的领地和方块配额。

授权后可输入 Java 玩家名查询领地与配额。使用插件命名空间避免其他插件同名命令。查询只读取已有记录，不改变玩家的土地或配额。领地列表是活动日志中的近期结果，查询另一名玩家后也可能保留之前的行。

## 样本范围

平台为 GriefPrevention for Bukkit，样本基线为 16.18.4。使用对应源码的默认英文格式合成日志并回放，含聊天反例。面板显示最近匹配的日志数据。其他版本、翻译和自定义格式需要各自样本。

## 上游依据

- [GriefPrevention 启动、控制台命令与领地坐标](https://github.com/GriefPrevention/GriefPrevention/blob/16.18.4/src/main/java/me/ryanhamshire/GriefPrevention/GriefPrevention.java)
- [领地数量与英文回显](https://github.com/GriefPrevention/GriefPrevention/blob/16.18.4/src/main/java/me/ryanhamshire/GriefPrevention/DataStore.java)
- [claimslist 管理端文档](https://github.com/GriefPrevention/GriefPrevention-Docs/blob/master/administrators_guide.md)

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
