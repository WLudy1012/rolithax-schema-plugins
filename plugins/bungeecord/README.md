# BungeeCord 代理概览

查看代理构建号、监听和查询地址，获取代理在线人数。

面板用于运行 BungeeCord 的代理实例，`glist` 依赖 BungeeCord 的 cmd_list 模块。更新后的 Schema 引擎支持默认 `HH:mm:ss [INFO] …` 控制台外层。自定义时间格式需要由 Daemon 先规范化。

## 可用的命令

- `glist`，查询代理在线人数。

点击查询前需为目标实例授予对应命令。面板显示最近一条匹配的输出，状态来自日志。样本使用英文，正向、空结果和聊天干扰场景由原生解析器回放。

## 上游依据

- [启动版本](https://github.com/SpigotMC/BungeeCord/blob/master/proxy/src/main/java/net/md_5/bungee/BungeeCordLauncher.java)
- [监听与退出](https://github.com/SpigotMC/BungeeCord/blob/master/proxy/src/main/java/net/md_5/bungee/BungeeCord.java)
- [在线人数命令](https://github.com/SpigotMC/BungeeCord/blob/master/module/cmd-list/src/main/java/net/md_5/bungee/module/cmd/list/CommandList.java)
- [英文资源](https://github.com/SpigotMC/BungeeCord/blob/master/proxy/src/main/resources/messages.properties)
- [日志格式](https://github.com/SpigotMC/BungeeCord/blob/master/log/src/main/java/net/md_5/bungee/log/ConciseFormatter.java)
