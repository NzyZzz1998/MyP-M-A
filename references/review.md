# `/review` 入口工作流

`/review` 建立对象地图，再找有证据的候选问题；按材料选 project、page、prd、implementation 或 release readiness 主通路。

按需读取 `work-mode-boundary.md`。`team_pm` 聚焦产品、流程、模块职责和协作风险；代码/架构发现只形成工程核验问题，不直接替研发做方案。仅在明确 implementation review、代码瘦身或同一 Agent 承接时展开代码建议。
<!-- contract:work-mode-review-boundary -->

## 不可省略合同
<!-- contract:review-core-output -->
<!-- contract:review-route-and-visual -->
<!-- contract:review-slimming-evidence -->
<!-- contract:review-evidence-handoff -->
<!-- contract:review-finding-evidence-source -->
<!-- contract:review-relation-evidence-state -->
<!-- contract:review-explicit-idea-candidates -->
<!-- contract:review-default-handoff -->
<!-- contract:review-code-scanner-layer -->
<!-- contract:review-strategy-consistency -->

- 首个非空行必须是 `入口判断：/review`，前面不放标题；随后写主/辅助通路、范围与证据来源。用一句话明列用户排除的范围，不为这些领域另设章节或建议。
- 先画运转脉络，再列发现。Project Review 必须有关系图，page 给结构/流程；正式图解按 `visual-delivery.md`，否则用 Mermaid/待取证图。
- 发现使用 `已确认 / 推断 / 待确认 / 主观判断` 并给 locator；未读取、未运行、过期或缺失的证据不能写成实证。主图只画确认边，未证实对象/边进入待确认；假设取证草图用虚线并逐边写核验。
- 覆盖清单不证明执行通过。报告和摘要中每个“通过”都要能对应到该对象的结果记录；有记录就按其范围和实际结果写，不能从相邻检查通过推断整组已跑，也不把缺记录写成未执行。
- 完整 Project Review 有具体现象时单列进入 `/idea` 的候选 ID 与最小验证；没有时明确“当前未形成可证候选点”。Review 不自动升级为 PRD。
- 接手摘要最多 5 条：对象/阶段、事实源、稳定结论、阻塞、下一步。
- 建议闭合负责人角色、输入、产物、验证/停止和回写；只保留真实阻塞未知，不冒充已批准阈值。
- 有条件的修改授权先核对条件。能说明对指定目标的实际改进且约束不变，就按授权最小修改并回读；否则保留原文并说明。未要求润色时，不以排版或注释代替优化。
- 代码瘦身核对调用方、动态入口/资源/反射、配置、测试、日志和平台行为；有摩擦证据才给最小调整、验证与独立回退，否则待确认。
- 意图文档、实现和测试并存时加载 `intent-implementation-audit.md`，分开记录实现偏离、文档过期、未验证和待确认。
- 核对指标、埋点或任务日志的统计口径时按需读 `data-analysis.md`；只改一句结论时也核对数字来源，不附加整套统计表。
- implementation 已锁定 diff/commit/range 且扫描器可用时加载 `code-review-scanner.md`：MyP-M-A 定范围，扫描器产候选，再按可达性、保护条件、测试/复现和需求影响闭环；私有源码外发先授权。
- 战略承诺与产品现状并存时加载 `strategy-gtm.md`；宣传不能替代采用、支付或留存证据。

## 选择通路

明确选择 panova 梳理现状或 oil-diff 解读变更时读 `references/external-provider-routing.md`。材料已足够时不重复建图。

