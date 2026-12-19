# Server Pulse 启动体检

一个面向 Paper、Spigot、Purpur、Vanilla、Fabric、Forge 与 NeoForge 服务端的统一启动体检面板：把“启动中 → 就绪 / 失败”变成可读的进度、里程碑、检查清单、环境快照、故障指纹与处理建议，并在同一面板里查看在线玩家与最近进出动态。

## 它解决什么

- **启动过程可观测**：读取服务端日志里的版本行、配置加载、端口绑定、世界/出生点准备与 `Done (Xs)!`，显示当前阶段与近似进度；启动耗时来自日志里的 `Done (Xs)`，不靠推算。
- **启动环境快照**：记录服务端版本、监听地址、加载世界名与崩溃报告 UUID，便于对照配置与崩溃报告。
- **启动检查清单**：把版本、配置与端口、世界加载、启动完成、故障排查拆成逐项勾选；未观察到的项不会被假装完成。
- **根因优先与兜底指纹**：`根因线索` 优先记录未同意 EULA、端口绑定失败/占用、`OutOfMemoryError`、Fabric 模组不兼容等具体线索；`兜底故障指纹` 记录通用的 `Failed to start` / 未预期异常。真实失败链后续的通用行可能更新兜底字段，但不会抹去根因线索与里程碑里的具体失败标记。给出只读的中文处理建议；不自动改配置、不自动发命令。
- **在线与动态**：`list` 命令（需按实例授权）返回在线人数与名单；`joined/left the game` 只记录合法玩家名并保留最近进出，聊天中的伪造内容不会进入结果。

## 启动进度模型

| 日志信号 | 阶段 | 进度 |
| --- | --- | --- |
| `Starting minecraft server version ...` | 读取服务端版本 | 10% |
| `Loading properties` | 读取配置 | 20% |
| `Starting Minecraft server on ...` | 绑定服务端端口 | 35% |
| `Preparing level "..."` | 加载世界 | 55% |
| `Preparing start region for dimension ...` | 准备出生点 | 75% |
| `Done (Xs)! For help, type "help"` | 就绪 | 100% |

进度是阶段检查点的近似值，不是精确时间；启动耗时以 `Done (Xs)` 的值为准（这是服务端自报耗时；旧版 Vanilla/Paper 可能只计 level 加载），未收到时显示 `—`。`All dimensions are saved` 只表示世界已保存，结论为“正在停止（世界已保存）”并等待进程退出，不会写成“已停止”。每次 `Starting minecraft server version` 会重置本轮启动状态。失败/停止信号会更新结论、故障指纹与建议，但不会伪造成功状态。体检结论 `verdict` 取值为等待启动 / 启动中 / 启动成功 / 需要处理 / 正在停止 / 正在停止（世界已保存）；只有宿主确认进程退出才应视为“已停止”。

## 安全边界

- 只读：所有字段来自已接收日志；`refresh-players` 只发送固定的只读 `list`，且必须先在实例上授权并确认。
- 建议不是自动修复：不会修改 `eula.txt`、端口、内存参数或模组。
- 不信任日志中的聊天/伪造前缀：在线名单与进出记录只接受站点格式和合法玩家名，聊天中的 `There are ...` / `joined the game` 不会改变状态。

## 样本

- `fixtures/logs.txt`：正常启动、玩家进出、`list` 响应与聊天伪造；`fixtures/shutdown/`：保存完成但等待进程退出；`fixtures/eula/`、`fixtures/port/`、`fixtures/oom/`：启动故障与根因；`fixtures/fabric-incompatible/`：真实 Fabric 正文行 + 后续通用失败行；`fixtures/crash/`：未预期异常与崩溃报告 UUID；`fixtures/negatives/`：聊天伪造的故障/在线文本不改变状态；`fixtures/actions.json`：`list` 授权与拒绝。

```sh
rolithax-schema-sdk check .
rolithax-schema-sdk test .
rolithax-schema-sdk pack . server-pulse.zip
```

## 兼容范围

按 Minecraft Java 服务端常见英文控制台格式构造合成样本；Paper/Spigot/Purpur 的扩展前缀与 Forge/NeoForge/Fabric 的加载器日志遵循同一套 `Done`/`Starting` 信号。不同语言、代理或改写日志的包装层需要额外样本；本面板不替代完整崩溃日志分析。
