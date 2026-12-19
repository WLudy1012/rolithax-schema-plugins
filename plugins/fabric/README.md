# Fabric 模组启动

查看 Fabric Loader 及 Minecraft 版本、加载项总数和初始化失败信息。

加载项总数来自 Loader 的清单标题，其中可能包含内置项和嵌套依赖。错误列表保留已识别的最近记录。修复依赖后，重新连接或切换面板可重新读取当前日志。

使用 Rolithax Schema SDK 3。按需为当前实例授予查询权限。查询在点击面板按钮后发送。未收到相应输出时继续显示等待状态。

## 样本和兼容范围

Fabric Loader 样本基线为 0.16.14、0.17.3。测试回放上游格式构造的英文样本，覆盖正常输出和聊天伪造。自定义日志格式、其他语言和未列版本缺少这一组验证。

## 格式依据

- [Fabric Loader 0.16.14 加载清单和入口异常](https://github.com/FabricMC/fabric-loader/blob/0.16.14/src/main/java/net/fabricmc/loader/impl/FabricLoaderImpl.java)
- [Fabric Loader 0.17.3 加载清单](https://github.com/FabricMC/fabric-loader/blob/0.17.3/src/main/java/net/fabricmc/loader/impl/FabricLoaderImpl.java)

## 启动过程与故障导航

面板顶部“启动过程”由服务端日志驱动：显示生命周期、启动进度、当前阶段、启动里程碑、启动耗时、故障指纹与处理建议。进度是阶段检查点的近似值（10/20/35/55/75/100），不是精确耗时；未收到相应日志时保持等待。故障建议只是只读排查提示，不会自动修改配置或发送命令。
