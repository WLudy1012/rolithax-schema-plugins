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

## SDK 3 社区常用面板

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
  "schemaVersion": 1,
  "id": "rolithax.official",
  "name": "Rolithax 官方插件源",
  "description": "服务端运行、权限、世界、地图、网络代理和监控面板。",
  "plugins": [
    {
      "id": "rolithax.paper-overview",
      "version": "1.0.0",
      "name": "Paper 运行概览",
      "description": "启动状态、在线玩家与最近进出记录。",
      "engine": "yaml",
      "readme": "plugins/paper/README.md",
      "compatibility": {
        "platforms": [
          "Paper",
          "Spigot"
        ],
        "versions": [
          "1.20.x",
          "1.21.x"
        ],
        "locales": [
          "en"
        ],
        "verification": "synthetic-fixture"
      },
      "source": {
        "type": "files",
        "path": "plugins/paper",
        "files": [
          {
            "path": "plugin.json",
            "sha256": "e03b61bb22eca5c52958f156f39e902d6013b13b1a39ce75ab0948a40530644a",
            "size": 437
          },
          {
            "path": "rules.yaml",
            "sha256": "cb48f1d7bc1b2b9658c20da39d153ff0d4326f343aeb655719d9eda70d7fe805",
            "size": 916
          },
          {
            "path": "ui.xml",
            "sha256": "11373c63af938295f9abe8750ebcb4ec7c91cc1fdc645e859d6feda51d038fb1",
            "size": 655
          }
        ]
      }
    },
    {
      "id": "rolithax.luckperms",
      "version": "1.0.0",
      "name": "LuckPerms 权限管理",
      "description": "查看插件和玩家信息、查询权限组并管理继承关系。",
      "engine": "yaml",
      "readme": "plugins/luckperms/README.md",
      "compatibility": {
        "plugin": "LuckPerms",
        "versions": [
          "5.4.x",
          "5.5.x"
        ],
        "locales": [
          "en"
        ],
        "verification": "upstream-format-fixture"
      },
      "source": {
        "type": "files",
        "path": "plugins/luckperms",
        "files": [
          {
            "path": "plugin.json",
            "sha256": "da9ea7c44e5ba3c3811ce1ea7e1376b3d7572e2088d8f365a81e321339f2e97f",
            "size": 433
          },
          {
            "path": "rules.yaml",
            "sha256": "9cf33df8c95a3e534df0c3e901563bdc5d459634a2bfe56b2cdd89d5c4913fcb",
            "size": 1038
          },
          {
            "path": "ui.xml",
            "sha256": "b61b05a36a6198c10830c8e5d1ad7dec20c8eba2104e5f335c77cbf834ad86b8",
            "size": 1707
          }
        ]
      }
    },
    {
      "id": "rolithax.chunky",
      "version": "1.0.0",
      "name": "Chunky 世界预生成",
      "description": "查询中英文任务进度、暂停继续任务并配置生成范围。",
      "engine": "yaml",
      "readme": "plugins/chunky/README.md",
      "compatibility": {
        "plugin": "Chunky",
        "versions": [
          "1.4.x",
          "1.5.x"
        ],
        "locales": [
          "en",
          "zh_CN"
        ],
        "verification": "upstream-format-fixture"
      },
      "source": {
        "type": "files",
        "path": "plugins/chunky",
        "files": [
          {
            "path": "plugin.json",
            "sha256": "32118ff5031c86d91a986e04f17fec9177856e39a4cd795b78288f02e6aefff4",
            "size": 445
          },
          {
            "path": "rules.yaml",
            "sha256": "7b18e36ce83d52a55ab782f20f16a7ad5e246d8da725cd3dfe6ab679dfeffed5",
            "size": 2740
          },
          {
            "path": "ui.xml",
            "sha256": "d367599654c740f7d86bb85831d1c27f0ab9d310e9d02055e556812a93dc8c3e",
            "size": 1637
          }
        ]
      }
    }
  ]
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
            "sha256": "e03b61bb22eca5c52958f156f39e902d6013b13b1a39ce75ab0948a40530644a",
            "size": 437
          },
          {
            "path": "rules.yaml",
            "sha256": "cb48f1d7bc1b2b9658c20da39d153ff0d4326f343aeb655719d9eda70d7fe805",
            "size": 916
          },
          {
            "path": "ui.xml",
            "sha256": "11373c63af938295f9abe8750ebcb4ec7c91cc1fdc645e859d6feda51d038fb1",
            "size": 655
          }
        ],
        "path": "plugins/paper",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "da9ea7c44e5ba3c3811ce1ea7e1376b3d7572e2088d8f365a81e321339f2e97f",
            "size": 433
          },
          {
            "path": "rules.yaml",
            "sha256": "9cf33df8c95a3e534df0c3e901563bdc5d459634a2bfe56b2cdd89d5c4913fcb",
            "size": 1038
          },
          {
            "path": "ui.xml",
            "sha256": "b61b05a36a6198c10830c8e5d1ad7dec20c8eba2104e5f335c77cbf834ad86b8",
            "size": 1707
          }
        ],
        "path": "plugins/luckperms",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "32118ff5031c86d91a986e04f17fec9177856e39a4cd795b78288f02e6aefff4",
            "size": 445
          },
          {
            "path": "rules.yaml",
            "sha256": "7b18e36ce83d52a55ab782f20f16a7ad5e246d8da725cd3dfe6ab679dfeffed5",
            "size": 2740
          },
          {
            "path": "ui.xml",
            "sha256": "d367599654c740f7d86bb85831d1c27f0ab9d310e9d02055e556812a93dc8c3e",
            "size": 1637
          }
        ],
        "path": "plugins/chunky",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "1c71365c0898a90a8fba67b9e1152e26dd6166be72e66af557ab932292ea2a17",
            "size": 845
          },
          {
            "path": "rules.yaml",
            "sha256": "b2dadf55f5c9721a264f0ba65cf71d335d52fe39c01e81055d7d7cd026f1ffa9",
            "size": 9
          },
          {
            "path": "ui.xml",
            "sha256": "d4adf17dd3fbf29b31a0af1e6dea2d0db4620ac5dd5c8cc1da3e2fbe5905b510",
            "size": 339
          }
        ],
        "path": "plugins/mcdr",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "b763d926ab0d0644a3e803ccb740f125950535733ab4220dc5f08ed81a1b9440",
            "size": 903
          },
          {
            "path": "rules.yaml",
            "sha256": "c7b2ba7dfbf9e51c15435cf3a7c28ab7f5ca8c0c487ed2ed7cf823fbe5dcdf63",
            "size": 894
          },
          {
            "path": "ui.xml",
            "sha256": "e5db0efdab01a95175fd862d4fb669c682da4bb4e908ea2b237c2b39691d302a",
            "size": 608
          }
        ],
        "path": "plugins/bungeecord",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "1d7f8a6ed81d062c3ef764a364b3d8b85f9949f2d2a5b1fc5fbebbfafc9e98dc",
            "size": 891
          },
          {
            "path": "rules.yaml",
            "sha256": "6bfc1d0c14859c96b22c8f5960d9e5fd1c95f4ccf734c92cbd29ed22e05a859a",
            "size": 1059
          },
          {
            "path": "ui.xml",
            "sha256": "03b60ea5450f9c7abe7e0a479f04e2413fbfeaeb6492ce1c8b086f3ab4c52aaf",
            "size": 635
          }
        ],
        "path": "plugins/coreprotect",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "fbc39089f2b5679724f899f8122e24acd0b35278c0f4f254a6e860a42993cbc1",
            "size": 896
          },
          {
            "path": "rules.yaml",
            "sha256": "4832b994f07c694d071e399be1629bbb8d2063ef12ae227009f730ac9983620a",
            "size": 534
          },
          {
            "path": "ui.xml",
            "sha256": "da038efcfa0e64918be0c199554fc708c9343d54d41887c784299f11a0e5dabf",
            "size": 677
          }
        ],
        "path": "plugins/essentialsx",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "28d811623714edac6d0913a4ab3db9e69418c4a1da323e020e93623e277a4942",
            "size": 877
          },
          {
            "path": "rules.yaml",
            "sha256": "23dd0ff8d537088082c07c9b87bb79abe813f24463ca638e08ea9d7321f6b92a",
            "size": 1662
          },
          {
            "path": "ui.xml",
            "sha256": "9adc3e43f20e298fc666ab49e4313596805ee6256e2279ff116e4d52ac2c8106",
            "size": 838
          }
        ],
        "path": "plugins/fabric",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "9005c6b3013c08cbe8a4bfd893c8958e93706a8f49594eed4f2bccd781281e7b",
            "size": 878
          },
          {
            "path": "rules.yaml",
            "sha256": "dd0da76ad8b66cebf6257f64ecd18246ab678d75f103f2baec1d88095add5eea",
            "size": 1257
          },
          {
            "path": "ui.xml",
            "sha256": "870f8f6c3b1dd1dc8a64b0259f8aa0b6546ead77b5b404b6b9bd26813bf1a8ad",
            "size": 735
          }
        ],
        "path": "plugins/forge",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "a329c87800a575eb919f829ba2135fb0465454789bdfb9961e3671b89a1515fc",
            "size": 921
          },
          {
            "path": "rules.yaml",
            "sha256": "34765cd3f4df560c2abf6fd3a12287583a61d5fba4a1dd2171b55b346660b4e7",
            "size": 2579
          },
          {
            "path": "ui.xml",
            "sha256": "f7382b94f676ead4abf9a76550af589213f67f3cb47e171c8067c39aa66a7258",
            "size": 647
          }
        ],
        "path": "plugins/geyser",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "e94fc9919339e8462a2cd75622aba403673c1e9d5dfaf6a0da54257f0521c5af",
            "size": 899
          },
          {
            "path": "rules.yaml",
            "sha256": "eb5b21eb31375b3e6520782a65ee5c125086a84912a63c40a416aa65570d25f8",
            "size": 1356
          },
          {
            "path": "ui.xml",
            "sha256": "9e40dde6b99e5e0c8b9bedf26a60bbc1d640be4d7fc48bf2694c17cfa21113ee",
            "size": 777
          }
        ],
        "path": "plugins/neoforge",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "15044ffd8d4bc5c9fef7a42f753653d666a6a641f306dda75a31fe8afbb64e8e",
            "size": 868
          },
          {
            "path": "rules.yaml",
            "sha256": "414afe19d4521c4d995e3f6f96f5910a3772e69c7afa9307a3e118e5985ebebc",
            "size": 1457
          },
          {
            "path": "ui.xml",
            "sha256": "7661d7cfc268943a03626dd2a057c04b552ac21d83fbbb4a93a05ac3efddd546",
            "size": 960
          }
        ],
        "path": "plugins/vanilla",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "cc7534a49d0a47fe3f5271125e171135f33c72ce67b2737764fc0c332690f850",
            "size": 894
          },
          {
            "path": "rules.yaml",
            "sha256": "28ecbab28aea799f9299898fe1ce656aaa3446f13d2b7f1a2836fbe1741dfd5a",
            "size": 1159
          },
          {
            "path": "ui.xml",
            "sha256": "9ae2a7837c7d471913560eb7cfb1e27418891ac9c0acd85f051c247009476cc5",
            "size": 607
          }
        ],
        "path": "plugins/velocity",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "49c8a536de78ed57d9324dd92bebfe7360c3ff74d3c43dbd237ca2bfe0575865",
            "size": 888
          },
          {
            "path": "rules.yaml",
            "sha256": "44f31958d1d8b14d7e79af68c6a7e1af3ba994f2732337d3d8d0e37d5d15c856",
            "size": 948
          },
          {
            "path": "ui.xml",
            "sha256": "d348d271b65c8085d515b7cac190012e9a3c3fe996c3b0e8c93571fecc776a4a",
            "size": 577
          }
        ],
        "path": "plugins/viaversion",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "3bdf6dc98dd1dc4473ea5891dc4ef2c318c1793e275aab642d5e233390e93178",
            "size": 892
          },
          {
            "path": "rules.yaml",
            "sha256": "9143182f9c959d517b83b228c40b4f3da21612aa909b86c4067f387295af1586",
            "size": 770
          },
          {
            "path": "ui.xml",
            "sha256": "ac1830ff9562ea56752dd344292eba053be48c068f235a77906747593e9a8e70",
            "size": 900
          }
        ],
        "path": "plugins/worldedit",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "cbe22cda77b122f4159564760abe118dc65d495038b5fb9683d0f17e513ff4fd",
            "size": 895
          },
          {
            "path": "rules.yaml",
            "sha256": "6e7dc99bc22b51c8a33a128963b01341472178e686c7e85dcc716b771652b86b",
            "size": 697
          },
          {
            "path": "ui.xml",
            "sha256": "6f179f341d3ebf33cfcdfd27fc858a0cb41e77c8ffe4200373dd583dc064c096",
            "size": 844
          }
        ],
        "path": "plugins/worldguard",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "44575fc08d71c22680be3fef55e6c339069a71a13dd02ef092ecc219f5ce1072",
            "size": 870
          },
          {
            "path": "rules.yaml",
            "sha256": "cf6f47dd8d00176925874550edc973e079b6eb1bec200adc1463800dca8cb86f",
            "size": 1670
          },
          {
            "path": "ui.xml",
            "sha256": "2bffa90b053f6a659ed14ae022b2d43d75252bb64021fae935c948fa41ca0bd6",
            "size": 652
          }
        ],
        "path": "plugins/bluemap",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "16f8f7a4e0781ece6e86e341b8a504f598d48c3e87f2228f1ff53ebba1549908",
            "size": 888
          },
          {
            "path": "rules.yaml",
            "sha256": "c8ca34ced268ef24488ddf369f3993d6f29c4abcb195e753f2c51687d0f92373",
            "size": 1476
          },
          {
            "path": "ui.xml",
            "sha256": "e1e76f586336f9d85ee88c6061894ca09467f9c581f11bf8fc7f53e7c35ca958",
            "size": 606
          }
        ],
        "path": "plugins/discordsrv",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "7a0615e69f33c0b1ad08db28d8bf15603de4b7b7b0eb2738f5e4ce347c2667bb",
            "size": 886
          },
          {
            "path": "rules.yaml",
            "sha256": "b0c71fefa45913001827925eedadb433187341bf418dc0badc866ada673a1b9b",
            "size": 5358
          },
          {
            "path": "ui.xml",
            "sha256": "d9f82f1d5c2b918cdd58675640a9eeb93be3ea8329aad19968c1b56f8ce10257",
            "size": 745
          }
        ],
        "path": "plugins/dynmap",
        "type": "files"
      },
      "version": "1.0.0"
    },
    {
      "authors": [
        "Rolithax"
      ],
      "compatibility": {
        "locales": [
          "en_US"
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
            "sha256": "8a1e75e5fdfdd23358f64f2fd050103059397a2fd81560134d2c6eedd458a5b2",
            "size": 877
          },
          {
            "path": "rules.yaml",
            "sha256": "274d7fb299447457e41077004e93ca280e38ad362b3d1a9c9e122457d99eadfb",
            "size": 915
          },
          {
            "path": "ui.xml",
            "sha256": "17222616afcbac8ffca657e9abf0f9bd4eddf46be85b4c71aceea5c2757199a3",
            "size": 456
          }
        ],
        "path": "plugins/floodgate",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "0605826c9bfcce7b07155ce81987e1fa2b6d13879d1f9319175a307ade38d3ea",
            "size": 917
          },
          {
            "path": "rules.yaml",
            "sha256": "53192cdc2f7f6a58e65be99a2509fca130e4018530ccbf63cc3c35120857fce1",
            "size": 1523
          },
          {
            "path": "ui.xml",
            "sha256": "7ff07d3b9805db202f32e005ce5c620c93781329fa9cb57aa00445c7f584c3a1",
            "size": 808
          }
        ],
        "path": "plugins/griefprevention",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "96a3268172ae791952e9f2d5a92bb1f01bddae0de104a7c2718692f6688f43fc",
            "size": 883
          },
          {
            "path": "rules.yaml",
            "sha256": "459d76314a3198bc888ce9978b35acd771f4257c315906eadee99c8a892cd048",
            "size": 1511
          },
          {
            "path": "ui.xml",
            "sha256": "c2dbfa86fa6382adcdb9cd593c7c2019f62160597516de9e0ce8f4d8be11730a",
            "size": 639
          }
        ],
        "path": "plugins/plan",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "fe1571994f6765d59d5db6adef990b36bd579251d7ed68c1a1a030b1ce8bad0a",
            "size": 870
          },
          {
            "path": "rules.yaml",
            "sha256": "e467aa334387b37aa72d6f21f040d133394a8f7f357c0009dd26ccaa61d8bdeb",
            "size": 486
          },
          {
            "path": "ui.xml",
            "sha256": "cb3cacee62ade3e471cad739642221e1c364cf78cca74364807007a45e3440bc",
            "size": 503
          }
        ],
        "path": "plugins/purpur",
        "type": "files"
      },
      "version": "1.0.0"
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
            "sha256": "54e9225b488119b2d893def8de29277e2c2a34daf8e4f0647c0758726aa9a52c",
            "size": 865
          },
          {
            "path": "rules.yaml",
            "sha256": "6f4aa54bfa453db798a3b3888f048f4116b36e106c3ee33bac3f3dcd40ad0563",
            "size": 584
          },
          {
            "path": "ui.xml",
            "sha256": "358eebd91f32b677ad8c8676e877d43c28c50b6454be8d4ea92008ba451d6b16",
            "size": 648
          }
        ],
        "path": "plugins/spark",
        "type": "files"
      },
      "version": "1.0.0"
    }
  ],
  "schemaVersion": 2
}
```
