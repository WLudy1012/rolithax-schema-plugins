# Rolithax Schema 官方插件源

在 Rolithax Schema 的插件源页面添加：

```text
https://github.com/WLudy1012/rolithax-schema-plugins
```

客户端固定仓库 commit，从 README 读取索引，然后一次下载所选插件的全部定义和资源。安装前核验大小、SHA-256 与原生格式。V2 目录提供作者、主页、许可证及图标，旧客户端仍可读取 V1 目录。

| 面板 | 操作与状态 | 当前格式覆盖 |
| --- | --- | --- |
| [Paper](plugins/paper/README.md) | 启动状态、在线玩家、进出记录 | Paper/Spigot 常见英文日志 |
| [LuckPerms](plugins/luckperms/README.md) | 插件信息、玩家与权限组、继承关系 | 5.4/5.5 主线默认英文格式 |
| [Chunky](plugins/chunky/README.md) | 进度、暂停继续、世界与生成范围 | 1.4/1.5 主线英文及简体中文格式 |
| [MCDR 文件工作区](plugins/mcdr/README.md) | 浏览 MCDR 配置目录与插件目录 | SDK 3 客户端及支持文件动作的 MSLX 插件 |
| [Server Pulse 启动体检](plugins/server-pulse/README.md) | 启动进度、里程碑、检查清单、环境快照、故障建议与在线动态 | 1.20.x / 1.21.x 常见英文启动日志 |

所有面板均内置统一的“启动过程与故障导航”视图：生命周期、阶段、近似进度、启动里程碑、启动耗时（`Done (Xs)`）、故障指纹与只读处理建议；未收到日志时保持等待，不会自动修改配置或发送命令。详见 [启动过程监控与 Server Pulse 设计](docs/startup-pulse.md)。

## SDK 3 扩展面板

<!-- schema-panels:start -->
| 面板 | 功能 | 格式样本 |
| --- | --- | --- |
| [BlueMap 渲染概览](plugins/bluemap/README.md) | 查看地图加载、渲染线程和内置 Web 服务状态。 | 5.31 |
| [BungeeCord 代理概览](plugins/bungeecord/README.md) | 查看代理构建号、监听和查询地址，获取代理在线人数。 | 1.21-R0.1 格式样本、master 源码格式 |
| [CoreProtect 方块审计](plugins/coreprotect/README.md) | 查看指定玩家最近 15 分钟的方块放置与破坏记录。 | 24.0 |
| [DiscordSRV 桥接状态](plugins/discordsrv/README.md) | 查看网关启动、连接中断和控制台频道配置反馈。 | 1.30.5 |
| [Dynmap 图块渲染](plugins/dynmap/README.md) | 查看最近一次地图渲染事件，查询插件版本和缓存统计。 | 3.7-beta-10 |
| [EssentialsX 经济与版本](plugins/essentialsx/README.md) | 查询 EssentialsX 版本、经济后端和单个玩家的余额。 | 2.22.0 |
| [Fabric 模组启动](plugins/fabric/README.md) | 查看 Fabric Loader 及 Minecraft 版本、加载项总数和初始化失败信息。 | 0.16.14、0.17.3 |
| [Floodgate 登录诊断](plugins/floodgate/README.md) | 查看 Bedrock 登录活动、Floodgate 启动耗时和最近断开记录。 | 2.2.5-SNAPSHOT |
| [Forge 启动诊断](plugins/forge/README.md) | 查看 Forge、Minecraft 和 MCP 版本，记录崩溃报告编号并查询在线玩家。 | 47.2.0（MC 1.20.1） |
| [Geyser 基岩版接入](plugins/geyser/README.md) | 查看 Geyser 监听状态、Java 与基岩版兼容版本，查询当前会话。 | 2.9 格式样本 |
| [GriefPrevention 领地查询](plugins/griefprevention/README.md) | 查看启动时加载的领地数量，并通过控制台查询指定玩家的领地和方块配额。 | 16.18.4 |
| [NeoForge 启动诊断](plugins/neoforge/README.md) | 查看 NeoForge 与 Minecraft 版本并识别 FancyModLoader 启动错误。 | 21.1.210（MC 1.21.1）、26.2.x（版本行） |
| [Plan 玩家分析状态](plugins/plan/README.md) | 查看 Plan 启用情况、数据库工作状态与事务队列，确认 Web 服务是否已监听。 | 5.9-SNAPSHOT |
| [Purpur TPS 与卡顿诊断](plugins/purpur/README.md) | 查询 5 秒、1 分钟、5 分钟及 15 分钟 TPS，查看监视器记录的 Purpur 版本。 | 1.21.11 |
| [spark 负载诊断](plugins/spark/README.md) | 查询服务端 tick 采样和系统、进程的 CPU 使用率。 | 1.10 |
| [Minecraft Java 原版运维](plugins/vanilla/README.md) | 查看启动状态、在线玩家、世界难度和已启用的数据包。 | 1.21.1 |
| [Velocity 代理概览](plugins/velocity/README.md) | 查看代理启动、监听地址、后端连接事件和在线总人数。 | 3.4.0 格式样本、dev/3.0.0 源码格式 |
| [ViaVersion 协议检查](plugins/viaversion/README.md) | 显示检测到的游戏协议与最近的在线客户端版本分组。 | 5.12.3-SNAPSHOT 源码格式 |
| [WorldEdit 版本与蓝图格式](plugins/worldedit/README.md) | 查看 WorldEdit 版本、支持的蓝图格式及加载错误。 | 7.3.19 |
| [WorldGuard 区域查询](plugins/worldguard/README.md) | 按世界和区域 ID 查询优先级、设定的标志与坐标边界。 | 7.0.14 |
<!-- schema-panels:end -->

“格式覆盖”表示官方源码格式核对与合成样本回放，不等同于每个服务端版本都做过真服测试。插件详情记录具体依据及边界。日志中没有足够信息时保留“等待查询”，不推测服务器状态。

