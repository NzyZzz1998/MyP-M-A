# 2026-12-13 路由来源核对与试点升级

仅更新既有路由。主机安装状态是本轮快照，不作为其他机器的安装指令。未安装新技能或 CLI，未改宿主、代理、凭据、全局锁、插件缓存或授权开关。路由核对本身没有运行上游脚本、外部模型或全量评测，产品行为对照另见[评测历史](evaluation-history.md)。

## 两个受控试点

来源：[mattpocock/skills v1.2.3](https://github.com/mattpocock/skills/tree/6acc160e4e0cd062dbbbd7a1b26ae92855edf07e) → [稳定版 v1.3.2](https://github.com/mattpocock/skills/releases/tag/v1.3.2)，固定 `d1478fcb140db0b93c0c8df17bcfd311844749d0`。两个 tag 对应的提交签名均经 GitHub 验证。另查 [main 快照](https://github.com/mattpocock/skills/tree/8497ce434abe59d36dc159ef47d46b4f84912c4f)，问卷目录相同，领域和代码评审另有未发布变更；选稳定版，不追浮动分支。

先由旧锁及固定上游源码重建，逐字节核对本机与外部备份，含许可证和策略，共 5 + 3 个文件，无本地增删改或链接。新版原文、附件、许可及策略与固定 Git 树核对，安装包按[来源锁](../capabilities/dependency-lock.json)确定性生成。各入口及附件 SHA-256 见[注册表](../capabilities/provider-registry.json)。

| 路由 | 本轮结果 | 权限与兼容性 |
| --- | --- | --- |
| [domain-modeling](https://github.com/mattpocock/skills/tree/d1478fcb140db0b93c0c8df17bcfd311844749d0/skills/engineering/domain-modeling) | 已升级本机 `matt-domain-modeling-pilot`；更新入口、ADR 格式，`CONTEXT-FORMAT.md` 改为 `GLOSSARY-FORMAT.md` | 不继承隐式触发、即时写文件或初始化目录。项目原有术语源不迁移、不双写；确认目标和差量后才能写入。 |
| [to-questionnaire](https://github.com/mattpocock/skills/tree/d1478fcb140db0b93c0c8df17bcfd311844749d0/skills/productivity/to-questionnaire) | 已升级本机 `matt-to-questionnaire-pilot`；上游以措辞调整为主 | 上游禁止模型自行触发；继续用 Codex 显式策略及入口约束。复用已知信息，只要草稿不落盘，覆盖须确认，生成不代发。 |

两个试点均保留原 ID、MIT 许可原文及本机 `allow_implicit_invocation: false` 策略。只改两份入口和两份领域附件。补装器仍默认关闭、仅补缺、先授权；未调用 enable / startup / retry。新锁不继承旧补装授权，已有旧版或定制版不自动覆盖。路由回执新增完整锁项指纹，旧凭据不能回填复用。

## 其他路由

| 对象 | 核对结果与处理 |
| --- | --- |
| [code-review](https://github.com/mattpocock/skills/blob/d1478fcb140db0b93c0c8df17bcfd311844749d0/skills/engineering/code-review/SKILL.md) | 内置方法，上游参考同步 v1.3.2，原适配出处 `49dd158d` 另存。核对适用规范与隔离报告，不继承并行派发、setup、tracker 权限。未安装上游包。 |
| [OCR delegate](https://github.com/alibaba/open-code-review/blob/d924178d2637413fbf924d138922a59a778c2c5a/skills/open-code-review-delegate/SKILL.md) | 上游参考 [v1.14.12](https://github.com/alibaba/open-code-review/releases/tag/v1.14.12)，Apache-2.0。本机 CLI [v1.13.1](https://github.com/alibaba/open-code-review/releases/tag/v1.13.1) / `8eb8334`，官方 Windows amd64 digest 与本机 SHA-256 一致；仅版本、帮助探测，未升级或运行审查。没有安装其原生 Skill。 |
| [webapp-testing、frontend-design](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills) | 无正式 Release，按固定 main 快照核对，两项目录树与本机来源锁一致。前者 6 个文件归一 CRLF 后一致；后者入口 description 有本地差异，保留。均未改写。 |
| 同源办公文件能力 | pdf、docx、xlsx、pptx 的来源锁目录树均已匹配同一快照。pdf 内容一致；后三项入口描述有本地差异，未改。宿主内置文档、表格、演示、PDF 仍由宿主管理。 |
| [Basic Memory](https://github.com/basicmachines-co/basic-memory/tree/51036fbadc850dc1686dcb9c22df76885d153201/skills) | 已装 memory-capture、continue、defrag、notes、reflect、schema、tasks 七项目录锁及正文归一换行后均匹配 v1.1.0。仓库许可 AGPL-3.0；不打包，不改变记忆访问权限。 |
| [diagram-design](https://github.com/cathrynlavery/diagram-design/tree/bba7a08388a2a9f41c1922435d8e54347dd13c4f) | 本机缓存清单 2.6.192 / `8a6398c9`，Skill metadata 2.6；上游所查提交插件清单 2.6.239，MIT。宿主管理，不改缓存，不认定本轮已调用。 |
| [Lieflat Charts](https://github.com/larashero3-dotcom/lieflat-charts/blob/4b4e75bde11cbef44263de769f3705db54bbb277/LICENSE) | 所查技能根未发现，未补装；维持 PolyForm Noncommercial 1.0.0 边界，不复制模板。 |
| 宿主路由 | data-analytics 1.0.15 的 8 个点名入口文件均在；Figma 26.0.0、Computer Use 26.1209.22210 等只查缓存身份。GitHub、部署、协作等接口按当轮权限探测，不当作独立可升级 Skill。Oil 按用户要求排除。 |

## 定向验证与回退

- `scripts` 下 `python -B -m unittest test_provider_dependencies test_provider_routing`：60 项通过。另运行 `scripts/test-provider-routing.ps1`：4 个提供者、4 项反向变异、14 个场景定义通过结构检查，未执行场景模型。
- `provider_dependencies.py check`：两项 installed，网络请求 0。`provider_routing.py probe`：两项 adapter_ready，host_exposed 未确认、invocation 未尝试。按新锁及官方固定原文重建并回读 8/8 文件一致。
- 同一请求分别指向旧备份与当前安装：旧包 degraded；新包未选择 suggested，显式选择 ready，缺指纹或旧指纹不复用，匹配指纹、问题及对象才 reuse，未授权写入 blocked。仅为预检，不证明真实任务完成。
- 仓库外备份目录 `mypm-routing-20261213-9bf21c`：`old/` 是两个原安装，`mypm/` 是原清单、路由文档、脚本与测试，`old-source/`、`stable/` 为固定源。回退前先按 `inventory.json` 核对当前文件；若已有后续改动则停止覆盖。保留现目录，成套恢复旧试点及同版路由文件，避免混用新旧附件与清单，再重跑 check、probe 与定向测试。

## 后续核验

- [工具选择](../references/tooling.md)按宿主实际发现结果判断图表能力，移除过期缓存版本。同步[试点适配](../references/matt-pilot-adapters.md)的词表说明；代码审查的旧提交保留为原适配出处。
- [审查快照](../scripts/review_snapshot.py)对已提交目标显式传递起止提交；不能表达独立暂存层时标记规则未核实。工作区、历史提交、暂存区的覆盖不能互换。回退适配时同步回退对应测试和[审查说明](../references/code-review-scanner.md)，旧工具未证明覆盖的范围仍保持未验证。
- 路由、依赖、审查快照三个单测模块合跑 100 项通过，包含前述 60 项。另用本机 CLI 在本仓库从 `48f8d3d` 到当时 HEAD 的 3 个文档与展示文件上核验历史取规，3 项均加载。该命令只取规则，`review_performed=false`，不算完成代码审查或业务验收。
