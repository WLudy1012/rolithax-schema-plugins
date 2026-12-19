# 启动过程监控与 Server Pulse 设计

## 背景与目标

现有官方面板大多只回答“某个功能现在是什么状态”；服务端启动失败时，用户仍需自己在长控制台日志中寻找原因。本轮增强把以下三件事作为所有 24 个现有面板的共同基线，并用一个新的 **Server Pulse 启动体检** 面板把体验做完整：

1. **启动过程可观测**：生命周期、阶段、近似进度、里程碑、启动耗时（`Done (Xs)`）、故障指纹与处理建议。
2. **故障导航而非自动修复**：把常见启动失败信号映射成可执行的中文排查第一步；不修改配置、不吃参数、不自动发送命令。
3. **启动上下文与玩家动态**：版本、监听地址、世界、崩溃报告 UUID、在线名单与最近进出，放在同一个可审查面板中。

## 共同基线（24 个现有面板）

每个现有面板的 `rules.yaml` 前置一段统一 `pulse-*` 规则、`ui.xml` 顶部新增“启动过程”区：

| 字段 | 含义 |
| --- | --- |
| `lifecycle` | 等待服务端日志 / 正在启动 / 启动完成 / 正在停止 / 正在停止（世界已保存） / 启动失败 / 运行异常；仅宿主确认进程退出后才算“已停止” |
| `startup-progress` | 阶段检查点近似值：10 → 20 → 35 → 55 → 75 → 100 |
| `startup-stage` | 当前已观察到的阶段名称 |
| `startup-timeline` | 按日志顺序追加的里程碑（保留最近 16 条） |
| `startup-duration` | 从 `Done (Xs)!` 提取的启动秒数；未知为 `—` |
| `startup-failure` | 命中的故障指纹；未命中保持“未发现启动故障” |
| `startup-advice` | 对应该故障的只读处理建议 |

设计要点：

- **不伪造精确度**：进度只是明确检查点的近似值（10/20/35/55/75/100），耗时只来自服务端自己的 `Done (Xs)`（界面称“启动耗时”，实际是服务端自报的 Done 耗时；旧版 Vanilla/Paper 可能只计 level 加载）。
- **保存完成不等于进程退出**：`ThreadedAnvilChunkStorage: All dimensions are saved` 只把状态改为“正在停止（世界已保存）”，等待进程真正退出；不会因保存日志把失败状态“洗白”为已停止，也不会覆盖已有故障建议。
- **每次启动重置本轮状态**：`Starting minecraft server version` 会重新开始启动里程碑、耗时与 Server Pulse 检查清单/环境快照，避免上一轮数据残留。
- **已有状态不被覆盖**：统一规则插在现有规则**之前**；Fabric/Forge/NeoForge/Paper/Vanilla 已有的 `lifecycle`、加载器版本、失败详情等继续由原规则更新，保持旧测试与边界不变。
- **非破坏性增强**：新增字段与 UI 区块，不修改已有 `expected.json` 的语义；为每个插件追加 `fixtures/startup-pulse/`，并在核心服务端面板追加 EULA/端口失败子样本。
- **代理单独适配**：BungeeCord 用 `Enabled BungeeCord version`、`Listening on`、`Could not bind to host`、`Closing pending connections`；Velocity 用 `Booting up Velocity`、`Listening on`、`Can't bind to`、`Shutting down the proxy...`。
- **MCDR 保留文件工作区**：同样支持启动脉搏（当控制台包含底层服务端日志时），并补齐日志样本与文件动作断言，不再因缺少 fixtures 而跳过 `test`。

### 故障指纹与建议

| 触发信号 | 故障指纹 | 建议（只读） |
| --- | --- | --- |
| `You need to agree to the EULA` | 未同意 Minecraft EULA | 在符合 Mojang EULA 的前提下把 `eula.txt` 改为 `eula=true` 后重启 |
| `FAILED TO BIND TO PORT` / `Could not bind to host` / `Can't bind to` | 端口绑定失败 | 检查端口占用/配置，停止占用进程或换端口 |
| `Perhaps a server is already running on that port?` | 端口可能已被另一个服务端占用 | 先确认没有重复启动的实例 |
| `OutOfMemoryError` | Java 内存不足 | 降低视图距离/人数或增加 `-Xmx`，排查泄漏 |
| `Encountered an unexpected exception` | 服务端发生未预期异常 | 保留首个异常/崩溃报告，核对最近插件/模组并考虑回退 |
| `A mod crashed on startup!` | 模组在启动时崩溃 | 查看崩溃报告与依赖，移除新模组或补齐依赖 |
| `Failed to start FML` | FML 启动失败（模组/依赖） | 核对 NeoForge/Forge 与模组版本及必需依赖 |
| `Incompatible mods found`（真实 Fabric 正文首行；类名可能在同行/下一行） | Fabric 模组不兼容/缺依赖 | 核对 Fabric Loader/API 与模组版本 |
| `Failed to start the minecraft server` | 服务端启动失败（兜底） | 查看控制台首个异常或崩溃报告 |

