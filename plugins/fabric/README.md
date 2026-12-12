# Fabric 模组启动

查看 Fabric Loader 及 Minecraft 版本、加载项总数和初始化失败信息。

加载项总数来自 Loader 的清单标题，其中可能包含内置项和嵌套依赖。错误列表保留已识别的最近记录。修复依赖后，重新连接或切换面板可重新读取当前日志。

使用 Rolithax Schema SDK 3。按需为当前实例授予查询权限。查询在点击面板按钮后发送。未收到相应输出时继续显示等待状态。

## 样本和兼容范围

Fabric Loader 样本基线为 0.16.14、0.17.3。测试回放上游格式构造的英文样本，覆盖正常输出和聊天伪造。自定义日志格式、其他语言和未列版本缺少这一组验证。

## 格式依据

- [Fabric Loader 0.16.14 加载清单和入口异常](https://github.com/FabricMC/fabric-loader/blob/0.16.14/src/main/java/net/fabricmc/loader/impl/FabricLoaderImpl.java)
- [Fabric Loader 0.17.3 加载清单](https://github.com/FabricMC/fabric-loader/blob/0.17.3/src/main/java/net/fabricmc/loader/impl/FabricLoaderImpl.java)
