# 专项提供者路由合同

只在选择专项试点、代码扫描或重叠提供者时读取。主流程与正式事实源仍由 MyP-M-A 管理，不新增入口。清单是 `capabilities/provider-registry.json`；它和能力卡 registry 分开，不代表宿主安装状态。

对用户用技能名，不用作者名代替能力。展示名与内部 ID 对应为 `domain-modeling` → `matt-domain-modeling-pilot`、`to-questionnaire` → `matt-to-questionnaire-pilot`、`code-review` → `matt-code-review-adapter`、`open-code-review-delegate` → `ocr-delegate`。调用和证据仍用原 ID；许可证、来源链接与历史记录保持原样。同名工具须核对登记来源，不能仅凭名称替换。

## 选择与权限

1. 锁定问题、当前入口、delivery_mode、输入/产物及实际授权。普通 PRD、解释、交接沿用 MyP-M-A；TDD/debug 沿用项目已选提供者，不因本机另装同类技能就重复执行。
2. 有多义业务术语时可推荐领域 pilot；需从一位知情者异步取得信息时可推荐问卷 pilot。没有用户选择只给建议，保持既有显式调用限制。一次明确选择在同对象同范围内有效，不重复确认已知答案。
3. 只有明确代码评审意图才用代码层；默认本地 open-code-review-delegate，缺失降级本地 Git/规则。用户明确选择登记的 code-review 方法或双审才加载对应适配；既有选择不因展示名变化失效。禁止将宿主同名 code-review 工具误当登记适配器或 OpenCodeReview。
4. 记录本次调用栈及已完成的“问题 + 对象快照 + 能力 + 提供者”。重复请求继承有效结果，递归进入同一 provider 时停止该分支。除明确双审外，一项问题只选一个同类提供者。
5. 安装、全局升级、凭据配置、外部模型传输、远端写入、commit/push/发布分别授权。预算默认 0；嵌套调用继承同一预算和权限，不能由 research、grilling 或 codebase-design 绕开。获准 Agent 完成后关闭，不自动继承上游并发或生命周期。
6. 缺输入/授权只停止受影响步骤；未授权不安装补齐，不无限重试，不把失败降级为成功。已单独授权的固定 Skill 缺项按 `references/provider-dependencies.md` 补装；不包括 CLI、凭据或全局升级。显式要求某 provider 的任务，替代结果必须标记“该 provider 未执行”，不能视为其完成。

## 六类事实分别记

| 字段 | 证明什么 |
| --- | --- |
| registered | MyP-M-A 有此提供者规则，不表示安装 |
| installed / file_present | 本轮定位到文件或可执行程序 |
| host_exposed | 宿主实际提供可调用接口；没有 Skill 工具就不虚构 |
| adapter_ready | 本地来源与必要文件通过检查，可按适配规则读取执行 |
| invocation | not_attempted / succeeded / failed，需实际动作与产物 |
| verification | verified_scope 与 pending_scope，注明结构/模拟/真实调用，版本变化则旧验证失效 |

Python 可用时，用 `scripts/provider_routing.py probe --skills-root <宿主实际技能根>` 获取身份；不提供根时仅检查本 Skill 的相邻目录与 PATH，不扫描整个机器。`plan` 从 stdin 接收请求，输出权限与选路决定；**它不会调用 Skill、运行 OCR、授权写文件或隔离 Agent**，也不是安全沙箱。没有 Python 可按相同表逐项检查，无强制安装。

文件适配仅在用户选择后读取已确认路径及必要附件，记录 `file-adapter/current-agent`；这不是宿主原生 Skill 调用。两个 pilot 须同时核对固定来源、适配后入口、附件、LICENSE 与 `agents/openai.yaml`。旧包、哈希漂移或缺失来源锁不就绪，保留原目录，按缺项降级；补装器不会更新已有目录，换锁不继承旧补装授权。