建议是**保守的排查提示**，不声称自动定位所有根因；更具体的信号优先说明，兜底文案只做通用引导。

## 新面板：Server Pulse 启动体检（`rolithax.server-pulse`）

在共同基线之上增加：

- **体检结论**（`verdict`）：等待启动 / 启动中 / 启动成功 / 需要处理 / 正在停止 / 正在停止（世界已保存）；只有宿主确认进程退出才应视为“已停止”。
- **启动检查清单**：版本 → 配置与端口 → 世界加载 → 启动完成 → 故障排查，逐项 `☐/☑`，只勾选真正观察到的阶段。
- **启动环境快照**：`startup-version`、`startup-listen`、`startup-world`、`startup-crash-id`（从 `Preparing crash report with UUID` 提取，便于定位崩溃报告）。
- **根因优先**：`startup-root-cause` / `startup-root-advice` 保存具体故障线索（EULA、端口、OOM、Fabric 不兼容等）；`startup-failure` / `startup-advice` 是兜底通用指纹。真实端口失败链后续常跟 `Encountered an unexpected exception`、`Failed to start the minecraft server`，通用规则可能更新兜底字段，但**不会抹去根因线索与里程碑中的具体失败标记**。
- **在线与动态**：固定的只读 `list` 命令（需实例授权）刷新人数与名单；`joined/left the game` 记录合法玩家名并保留最近进出；聊天中的伪造行不会改变状态。
- **SDK 3 UI**：标签页“启动体检 / 在线与动态”、`expander` 折叠检查清单、`image` 品牌图标、`progress`、`metric`、`status`、`list`。

## 信任与安全边界

- 所有状态只来自已接收日志；未收到日志时显示等待，不从缺失内容猜测。
- 不自动修复：不写 `eula.txt`、不改端口/内存/模组、不自动重启。
- 指令仅 `list`：只读、固定文本，按实例授权并在宿主确认后发送；不拼接玩家名或日志内容。
- 防聊天伪造：`player-event`/`online` 只匹配去掉日志外层后的服务端正文；`<Alex> ... joined the game`、`<Alex> There are ...` 等聊天文本不改变启动/玩家状态。
- 启动耗时只取服务端 `Done (Xs)`；未知时显示 `—`，不估算。

## 后续可演进方向（本轮未启用）

1. **Lua “Server Pulse+”**：动态计算启动慢阈值（如 >30 s 提示）、玩家加入/离开计数与峰值、按优先级合并多个故障信号；需要发布预构建 ZIP 包后才能进入官方源（当前官方源全部为 YAML `files` 模式）。
2. **管理员预设的诊断任务**：经 `host-task` 调用 `server-status` 等 Worker 预设，收集进程/端口/磁盘信息；需管理员在 Rolithax 中心配置后才可用，不应默认开启。
3. **阶段耗时**：当前日志只提供总启动耗时；若未来宿主提供结构化时间戳或引擎增加持续时间字段，可展示各阶段耗时与慢因排行。
4. **版本预检**：可对明确依赖的插件声明 `preflight`，但精确版本字符串易随升级阻断启用，因此本轮不强行绑定版本；交由管理员按需配置。

## 已知边界

- 共同基线是 YAML 无条件规则：真实端口绑定失败链后续的 `Encountered an unexpected exception` / `Failed to start the minecraft server` 可能更新 `startup-failure` 与 `startup-advice` 的兜底文案；具体失败标记仍保留在 `startup-timeline`（如“✗ 端口绑定失败”）。需要“根因优先”时请使用 Server Pulse 的 `startup-root-cause` / `startup-root-advice`，或以控制台首个异常为准。
- 共同基线在 `Starting minecraft server version` 重置本轮里程碑与耗时；BungeeCord/Velocity 在各自启动行也会重置本轮里程碑与故障字段（代理通常没有 `Done (Xs)` 耗时）。
- 进度/阶段是服务端常见英文日志的近似检查点；自定义日志格式、翻译或代理包装层需单独补样本。

## 验证

- 每个现有插件：`fixtures/startup-pulse/` 回放标准启动；核心服务端面板追加 `startup-eula/`、`startup-port/`，代理追加 `startup-bind-failure/`。
- `plugins/server-pulse/`：正常启动、停止保存、EULA、端口冲突、OOM、未预期异常（含崩溃 UUID）与 `list` 动作授权/拒绝。
- 官方源整体：`rolithax-schema-sdk check/test/pack`、`source-index --check`、`update_catalog.py --check`、`tools/verify.py`。
- 所有样本为合成日志（以英文为主，Chunky 含中文样本）；其他语言、代理或改写日志的包装层需单独补样本，不宣称已对每个服务端版本真服验证。