| 线索 | 主通路 | 核心判断 | 常见去向 |
| --- | --- | --- | --- |
| 仓库、README、配置、日志 | project | 定位、阶段、核心路径、模块/数据/状态、体验与维护债 | `/idea`、治理、`/acceptance` |
| 截图、页面、原型、交互 | page | 信息层级、流程、控件、状态、可用性和视觉密度 | `/idea`、`/prd` |
| PRD、故事、验收、路线图 | prd | 目标、范围、影响、表达物、数据和可验收性 | 修 PRD、补问题 |
| 代码、diff、测试、复现 | implementation | 意图符合、边界、异常、测试、日志和维护性 | bugfix、技术债、补证 |
| tag、包、checksum、状态文档 | release readiness | 版本事实、门禁、文档、剩余验收和回滚 | `/acceptance`、文档治理 |

多条命中按决策选路：复盘系统架构、瘦身或核查运行机制与验证可靠性，用 project 主、implementation 辅；只有材料时审机制与证据边界，不宣称检查过源码。只审代码时反转；出现版本号不等于用户要做发布判断。

## 执行

1. **锁定对象**：项目/页面/版本、阶段、范围、正式路径和证据。列出实际文件、日志、截图、工具与命令；未执行写原因并降级。
2. **建立地图**：按对象选择关系。涉及审批、版本治理或放行时，图中画到决策点：哪些结果支撑哪项决定、谁能决定、当前停在哪一步。只画有依据的关系，未知处标待核，不用一串模块代替流程。
   - 产品：用户、目标、场景、成功标准、产品线/版本边界。
   - 工程：入口、模块、所有权、数据/配置/状态、依赖、日志、发布/恢复。
   - 领域：对象、角色、动作、状态、不变量、术语冲突和待确认 ADR。
   - 存量变更：追到谁能从哪些入口改变同一对象、哪个结果被下游读取。区分当前资料与历史快照、界面提示与实际拦截；入口同名不足以证明共用规则。跨端按同一用户目标核对，保留有依据的原生差异。
   冻结边 ID；复合事实拆成一边一 ID，不省中介。图/表按 ID 对应，每行一条边和独立 locator，禁“同上/汇总”；推断边给核验，不虚构实现。
3. **按需加深**：用户明确要求深入时加载 `deep-review.md`，按对象选择 3～6 个根因维度；不填充无关领域。
4. **形成主发现表**，每个发现只完整表达一次：

| ID | 现象 | 严重度 | 证据状态与来源 | 影响 | 最小验证/调整 | 去向 |
| --- | --- | --- | --- | --- | --- | --- |

严重度使用 Blocker、Major、Minor、Suggestion；价值和排期交给 `/idea` 或 `/prd`。

5. **分流**：事实文档/CI/状态直接治理；价值未知进 `/idea`；范围已定进 `/prd`；实现/产物进 `/acceptance`；缺陷进 bugfix/dev log。候选超过 2 个建需求池。

## 通路补充

- **Project**：多租户核对上下文、资源归属与跨租户拒绝；queue/worker 核对状态、积压、重试/死信、关联 ID、日志与指标。
- **Page**：覆盖入口到出口、保存/取消/关闭/返回、正常/禁用/加载/空/错误、窄屏和产品气质。
- **PRD**：覆盖证据、范围/非目标、影响、原型或等价表达物、数据、异常、验收、指标/日志和开放问题。
- **Implementation**：覆盖意图、主链路、异常/回滚/兼容、配置/数据、测试/人工验收、日志和隐式依赖；静态无调用不能证明不存在。
- **Release Readiness**：核对 Git、产物/manifest/checksum、状态文档、限制和回滚；需运行证据转 `/acceptance`。

## 输出

若另给行动清单，逐项回查正文和原约束：固定必做项与变更追加项同时保留，不把局部试点当作全部必验范围。未变的集合直接引用原定义。

落盘读 `templates/review-report-template.md`。完整 Project Review 保留证据、主图、逐节点/逐边映射、发现、`/idea` 候选和摘要；已交付完整文件时聊天只给主要结论、关键定位和文件链接，不重复整份报告。无文件则在聊天保留必要结构。发送前检查完整交付物的入口首行、Mermaid N-ID/E-ID、节点/边集合相等及每项独立 locator；禁“同上/汇总”，失败先重写。
