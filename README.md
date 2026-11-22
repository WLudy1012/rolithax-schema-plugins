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

“格式覆盖”表示官方源码格式核对与合成样本回放，不等同于每个服务端版本都做过真服测试。插件详情记录具体依据及边界。日志中没有足够信息时保留“等待查询”，不推测服务器状态。

## 开发

使用 [Rolithax Schema SDK](https://github.com/WLudy1012/rolithax-console-sdk) 和 [独立模板](https://github.com/WLudy1012/rolithax-console-plugin-template)。配置 `ROLITHAX_SCHEMA_CLI` 后：

```sh
python ../rolithax-console-sdk/rolithax_schema_sdk.py validate plugins/chunky
python ../rolithax-console-sdk/rolithax_schema_sdk.py replay plugins/chunky plugins/chunky/fixtures/1.5.66-en.log plugins/chunky/fixtures/expected.json
python ../rolithax-console-sdk/rolithax_schema_sdk.py source-index .
python ../rolithax-console-sdk/rolithax_schema_sdk.py source-index . --check
```

当前面板均为可直接下载打包的 YAML 插件。未来加入 Lua 面板时，提供已上传的 ZIP 地址、SHA-256 和字节数。ZIP 保存 `business.lua` 源码及定义，客户端负责安装校验。

CI 在每次提交时检查两个索引的元数据、文件摘要和大小，并使用固定的 Launcher 与 SDK 提交运行原生回放、动作检查和打包。仓库变量 `ROLITHAX_RUNTIME_REF` 和 `ROLITHAX_SDK_REF` 可覆盖这两个提交。

```rolithax-schema-repository
{
  "schemaVersion": 1,
  "id": "rolithax.official",
  "name": "Rolithax 官方插件源",
  "description": "Paper 运行概览、LuckPerms 权限管理与 Chunky 世界预生成。",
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
  "schemaVersion": 2,
  "id": "rolithax.official",
  "name": "Rolithax 官方插件源",
  "description": "Paper 运行概览、LuckPerms 权限管理与 Chunky 世界预生成。",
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
      },
      "sdkVersion": 2,
      "authors": [
        "Rolithax"
      ],
      "license": "AGPL-3.0-only",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/paper",
      "icon": {
        "path": "icons/paper.png",
        "mediaType": "image/png",
        "sha256": "8a4b845e95693722e7d9dc88bc85dede570375e1443465c13f76831cfeb930ca",
        "size": 788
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
      },
      "sdkVersion": 2,
      "authors": [
        "Rolithax"
      ],
      "license": "AGPL-3.0-only",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/luckperms",
      "icon": {
        "path": "icons/luckperms.png",
        "mediaType": "image/png",
        "sha256": "8ec060bb7485c984dae695f68e882910e0ff9a55e05156f2ae49b9434aa98d47",
        "size": 995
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
      },
      "sdkVersion": 2,
      "authors": [
        "Rolithax"
      ],
      "license": "AGPL-3.0-only",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/chunky",
      "icon": {
        "path": "icons/chunky.png",
        "mediaType": "image/png",
        "sha256": "55f7dd685b295b92167b86daa481907758c2658de475171bc3f4bc5b8f29cce4",
        "size": 762
      }
    },
    {
      "id": "rolithax.mcdr-workspace",
      "version": "1.0.0",
      "sdkVersion": 3,
      "engine": "yaml",
      "name": "MCDR 文件工作区",
      "description": "查看 MCDR 配置和插件目录。",
      "authors": [
        "Rolithax"
      ],
      "license": "AGPL-3.0-only",
      "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins/tree/main/plugins/mcdr",
      "icon": {
        "path": "icons/mcdr.png",
        "mediaType": "image/png",
        "sha256": "b2217d6cc0fe2d9d3f0299455e117a0edf867bf403696783f9328b60687f68f4",
        "size": 834
      },
      "readme": "plugins/mcdr/README.md",
      "source": {
        "type": "files",
        "path": "plugins/mcdr",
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
        ]
      }
    }
  ],
  "authors": [
    "Rolithax"
  ],
  "homepage": "https://github.com/WLudy1012/rolithax-schema-plugins",
  "icon": {
    "path": "icons/repository.png",
    "mediaType": "image/png",
    "sha256": "a879e807ccd59e306be791bd42a8e1fca83508a1a260f619b0b3c1511d31632b",
    "size": 990
  }
}
```