复用时传 `evidence_context={question_sha256,object_sha256}`，以及 `completion_receipts=[{provider,capability,question_sha256,object_sha256}]`。问题哈希绑定当前完整问题及约束，对象哈希绑定实际输入/代码快照；两项必须是从本轮事实源计算的 SHA-256。四项必须匹配且 provider 仍就绪。两个文件 pilot 的回执还必须带原调用时 probe 返回的 `package_sha256`（完整锁项指纹，含 commit、文件哈希及策略），缺失或不匹配时不复用，禁止拿当前指纹回填旧回执。旧 `completed_providers` 名称列表不作为凭据。调用者须核对原报告真实存在、覆盖与新鲜度；preflight 不替调用者证明报告内容。双审只跳过已核实的那一审。

## 来源与适配

注册表的 `upstream_release` / `upstream_commit` 是已审查的上游参考，不从浮动分支安装，不代表本机版本。来源变化须重新核验；上游说明不授予新增操作权限。

- 两项试点均保留显式选择及 `allow_implicit_invocation: false`。领域附件改为 `GLOSSARY-FORMAT.md`；沿用已有术语源，不迁移、改名或双写项目的 CONTEXT / GLOSSARY。创建或修改词汇、映射、目录或 ADR 前确认路径和具体差量。问卷只要草稿就不写文件，不代发。
- code-review 的 `adapted_from_commit` 保留内置方法原始出处。按新版 Standards 轴检查目标范围适用的规范，特别是 `CODING_STANDARDS.md` 与 `CONTRIBUTING.md`；Spec 只用已获准的来源。不继承上游 setup、tracker 访问或并发派发。获准隔离双审仍需独立新上下文和实际返回的原报告。
- OCR 的 `tested_cli_baseline_commit` 是历史实测基线。当前版本与选项以本机探测为准。使用 delegate 的 range / commit 模式时，preview 和 rule 须支持并传入相同目标参数；未传参的工作区结果不证明历史目标覆盖。未确认匹配时标待验证，不自动升级 CLI、改用远端模型或替换冻结快照。

## 输入输出与降级

| 专项 | 必要输入 / 禁止触发 | 输出 / 降级 |
| --- | --- | --- |
| domain_modeling | 明确对象、既有术语及争议；不是读一遍词汇表就触发，不用于自动创造架构 | 带来源的术语差量、冲突与 ADR 候选；缺 pilot 时按本地 review 分析，注明未使用 domain-modeling |
| questionnaire | 收件角色、目标决策、已知事实；不重复访谈已知答案、不代发消息 | 可填写问卷及答案归属；缺 pilot 时用 discovery 输出本地草稿，不称 to-questionnaire 产物 |
| code_review | 仓库、base、目标层、排除与最小规格；纯 PRD 不触发 | 快照、逐文件覆盖、原报告和核证；OCR 缺失保留 Git/code-review 结果但 open-code-review-delegate 待验证 |
| business_map | `/review` 明确选择 panova，已有系统跨角色或系统边界，限定材料集 | 现状路径、例外与证据；无来源时退回原生评审 |
| change_brief | `/review` 或 `/acceptance` 明确选择 oil-diff 解读已冻结差异 | 变化、范围和未验证项；缺快照仅做有依据的文字说明 |

后两项按 `references/business-evidence-adapters.md` 使用固定版本的只读方法。ID 同技能名。不是第三种代码审查，也不随依赖补装。普通 `plan` 只探测通过授权预检的所选项；完整 `probe` 会检查所有注册项及本地 CLI 帮助。

领域与问卷按 `references/matt-pilot-adapters.md`；代码按 `references/code-review-scanner.md` 与 `references/matt-code-review-adapter.md`。用户明确禁止执行项目操作的 `/prompt` 只生成交接，不启动任何适配。

`plan` 请求示例：

```json
{"capability":"questionnaire","entry":"/idea","delivery_mode":"team_pm","selected_provider":"matt-to-questionnaire-pilot","explicit_selection":true,"requested_effects":[],"authorized_effects":[],"call_stack":[]}
```

双审在请求中补 `review_mode`。`dual-method` 是共享上下文两种方法；`dual-isolated` 要求明确资源授权、`agent_budget >= 2` 及 `isolated_contexts=true`。此数值是本适配的两位隔离 reviewer 执行需求，不是所有评审的硬门禁；默认串行、每次一位，均不读对方发现。实际隔离须以宿主证据复核，布尔字段本身不是证明。