## 开发

使用 [Rolithax Schema SDK](https://github.com/WLudy1012/rolithax-console-sdk) 0.1.0 和 [独立模板](https://github.com/WLudy1012/rolithax-console-plugin-template)。安装 SDK 并配置 `ROLITHAX_SCHEMA_CLI` 后：

```sh
rolithax-schema-sdk check plugins/chunky
rolithax-schema-sdk replay plugins/chunky plugins/chunky/fixtures/1.5.66-en.log plugins/chunky/fixtures/expected.json
python tools/update_catalog.py
rolithax-schema-sdk source-index .
rolithax-schema-sdk source-index . --check
```

`source-index` 是插件源元数据、文件摘要/大小与 V2 图标的权威校验；它会同时校验并更新 README 中所有 V1/V2 围栏（两版并存时旧围栏也必须保持最新）。V1 仅保留给 SDK 1/2 旧客户端，V2 为当前目录，二者都指向同一批本地插件时需保持 id、版本和引擎一致。

当前面板均为可直接下载打包的 YAML 插件。未来加入 Lua 面板时，提供已上传的 ZIP 地址、SHA-256 和字节数。ZIP 保存 `business.lua` 源码及定义，客户端负责安装校验。

CI 在每次提交时检查目录表与两个索引的元数据、文件摘要和大小，并使用固定的 Launcher 与 SDK 提交运行原生回放、动作断言和打包。仓库变量 `ROLITHAX_RUNTIME_REF` 和 `ROLITHAX_SDK_REF` 可覆盖这两个提交。

```rolithax-schema-repository
{
  "description": "服务端运行、权限、世界、地图、网络代理和监控面板。",
  "id": "rolithax.official",
  "name": "Rolithax 官方插件源",
  "plugins": [
    {
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Paper",
          "Spigot"
        ],
        "verification": "synthetic-fixture",
        "versions": [
          "1.20.x",
          "1.21.x"
        ]
      },
      "description": "启动状态、在线玩家与最近进出记录。",
      "engine": "yaml",
      "id": "rolithax.paper-overview",
      "name": "Paper 运行概览",
      "readme": "plugins/paper/README.md",
      "source": {
        "files": [
          {
            "path": "plugin.json",
            "sha256": "2083640c9322d5c38abf02d33851e788e576f83a351be21074310f058ba95f41",
            "size": 437
          },
          {
            "path": "rules.yaml",
            "sha256": "0f582f062b3ba8378a111c9a1f5facb75d03f4445497a7732c92d91aebe3f625",
            "size": 13672
          },
          {
            "path": "ui.xml",
            "sha256": "42b2b5a7fc4255278f13a9abadeae9567fccc38e23e9b9f5a4a5b7630c4f6393",
            "size": 1326
          }
        ],
        "path": "plugins/paper",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "compatibility": {
        "locales": [
          "en"
        ],
        "plugin": "LuckPerms",
        "verification": "upstream-format-fixture",
        "versions": [
          "5.4.x",
          "5.5.x"
        ]
      },
      "description": "查看插件和玩家信息、查询权限组并管理继承关系。",
      "engine": "yaml",
      "id": "rolithax.luckperms",
      "name": "LuckPerms 权限管理",
      "readme": "plugins/luckperms/README.md",
      "source": {
        "files": [
          {
            "path": "plugin.json",
            "sha256": "6aa957d606a72c59393294a2ea6f38c65887f8465b21a135046ea74c3003d367",
            "size": 489
          },
          {
            "path": "rules.yaml",
            "sha256": "7528aea5f52a551f4d5f5b8e5f6d67a416c932f1abf402b0ab374bb78118e8af",
            "size": 13831
          },
          {
            "path": "ui.xml",
            "sha256": "f6f21799be70bbf66430d08ec1092ce0bf3ce532fbdcc7b412540b0f49f1d2f4",
            "size": 2467
          }
        ],
        "path": "plugins/luckperms",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "compatibility": {
        "locales": [
          "en",
          "zh_CN"
        ],
        "plugin": "Chunky",
        "verification": "upstream-format-fixture",
        "versions": [
          "1.4.x",
          "1.5.x"
        ]
      },
      "description": "查询中英文任务进度、暂停继续任务并配置生成范围。",
      "engine": "yaml",
      "id": "rolithax.chunky",
      "name": "Chunky 世界预生成",
      "readme": "plugins/chunky/README.md",
      "source": {
        "files": [
          {
            "path": "plugin.json",
            "sha256": "07d2add0a29891e8c47675f3f74c6837b20f2bb062483a65c2bd79849dbcb27f",
            "size": 445
          },
          {
            "path": "rules.yaml",
            "sha256": "9d26a5331feb64303bcb20bc3cf18cf002b913df401f287c61711d402ef7fb66",
            "size": 18916
          },
          {
            "path": "ui.xml",
            "sha256": "cea3bf20152efeebb01b58e44cf7d1a4e09a240bd714be817c5580aee7d669cc",
            "size": 2471
          }
        ],
        "path": "plugins/chunky",
        "type": "files"
      },
      "version": "1.1.0"
    }
  ],
  "schemaVersion": 1
}
```

```rolithax-schema-repository-v2
{
  "authors": [
    "Rolithax"
  ],
  "description": "服务端运行、权限、世界、地图、网络代理和监控面板。",
  "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins",
  "icon": {
    "mediaType": "image/png",
    "path": "icons/repository.png",
    "sha256": "a879e807ccd59e306be791bd42a8e1fca83508a1a260f619b0b3c1511d31632b",
    "size": 990
  },
  "id": "rolithax.official",
  "name": "Rolithax 官方插件源",
  "plugins": [
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Paper",
          "Spigot"
        ],
        "verification": "synthetic-fixture",
        "versions": [
          "1.20.x",
          "1.21.x"
        ]
      },
      "description": "启动状态、在线玩家与最近进出记录。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/paper",
      "icon": {
        "mediaType": "image/png",
        "path": "icons/paper.png",
        "sha256": "8a4b845e95693722e7d9dc88bc85dede570375e1443465c13f76831cfeb930ca",
        "size": 788
      },
      "id": "rolithax.paper-overview",
      "license": "AGPL-3.0-only",
      "name": "Paper 运行概览",
      "readme": "plugins/paper/README.md",
      "sdkVersion": 2,
      "source": {
        "files": [
          {
            "path": "plugin.json",
            "sha256": "2083640c9322d5c38abf02d33851e788e576f83a351be21074310f058ba95f41",
            "size": 437
          },
          {
            "path": "rules.yaml",
            "sha256": "0f582f062b3ba8378a111c9a1f5facb75d03f4445497a7732c92d91aebe3f625",
            "size": 13672
          },
          {
            "path": "ui.xml",
            "sha256": "42b2b5a7fc4255278f13a9abadeae9567fccc38e23e9b9f5a4a5b7630c4f6393",
            "size": 1326
          }
        ],
        "path": "plugins/paper",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "plugin": "LuckPerms",
        "verification": "upstream-format-fixture",
        "versions": [
          "5.4.x",
          "5.5.x"
        ]
      },
      "description": "查看插件和玩家信息、查询权限组并管理继承关系。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/luckperms",
      "icon": {
        "mediaType": "image/png",
        "path": "icons/luckperms.png",
        "sha256": "8ec060bb7485c984dae695f68e882910e0ff9a55e05156f2ae49b9434aa98d47",
        "size": 995
      },
      "id": "rolithax.luckperms",
      "license": "AGPL-3.0-only",
      "name": "LuckPerms 权限管理",
      "readme": "plugins/luckperms/README.md",
      "sdkVersion": 2,
      "source": {
        "files": [
          {
            "path": "plugin.json",
            "sha256": "6aa957d606a72c59393294a2ea6f38c65887f8465b21a135046ea74c3003d367",
            "size": 489
          },
          {
            "path": "rules.yaml",
            "sha256": "7528aea5f52a551f4d5f5b8e5f6d67a416c932f1abf402b0ab374bb78118e8af",
            "size": 13831
          },
          {
            "path": "ui.xml",
            "sha256": "f6f21799be70bbf66430d08ec1092ce0bf3ce532fbdcc7b412540b0f49f1d2f4",
            "size": 2467
          }
        ],
        "path": "plugins/luckperms",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en",
          "zh_CN"
        ],
        "plugin": "Chunky",
        "verification": "upstream-format-fixture",
        "versions": [
          "1.4.x",
          "1.5.x"
        ]
      },
      "description": "查询中英文任务进度、暂停继续任务并配置生成范围。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/chunky",
      "icon": {
        "mediaType": "image/png",
        "path": "icons/chunky.png",
        "sha256": "55f7dd685b295b92167b86daa481907758c2658de475171bc3f4bc5b8f29cce4",
        "size": 762
      },
      "id": "rolithax.chunky",
      "license": "AGPL-3.0-only",
      "name": "Chunky 世界预生成",
      "readme": "plugins/chunky/README.md",
      "sdkVersion": 2,
      "source": {
        "files": [
          {
            "path": "plugin.json",
            "sha256": "07d2add0a29891e8c47675f3f74c6837b20f2bb062483a65c2bd79849dbcb27f",
            "size": 445
          },
          {
            "path": "rules.yaml",
            "sha256": "9d26a5331feb64303bcb20bc3cf18cf002b913df401f287c61711d402ef7fb66",
            "size": 18916
          },
          {
            "path": "ui.xml",
            "sha256": "cea3bf20152efeebb01b58e44cf7d1a4e09a240bd714be817c5580aee7d669cc",
            "size": 2471
          }
        ],
        "path": "plugins/chunky",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "description": "查看 MCDR 配置和插件目录。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/mcdr",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/mcdr/assets/icon.png",
        "sha256": "b2217d6cc0fe2d9d3f0299455e117a0edf867bf403696783f9328b60687f68f4",
        "size": 834
      },
      "id": "rolithax.mcdr-workspace",
      "license": "AGPL-3.0-only",
      "name": "MCDR 文件工作区",
      "readme": "plugins/mcdr/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "b2217d6cc0fe2d9d3f0299455e117a0edf867bf403696783f9328b60687f68f4",
            "size": 834
          },
          {
            "path": "plugin.json",
            "sha256": "34d47d115ad6fc819a5f915fd82632c55489c80d2b8bf337681b36045b40ce83",
            "size": 845
          },
          {
            "path": "rules.yaml",
            "sha256": "e1e25e10f606b44b13384423b95a3849fa08cd8c815519ee80440ac50cf21b35",
            "size": 11110
          },
          {
            "path": "ui.xml",
            "sha256": "fc95e0795532a9a8eb2db57b22fb5ba7025cd43974aa7f9badd66aa25bd23541",
            "size": 1236
          }
        ],
        "path": "plugins/mcdr",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "BungeeCord"
        ],
        "verification": "upstream-format-fixture",
        "versions": [
          "1.21-R0.1 格式样本",
          "master 源码格式"
        ]
      },
      "description": "查看代理构建号、监听和查询地址，获取代理在线人数。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/bungeecord",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/bungeecord/assets/icon.png",
        "sha256": "8779b68f6f2d8c4a01b31bebcf26964090867508d1a124a0bd3178caac0ef806",
        "size": 6325
      },
      "id": "rolithax.bungeecord",
      "license": "AGPL-3.0-only",
      "name": "BungeeCord 代理概览",
      "readme": "plugins/bungeecord/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "8779b68f6f2d8c4a01b31bebcf26964090867508d1a124a0bd3178caac0ef806",
            "size": 6325
          },
          {
            "path": "plugin.json",
            "sha256": "525470fc36dd34acf3613aee593fc7bb2d3c5609f077a2dfb84fe5018ef121a9",
            "size": 903
          },
          {
            "path": "rules.yaml",
            "sha256": "23b65eab47c8b7d0f3570c54b349fc6b36ef39d0ffdd3d9ef75d2415b7400063",
            "size": 3838
          },
          {
            "path": "ui.xml",
            "sha256": "6e834161ff4b3ba801a7b471daf62b248b1ee17e92ae64ea643b1d601bc82971",
            "size": 1365
          }
        ],
        "path": "plugins/bungeecord",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Paper",
          "Spigot"
        ],
        "plugin": "CoreProtect",
        "verification": "upstream-format-fixture",
        "versions": [
          "24.0"
        ]
      },
      "description": "查看指定玩家最近 15 分钟的方块放置与破坏记录。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/coreprotect",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/coreprotect/assets/icon.png",
        "sha256": "1df784ccd8e743a42e6d2bc5581a10fb17ad3aed13da8f7f410db106b032d057",
        "size": 6674
      },
      "id": "rolithax.coreprotect",
      "license": "AGPL-3.0-only",
      "name": "CoreProtect 方块审计",
      "readme": "plugins/coreprotect/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "1df784ccd8e743a42e6d2bc5581a10fb17ad3aed13da8f7f410db106b032d057",
            "size": 6674
          },
          {
            "path": "plugin.json",
            "sha256": "595b8c97841e2405f83c2162d1512608069ec8fb70a23ae7dacc1cb74e85918b",
            "size": 891
          },
          {
            "path": "rules.yaml",
            "sha256": "146c610c0c700862d7fa64a32ae80b7a5415647f30cdaddb0961cf6cb98c99d0",
            "size": 12891
          },
          {
            "path": "ui.xml",
            "sha256": "ef5f61edd24805a88eac607912ee1460ed2f8100c926820ed287dc0bffcb17d6",
            "size": 1395
          }
        ],
        "path": "plugins/coreprotect",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Paper",
          "Spigot"
        ],
        "plugin": "EssentialsX",
        "verification": "upstream-format-fixture",
        "versions": [
          "2.22.0"
        ]
      },
      "description": "查询 EssentialsX 版本、经济后端和单个玩家的余额。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/essentialsx",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/essentialsx/assets/icon.png",
        "sha256": "32365df6bfcc4ad39009fa61cc6fe2728a59efa053a48431063a0db14ae6819a",
        "size": 6090
      },
      "id": "rolithax.essentialsx",
      "license": "AGPL-3.0-only",
      "name": "EssentialsX 经济与版本",
      "readme": "plugins/essentialsx/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "32365df6bfcc4ad39009fa61cc6fe2728a59efa053a48431063a0db14ae6819a",
            "size": 6090
          },
          {
            "path": "plugin.json",
            "sha256": "5c48edb4aa2fa6dd0af964440bb1af00bbcaed2429f90cf1c612adcf63991f21",
            "size": 896
          },
          {
            "path": "rules.yaml",
            "sha256": "5518975b4ae17d7218ca7c53d9c6b713514e6bcf90c60951ec69bf1629b83017",
            "size": 11733
          },
          {
            "path": "ui.xml",
            "sha256": "186163523084d943233cecc4e05266d39e945fd93d886f772109212fcb047816",
            "size": 1437
          }
        ],
        "path": "plugins/essentialsx",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Fabric Loader"
        ],
        "verification": "upstream-format-fixture",
        "versions": [
          "0.16.14",
          "0.17.3"
        ]
      },
      "description": "查看 Fabric Loader 及 Minecraft 版本、加载项总数和初始化失败信息。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/fabric",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/fabric/assets/icon.png",
        "sha256": "4976d4a66cd84ffcace2ce724b57cc11ac08defd7627c4119104085b83352853",
        "size": 5288
      },
      "id": "rolithax.fabric",
      "license": "AGPL-3.0-only",
      "name": "Fabric 模组启动",
      "readme": "plugins/fabric/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "4976d4a66cd84ffcace2ce724b57cc11ac08defd7627c4119104085b83352853",
            "size": 5288
          },
          {
            "path": "plugin.json",
            "sha256": "59725236855938697ca65acd67ac135c297eaff422a9f2c73c48b00ef0f867db",
            "size": 877
          },
          {
            "path": "rules.yaml",
            "sha256": "6aa27e35a1b1984a80b21dbc29a102f3b3421941eef28c9937c203391e6323d7",
            "size": 12719
          },
          {
            "path": "ui.xml",
            "sha256": "6e40ddd7a815fdab5c45780229c66fe95f666fdc9f03d01dd977be3b5c32eb6b",
            "size": 1525
          }
        ],
        "path": "plugins/fabric",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Minecraft Forge"
        ],
        "verification": "upstream-format-fixture",
        "versions": [
          "47.2.0（MC 1.20.1）"
        ]
      },
      "description": "查看 Forge、Minecraft 和 MCP 版本，记录崩溃报告编号并查询在线玩家。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/forge",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/forge/assets/icon.png",
        "sha256": "90ffc6bfe403a623076a84c079e407a87f969a7ef3feeae1777e0a9586879108",
        "size": 4936
      },
      "id": "rolithax.forge",
      "license": "AGPL-3.0-only",
      "name": "Forge 启动诊断",
      "readme": "plugins/forge/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "90ffc6bfe403a623076a84c079e407a87f969a7ef3feeae1777e0a9586879108",
            "size": 4936
          },
          {
            "path": "plugin.json",
            "sha256": "37001ca4a4baab0f19adc858999528be80bf4c02c5cb7009fd2317cae9d77892",
            "size": 878
          },
          {
            "path": "rules.yaml",
            "sha256": "08555ecb0d2c0f86a65645d3ca961504d0bf74ccd424141e57ccac81942bfadd",
            "size": 12314
          },
          {
            "path": "ui.xml",
            "sha256": "b2e2b70bd11db22ebc889e9c4a722aea38ce1ba51432b3cc1214cd35a7316920",
            "size": 1428
          }
        ],
        "path": "plugins/forge",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Geyser-Spigot",
          "Geyser-Velocity",
          "Geyser Standalone"
        ],
        "verification": "upstream-format-fixture",
        "versions": [
          "2.9 格式样本"
        ]
      },
      "description": "查看 Geyser 监听状态、Java 与基岩版兼容版本，查询当前会话。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/geyser",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/geyser/assets/icon.png",
        "sha256": "4afaca6fc22bf6bb079f576d6e25c4b5d542af2eb203317c9772be1b1976ae4d",
        "size": 5990
      },
      "id": "rolithax.geyser",
      "license": "AGPL-3.0-only",
      "name": "Geyser 基岩版接入",
      "readme": "plugins/geyser/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "4afaca6fc22bf6bb079f576d6e25c4b5d542af2eb203317c9772be1b1976ae4d",
            "size": 5990
          },
          {
            "path": "plugin.json",
            "sha256": "e9d1ff5184193a12102d5ddc1fe5ccd7f06ff88edd4a9e8dfc492114f3a4d4ad",
            "size": 921
          },
          {
            "path": "rules.yaml",
            "sha256": "fa82628fadfec7082906f301cc0ca34e1ddd66da3eac82199b83c4ebba5e54b7",
            "size": 13673
          },
          {
            "path": "ui.xml",
            "sha256": "243c7a6e134a547bc9c1ebbedd23bcb412616c5466253bc3c6ec63cb5e0eaf98",
            "size": 1407
          }
        ],
        "path": "plugins/geyser",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "NeoForge"
        ],
        "verification": "upstream-format-fixture",
        "versions": [
          "21.1.210（MC 1.21.1）",
          "26.2.x（版本行）"
        ]
      },
      "description": "查看 NeoForge 与 Minecraft 版本并识别 FancyModLoader 启动错误。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/neoforge",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/neoforge/assets/icon.png",
        "sha256": "9f311337216511b85bb9f034edc19351192595d048aa2254b19ebc50fa8ce1e8",
        "size": 5744
      },
      "id": "rolithax.neoforge",
      "license": "AGPL-3.0-only",
      "name": "NeoForge 启动诊断",
      "readme": "plugins/neoforge/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "9f311337216511b85bb9f034edc19351192595d048aa2254b19ebc50fa8ce1e8",
            "size": 5744
          },
          {
            "path": "plugin.json",
            "sha256": "bcd1bdacebf8ae098bfb76b552b28aed176906fbf85fa25c7a14c1f5f0b5c106",
            "size": 899
          },
          {
            "path": "rules.yaml",
            "sha256": "2f9aacab5402d98f3eee720e023e2c5828b2985599d20dec0a77ff7fae5265c7",
            "size": 12413
          },
          {
            "path": "ui.xml",
            "sha256": "4c7ccce1506b58138b699fa332538ebcb6293f493243297e2f9ab63b25274a1e",
            "size": 1470
          }
        ],
        "path": "plugins/neoforge",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Minecraft Java Edition"
        ],
        "verification": "upstream-format-fixture",
        "versions": [
          "1.21.1"
        ]
      },
      "description": "查看启动状态、在线玩家、世界难度和已启用的数据包。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/vanilla",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/vanilla/assets/icon.png",
        "sha256": "b37f0918ccc208399f04a954fc6a0ce78e357ad62f2ff1a9e5d3b603cd9baebd",
        "size": 6366
      },
      "id": "rolithax.vanilla",
      "license": "AGPL-3.0-only",
      "name": "Minecraft Java 原版运维",
      "readme": "plugins/vanilla/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "b37f0918ccc208399f04a954fc6a0ce78e357ad62f2ff1a9e5d3b603cd9baebd",
            "size": 6366
          },
          {
            "path": "plugin.json",
            "sha256": "b50faca418646a157f44b3493f842cee3aebaee0902ef56bf23b70995d08aaba",
            "size": 868
          },
          {
            "path": "rules.yaml",
            "sha256": "ea4dca854acd736fa116542866db982631b18db6b5be0c4ff7b7ac6f1c454f9f",
            "size": 12514
          },
          {
            "path": "ui.xml",
            "sha256": "fc235a9ef9fac605ca3cda94b8179fdb500c19efe2c350e4d2adc4543702f5e1",
            "size": 1647
          }
        ],
        "path": "plugins/vanilla",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Velocity"
        ],
        "verification": "upstream-format-fixture",
        "versions": [
          "3.4.0 格式样本",
          "dev/3.0.0 源码格式"
        ]
      },
      "description": "查看代理启动、监听地址、后端连接事件和在线总人数。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/velocity",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/velocity/assets/icon.png",
        "sha256": "6fbf9d7b96240811bf74634a5ca3b83183f1935d55851512358f6f2ca1ea8ddb",
        "size": 5428
      },
      "id": "rolithax.velocity",
      "license": "AGPL-3.0-only",
      "name": "Velocity 代理概览",
      "readme": "plugins/velocity/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "6fbf9d7b96240811bf74634a5ca3b83183f1935d55851512358f6f2ca1ea8ddb",
            "size": 5428
          },
          {
            "path": "plugin.json",
            "sha256": "2764343d57a852ca6f8256cd392c51d64f155620d23cda8c50f94a86c74ac8ba",
            "size": 894
          },
          {
            "path": "rules.yaml",
            "sha256": "fd4dabff04e7abaaeb2e3a73153f1ee0b395295609842aa86ef02f3886fc6e19",
            "size": 4103
          },
          {
            "path": "ui.xml",
            "sha256": "00140ab1cadbe190fbe93f1baba99d38e0336f2e2c3d98c99eab9407d2cf5183",
            "size": 1364
          }
        ],
        "path": "plugins/velocity",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Paper",
          "Spigot"
        ],
        "verification": "upstream-format-fixture",
        "versions": [
          "5.12.3-SNAPSHOT 源码格式"
        ]
      },
      "description": "显示检测到的游戏协议与最近的在线客户端版本分组。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/viaversion",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/viaversion/assets/icon.png",
        "sha256": "47962f3298cc15068a2a7320049fbff93425868e2479571ce7e5bb0d42058697",
        "size": 5343
      },
      "id": "rolithax.viaversion",
      "license": "AGPL-3.0-only",
      "name": "ViaVersion 协议检查",
      "readme": "plugins/viaversion/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "47962f3298cc15068a2a7320049fbff93425868e2479571ce7e5bb0d42058697",
            "size": 5343
          },
          {
            "path": "plugin.json",
            "sha256": "8025a6b7f6679328b849b106483337f79cd09de347f1d535f044b278e76d5e18",
            "size": 888
          },
          {
            "path": "rules.yaml",
            "sha256": "27c61ebd29964878d52981153ee181d7671e8a2f19d8e4e6f33d1d515e7ffc71",
            "size": 12041
          },
          {
            "path": "ui.xml",
            "sha256": "e6b4b62d71a555baae4b1076b4f67f3d1c4bbe3defbb04da66d04a179954cde3",
            "size": 1337
          }
        ],
        "path": "plugins/viaversion",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Paper",
          "Spigot"
        ],
        "plugin": "WorldEdit",
        "verification": "upstream-format-fixture",
        "versions": [
          "7.3.19"
        ]
      },
      "description": "查看 WorldEdit 版本、支持的蓝图格式及加载错误。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/worldedit",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/worldedit/assets/icon.png",
        "sha256": "a3b30eb59715b0f7997521bbb9ab1a4a66f7257ecbd3428e02717058ad7a3c81",
        "size": 7577
      },
      "id": "rolithax.worldedit",
      "license": "AGPL-3.0-only",
      "name": "WorldEdit 版本与蓝图格式",
      "readme": "plugins/worldedit/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "a3b30eb59715b0f7997521bbb9ab1a4a66f7257ecbd3428e02717058ad7a3c81",
            "size": 7577
          },
          {
            "path": "plugin.json",
            "sha256": "59da91be13c746a1a7d6688345b69b3ea98b59b387fdc79590027fe51a60c026",
            "size": 892
          },
          {
            "path": "rules.yaml",
            "sha256": "a3afc2e0d9b4db1fb777bc3c425c3e3834c8bd840de878ae63b432a10f3c596e",
            "size": 11864
          },
          {
            "path": "ui.xml",
            "sha256": "b199cf5f6778bf52af18575cb6d632e7d808e05b42008c904c3150c224eb5341",
            "size": 1660
          }
        ],
        "path": "plugins/worldedit",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Paper",
          "Spigot"
        ],
        "plugin": "WorldGuard",
        "verification": "upstream-format-fixture",
        "versions": [
          "7.0.14"
        ]
      },
      "description": "按世界和区域 ID 查询优先级、设定的标志与坐标边界。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/worldguard",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/worldguard/assets/icon.png",
        "sha256": "8194de9dd73d1316cbc8605f1bda730938503ec10223000ed0e4e5a2d0ed18d8",
        "size": 6458
      },
      "id": "rolithax.worldguard",
      "license": "AGPL-3.0-only",
      "name": "WorldGuard 区域查询",
      "readme": "plugins/worldguard/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "8194de9dd73d1316cbc8605f1bda730938503ec10223000ed0e4e5a2d0ed18d8",
            "size": 6458
          },
          {
            "path": "plugin.json",
            "sha256": "e05e6da6e7a83731e16d8b9dbd51828a82936d3aac3a7a73de599e8cf7647802",
            "size": 895
          },
          {
            "path": "rules.yaml",
            "sha256": "72e52e1b1d5041ccca9d499c48bd3259cfc43cbe19731612a72dc7326cb89683",
            "size": 12480
          },
          {
            "path": "ui.xml",
            "sha256": "791d3078a53e3bd7498a5d4083f242153ec50311f03731548efd1fac90b34ab7",
            "size": 1604
          }
        ],
        "path": "plugins/worldguard",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Paper",
          "Spigot"
        ],
        "plugin": "BlueMap",
        "verification": "upstream-format-fixture",
        "versions": [
          "5.31"
        ]
      },
      "description": "查看地图加载、渲染线程和内置 Web 服务状态。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/bluemap",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/bluemap/assets/icon.png",
        "sha256": "f72deb8c45a4ff2b4f6380f50623299169c5c3d490b919d39360d0c9d3f65088",
        "size": 4581
      },
      "id": "rolithax.bluemap",
      "license": "AGPL-3.0-only",
      "name": "BlueMap 渲染概览",
      "readme": "plugins/bluemap/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "f72deb8c45a4ff2b4f6380f50623299169c5c3d490b919d39360d0c9d3f65088",
            "size": 4581
          },
          {
            "path": "plugin.json",
            "sha256": "fd5c4bb645edf185302c3efb5b7001624b4adc6be7db109b8fe73ca5e33e0936",
            "size": 870
          },
          {
            "path": "rules.yaml",
            "sha256": "6553d2207df5993f657ae02f47266059144b65a73175858d485a79a97ec09b98",
            "size": 12764
          },
          {
            "path": "ui.xml",
            "sha256": "4bfe4fab864d8c6a545b2d97cbd208d99038d3cd39aa97fee935d125dbcd7988",
            "size": 1412
          }
        ],
        "path": "plugins/bluemap",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Paper",
          "Spigot"
        ],
        "plugin": "DiscordSRV",
        "verification": "upstream-format-fixture",
        "versions": [
          "1.30.5"
        ]
      },
      "description": "查看网关启动、连接中断和控制台频道配置反馈。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/discordsrv",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/discordsrv/assets/icon.png",
        "sha256": "ade0d37022bb76b4d10cec03dce54e44f35bfd93458febfea0d17b363d89990e",
        "size": 3282
      },
      "id": "rolithax.discordsrv",
      "license": "AGPL-3.0-only",
      "name": "DiscordSRV 桥接状态",
      "readme": "plugins/discordsrv/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "ade0d37022bb76b4d10cec03dce54e44f35bfd93458febfea0d17b363d89990e",
            "size": 3282
          },
          {
            "path": "plugin.json",
            "sha256": "1abcfa688c939ec0520edc93348960486c08e6c042503718acdd4c864bccca3d",
            "size": 888
          },
          {
            "path": "rules.yaml",
            "sha256": "91b68af1430c810c665b7e65838b61ff873378d13e9506ee16aac5f0bd777621",
            "size": 12570
          },
          {
            "path": "ui.xml",
            "sha256": "4cfd17187992caabcbb7199343a6377f49102710541742d1a29652786f06f138",
            "size": 1366
          }
        ],
        "path": "plugins/discordsrv",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Paper",
          "Spigot"
        ],
        "plugin": "Dynmap",
        "verification": "upstream-format-fixture",
        "versions": [
          "3.7-beta-10"
        ]
      },
      "description": "查看最近一次地图渲染事件，查询插件版本和缓存统计。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/dynmap",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/dynmap/assets/icon.png",
        "sha256": "e5426411d154e67a6c29a992745dc0921f2898860c7d81ae21d58d88d7b46fe7",
        "size": 3850
      },
      "id": "rolithax.dynmap",
      "license": "AGPL-3.0-only",
      "name": "Dynmap 图块渲染",
      "readme": "plugins/dynmap/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "e5426411d154e67a6c29a992745dc0921f2898860c7d81ae21d58d88d7b46fe7",
            "size": 3850
          },
          {
            "path": "plugin.json",
            "sha256": "f5daf62f485a737fbf650d0a44909ec8298b857849d47aa67a651ec944c0b2ed",
            "size": 886
          },
          {
            "path": "rules.yaml",
            "sha256": "f9671d772b7cee13d57b6f296faa8fbd47f3c9dedbe149c86eca2b8821ce8e7f",
            "size": 16452
          },
          {
            "path": "ui.xml",
            "sha256": "59d36af2c581b1c3f7e59d4b57da21e2e19e2fd19e06f0a66f2d1189fd031a0e",
            "size": 1505
          }
        ],
        "path": "plugins/dynmap",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Floodgate for Bukkit"
        ],
        "verification": "upstream-format-fixture",
        "versions": [
          "2.2.5-SNAPSHOT"
        ]
      },
      "description": "查看 Bedrock 登录活动、Floodgate 启动耗时和最近断开记录。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/floodgate",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/floodgate/assets/icon.png",
        "sha256": "aae7aa47c0596be28f816368e563261c08e7cca28b91fdd5a74f13182b690ec2",
        "size": 5631
      },
      "id": "rolithax.floodgate",
      "license": "AGPL-3.0-only",
      "name": "Floodgate 登录诊断",
      "readme": "plugins/floodgate/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "aae7aa47c0596be28f816368e563261c08e7cca28b91fdd5a74f13182b690ec2",
            "size": 5631
          },
          {
            "path": "plugin.json",
            "sha256": "113753a5cd015574f7ab555733520f7fd7a66c38b3fa7accac3706c402bd95d9",
            "size": 874
          },
          {
            "path": "rules.yaml",
            "sha256": "438312a7633dc86a0b7f2e29e428eb783efcf46ef221e72d721030d5c465ee44",
            "size": 12009
          },
          {
            "path": "ui.xml",
            "sha256": "ed6e9de7b67b9e951f0c21692e5142a1f9a96a69d7bec204ba9cdcbe2033e506",
            "size": 1216
          }
        ],
        "path": "plugins/floodgate",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "GriefPrevention for Bukkit"
        ],
        "verification": "upstream-format-fixture",
        "versions": [
          "16.18.4"
        ]
      },
      "description": "查看启动时加载的领地数量，并通过控制台查询指定玩家的领地和方块配额。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/griefprevention",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/griefprevention/assets/icon.png",
        "sha256": "431d4390617cb84817697c9002a9b7e22c2e1232630606589026ee8feb557827",
        "size": 4272
      },
      "id": "rolithax.griefprevention",
      "license": "AGPL-3.0-only",
      "name": "GriefPrevention 领地查询",
      "readme": "plugins/griefprevention/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "431d4390617cb84817697c9002a9b7e22c2e1232630606589026ee8feb557827",
            "size": 4272
          },
          {
            "path": "plugin.json",
            "sha256": "a2861eaf969c0e251c818706a9d0899a893f91d6fe3f311b1d2ff358fd2a7cce",
            "size": 917
          },
          {
            "path": "rules.yaml",
            "sha256": "452d13bf611075c44258ab0ec19676c75c8ee0975d7fb5ae6b4fe655049542ce",
            "size": 12707
          },
          {
            "path": "ui.xml",
            "sha256": "92e90842134933ca1b737c398b88080253d8dd28dd4fc324f1b1b1c5c57fa6a5",
            "size": 1568
          }
        ],
        "path": "plugins/griefprevention",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Plan for Bukkit"
        ],
        "verification": "upstream-format-fixture",
        "versions": [
          "5.9-SNAPSHOT"
        ]
      },
      "description": "查看 Plan 启用情况、数据库工作状态与事务队列，确认 Web 服务是否已监听。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/plan",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/plan/assets/icon.png",
        "sha256": "bfed94cea967878ac5d986175e4400000c15fb48879f3fcf747c9e24460de912",
        "size": 3856
      },
      "id": "rolithax.plan",
      "license": "AGPL-3.0-only",
      "name": "Plan 玩家分析状态",
      "readme": "plugins/plan/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "bfed94cea967878ac5d986175e4400000c15fb48879f3fcf747c9e24460de912",
            "size": 3856
          },
          {
            "path": "plugin.json",
            "sha256": "3048b7be57249fa1830d4959ee1e295568bb745e83b9a785e4be8b1d35690b21",
            "size": 883
          },
          {
            "path": "rules.yaml",
            "sha256": "1008e0228345630186bcc35a89d635f49f53d0dbcc34e5b54c067bc2b6edeb44",
            "size": 14390
          },
          {
            "path": "ui.xml",
            "sha256": "97a554272347588fb36819e116c8b3e4a5c3dce4477ea255cd8d46a019e39524",
            "size": 1623
          }
        ],
        "path": "plugins/plan",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Purpur"
        ],
        "verification": "upstream-format-fixture",
        "versions": [
          "1.21.11"
        ]
      },
      "description": "查询 5 秒、1 分钟、5 分钟及 15 分钟 TPS，查看监视器记录的 Purpur 版本。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/purpur",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/purpur/assets/icon.png",
        "sha256": "5cee5d097c6695178bed5a55d76aaf68e3ab0c3618695852201cfe6f4ece32e7",
        "size": 4575
      },
      "id": "rolithax.purpur",
      "license": "AGPL-3.0-only",
      "name": "Purpur TPS 与卡顿诊断",
      "readme": "plugins/purpur/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "5cee5d097c6695178bed5a55d76aaf68e3ab0c3618695852201cfe6f4ece32e7",
            "size": 4575
          },
          {
            "path": "plugin.json",
            "sha256": "85f2cff53d06fdf825f6f67fce78d6708d2185103666ee4ad4eef796b852c01b",
            "size": 870
          },
          {
            "path": "rules.yaml",
            "sha256": "033af4b6cce6b66ad6bea1183e99defdab282dbefaa1fbbc0a0186f026701f36",
            "size": 13032
          },
          {
            "path": "ui.xml",
            "sha256": "3bfe5e954ad304bff81f8d58396a5723398f198b000f3312148a5be79ea67718",
            "size": 1448
          }
        ],
        "path": "plugins/purpur",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Paper",
          "Spigot"
        ],
        "plugin": "spark",
        "verification": "upstream-format-fixture",
        "versions": [
          "1.10"
        ]
      },
      "description": "查询服务端 tick 采样和系统、进程的 CPU 使用率。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/spark",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/spark/assets/icon.png",
        "sha256": "93c7e50b66103745cee8121841cd278a60ad42db9e4565444830e7859fcfd34b",
        "size": 3317
      },
      "id": "rolithax.spark",
      "license": "AGPL-3.0-only",
      "name": "spark 负载诊断",
      "readme": "plugins/spark/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "93c7e50b66103745cee8121841cd278a60ad42db9e4565444830e7859fcfd34b",
            "size": 3317
          },
          {
            "path": "plugin.json",
            "sha256": "b58e7f973d3e51a7a89d60571095579ca4a4483fe8dbe9393225d7b9c9b7eb1b",
            "size": 865
          },
          {
            "path": "rules.yaml",
            "sha256": "54ac39b91eab8b0f57f21295d9832df4d5dc90dccfb56d48784b4c81fd35db4c",
            "size": 11783
          },
          {
            "path": "ui.xml",
            "sha256": "e880546de2952473f354a41981880b2ff37aecf4f2ae5346b3d5062d15eab725",
            "size": 1408
          }
        ],
        "path": "plugins/spark",
        "type": "files"
      },
      "version": "1.1.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en"
        ],
        "platforms": [
          "Paper",
          "Spigot",
          "Purpur",
          "Vanilla",
          "Fabric",
          "Forge",
          "NeoForge"
        ],
        "verification": "synthetic-fixture",
        "versions": [
          "1.20.x",
          "1.21.x"
        ]
      },
      "description": "统一查看启动进度、里程碑、检查清单、环境快照、故障建议与在线动态。",
      "engine": "yaml",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/server-pulse",
      "icon": {
        "mediaType": "image/png",
        "path": "plugins/server-pulse/assets/icon.png",
        "sha256": "53845b308979b1625baa69f552077fd10f90d1498e253c039fda1c8ffea41ec9",
        "size": 1607
      },
      "id": "rolithax.server-pulse",
      "license": "AGPL-3.0-only",
      "name": "Server Pulse 启动体检",
      "readme": "plugins/server-pulse/README.md",
      "sdkVersion": 3,
      "source": {
        "files": [
          {
            "path": "assets/icon.png",
            "sha256": "53845b308979b1625baa69f552077fd10f90d1498e253c039fda1c8ffea41ec9",
            "size": 1607
          },
          {
            "path": "plugin.json",
            "sha256": "93793f6369398301aa09bf3537c758a9446de7065a08f8d0f0095a289d711538",
            "size": 991
          },
          {
            "path": "rules.yaml",
            "sha256": "3c96c2d05207eff8875f5fd98ee9f8283e67e5069a7c2c07742c91044c8bcd93",
            "size": 18575
          },
          {
            "path": "ui.xml",
            "sha256": "0e22621a3b3d396d415c534f0ac0d562be67ae09e70612495294f0ef8a6845bb",
            "size": 3068
          }
        ],
        "path": "plugins/server-pulse",
        "type": "files"
      },
      "version": "1.0.0"
    }
  ],
  "schemaVersion": 2
}
```
