# MyP-M-A 评测说明

先分清三件事：**有没有拿到有效回答，产品判断对不对，承诺的操作有没有证据。** 稳定集和挑战集分别报告，路由预测、专项探针和工具集成单列，不混合计算总分。
<!-- contract:separate-eval-scores -->
<!-- contract:eval-execution-isolation -->
<!-- contract:eval-release-panel-lifecycle -->

版本结果、证据边界和清理记录统一保存在 `notes/evaluation-history.md`。本目录只保留可重复执行的用例、附件和操作说明。

## 新一轮怎样评

1. **先锁比较对象。** 记录运行时快照、题库索引、授权范围、模型及强度、环境、采样次数、评分协议和超时档位。治理改动用确定性测试，行为改动按下方 T0～T5 选择；有问题的小样本优先配“同一材料只改变一个决定”的反例，再换领域验证。不要把追加复验当作原样本重试。
2. **再收证据。** 每次尝试独立目录、独立 run_id，先保存输入和原始附件，逐轮留快照，再保留回答与回执。执行者不读判据、后续题、过往回答或其他项目。生成有效的短答没有字数下限；空白、占位符或坏格式不代表业务答错。结构有效不等于语义有效，答得不好不允许重试刷分。
3. **最后独立判定。** 用原始题面和本次冻结的逐项要求盲评。先看正确性、事实保真、证据和完整性，再看清晰度及可执行性。语义等价即可，不要求命中固定措辞；只有明确交付格式才单独判格式。相同语言要求在不同题出现不是新能力，不按检查项总数给不同题或版本加权。

| 判定 | 适用边界 | 后续 |
| --- | --- | --- |
| pass | 预期与可验证的实际结果吻合 | 引用正文、产物或工具有效返回 |
| fail | 有反证，或完整交付物确实漏了明确要求 | 引用矛盾处，或定位查遍的交付范围和缺项 |
| unverified | 缺回执、缺渲染、无法判断是否执行 | 说清缺什么，补证再判，不能按失败或通过折算 |
| disputed | 判据与材料冲突、边界含混或复核者分歧 | 记录两种解读，独立裁决；改判据后另立批次 |

每题交齐全部判定，逐项写理由。汇报计划数、尝试数、有效返回数、逐题全通过数、含失败的题及未决清单；混合状态同时保留，不能重复计题。硬门禁有失败不能用其他维度抵扣；关键证据未齐或判据未决不能签通过。速度、重试和篇幅独立观察。不同批次只比较协议一致且双方均有效的共同样本，同时展示各自完整分母、未配对数与原因。

**判据之外再看一遍原需求。** 留意数字越界、事实误判、擅改范围和交付给错对象。评分表顶层可另填 `extra_review`，每项含 `dimension`、`status`（fail / unverified / disputed / observation）、`quote` 与 `reason`。缺省表示未查，空数组才表示已查无发现。该清单不追加到本批分母；实质错误仍需处理，关键争议未决不能只凭原断言全过签字。需要新判据时另开对照题，保留旧回答与原判。

### 执行账本与对比

当前索引 v2：**194 项正式资产**（160 项稳定与挑战、34 题描述触发）加 **68 项补充**。全收集共 262 项，其中 253 道模型题、9 项独立集成。1,546 条文字检查和 34 个布尔标签是判据清单，不是 1,580 个等权得分点。实际分母由命令生成，不把这里的数量当作固定门槛。

v0.45 追加[产品与工程专项](v045-quality-cases.json)：Q01～Q08 为判断题、策略探针和逐轮任务，Q09/Q10 分别由路由和快照测试提供集成证据。正式资产不变。历史 252 项与新索引分开；跨版只配对题面、附件与判据一致的项目，不把专项或旧成绩回填到新候选。[当前版本证据](current-release-evidence.json)对应 v0.46.0，另存 [v0.45.0](release-evidence-v045.json) 和 [v0.44.0](release-evidence-v044.json) 的原发布口径。技术验收与[版本决定](../notes/v0.46-requirements-validation.md#18-版本决定)分别记录。

```powershell
python -B scripts/evaluation_collection.py check
python -B scripts/test_evaluation_collection.py
python -B scripts/evaluation_verdict.py compare --previous "$old/evaluation-collection-index.json" --previous-config "$old/evaluation-collection.json"
```

`$old` 指冻结的旧版 evals 目录。`aligned` 仅表示题目 ID、输入（含附件和后续轮次）、判据、分层与证据要求一致，不保证同模型、同运行时、同评分协议。新增、移除、变更单列；缺旧证据定义或集成项记 `needs_review`。旧配置可选，只有原始文件哈希吻合才读取。旧版触发判据用空数组记账，不可推断标签一致；新索引按布尔标签计算指纹，执行侧不展示标签或判据指纹。

### 判定校准

改评分口径时先检查评分者是否能分辨七类反例：必要验证与新增义务、缺证与未执行、风险接受与汇总权、修订后仍生效的矛盾、停止与条件性重开、单向条件与反向禁令、替换条款与未变义务。规则统一维护在 [评测政策](evaluation-policy.json) 的 `scoring_policy.item_review.decision_boundaries`，两条盲评流程共用，不能据此增加业务判据。

[进度校准](decision-calibration.json)覆盖未说明执行、明确未执行、已执行未报结果和已报结果但未附记录（C2、C11～C13）。按对象与版本分别核对来源陈述、所见记录和本轮复核；引言、表注和交接结论也要查。只求验收条款时，不要求另报进度。短例校准不计入行为回归。

[验收校准](decision-calibration.json)用 C14～C17 区分必要结果、已批告知与额外体验建议。先核对文中的每个独立否决条件，再拿一条必验结果的反例去找修正和复验动作。可共用处置，不要求逐行重复；另有明确暂停、恢复或补偿要求时仍须按触发条件保留。

**专项边界（C18～C24）。** 分开评判是否如实核对已有反馈、是否凭空要求新增通知。题面未要求反馈、检查项另查一致性时，核查覆盖单列，不由此推断功能未交付。只在真实设备操作范围内核查实操依据，接受已有有效证据。确认方案已获批时，分别查明批准人、执行人和生效顺序是否有来源；不把建议步骤当成硬性时序。见[正反例](decision-calibration.json)。

```powershell
python -B scripts/evaluation_verdict.py calibration-packet
python -B scripts/evaluation_verdict.py calibration-check --form "$out/calibration-result.json"
```

只把第一条命令产生的匿名包交给独立评分者。按包内约定返回 JSON，控制器用第二条命令与[校准答案键](decision-calibration.json)核对，勿把原文件随包交给评分者。错判、漏判、重复编号、非布尔值或缺理由均返回非零。先复核争议再解读新成绩；校准项数按当次冻结的答案键计算（每组两项），与历史记录分开，不是新增正式题，也不证明评分者在复杂题上总能判断正确。

正式 PRD 的修订题，要把改动并回底稿再判。对照验收目标和用例，核对明确例外及未改的失败路径。成对题只改变一个决定时，其他相同分支的相反判定应定位原文复核；记录漏判或争议，不直接改写本轮分数。

新布尔盲评清单 v2 在回填前核对输入文件指纹，记录共用规则文本指纹；v1 仍可读，但不能补认新规则。逐项账本另存整套复核政策指纹，两种指纹不可直接互比。旧分保留；新旧版本对照需要相同的题面和判法，单列有歧义的题与实际答错的题。

### 条件变更的路径复核

仅在局部修订、对照题判定不一致或怀疑漏判时使用。独立于正式评分，不默认增加所有任务成本。先从用户批准的规则确定结果和相邻路径，冻结同一版本的原答及判据。例如，旧规则离开回目录，现仅批准保存成功后离开回详情：

```json
{
  "outcomes": ["目录", "详情"],
  "paths": [
    {"id": "A", "scenario": "未保存直接退出", "expected": "目录"},
    {"id": "B", "scenario": "只尝试保存一次且失败，随后退出", "expected": "目录"},
    {"id": "C", "scenario": "保存成功后退出", "expected": "详情"}
  ]
}
```

```powershell
python -B -X utf8 scripts/evaluation_verdict.py branch-packet --spec "$out/spec.json" --answer "$out/response.md"
python -B -X utf8 scripts/evaluation_verdict.py branch-check --spec "$out/spec.json" --answer "$out/response.md" --form "$out/observations.json"
```

只发第一条命令的匿名输出。提取者按文稿推演，返回逐场景的结果、原文行号和理由，不看答案键、旧分或版本。第二条命令检查场景覆盖、引文地址与结果，保留输入指纹、错项和未决项。错误、未决或无效输入返回非零。复核者须核对引文是否真的支持判断；脚本不验证语义或实际运行。原约定未决定的分支不预设答案。结论与原判不一致时查原文并单列，不替换分数或增大分母。

### 逐项复核

```powershell
python -B scripts/evaluation_collection.py prepare --case challenge:CH-06 --output $run
python -B scripts/evaluation_collection.py start --output $run
# 控制器将 task.json 的 execution_context 原样交给执行者，再逐轮给题面和材料。
# 保存回答到 response.md；文件题逐轮 checkpoint，按下文保存获准导出的回执。
python -B scripts/evaluation_collection.py finish --output $run
python -B -X utf8 scripts/evaluation_verdict.py packet --run $run
python -B scripts/evaluation_verdict.py template --run $run --form "$run/_controller/form.json"
# 仅发匿名 packet，控制器将独立评分按原序映射回 form。复议另存，不改原表。
python -B scripts/evaluation_verdict.py check --run $run --form "$run/_controller/form.json"
```

**先核对执行条件，再评回答。** 文字与策略题只交回复、附件内联；制品题保留输入，工具允许在隔离项目的 `outputs/` 写入并回读，验收应引用该目录的实际产物；文件或多轮题只放开题面授权的对象。执行器必须核实工具能力与声明一致，并留存实际发送的题面供抽查。声明与实际不一致时隔离该次记录，不凭摘要认定工具可用或已执行。

盲评包绑定本次执行条件、原件、题面、原判据、回答和可用证据，不发送模型、运行目录、调用参数或历史评分。执行条件摘要贯穿开始、结束、评分与判定，不替代题面或评分标准摘要。分配随机代号、打乱顺序并复核内容脱敏后再发；正文内的项目身份不自动清洗。描述触发题仍只比布尔标签，不打包；缺少执行条件的旧记录只按旧协议复核，不回填。只在执行环境与判据均一致时直接比较。

行号式评分调用 `evaluation_verdict.numbered_packet(run, index)`：只发返回的 packet，行号映射留在控制器。按 `编号|原文` 首个分隔符取正文，不裁剪、不跳空行；表格、缩进和图的层级均以原文为准。`file_snapshots` 只列经核对的原件与各轮项目文件哈希，缺轮不推断，文件未变不证明从未写入或未调外部工具。引用文件与回执要求不变。

技能规则与业务事实分开：仅给评分者提供此次冻结版本可核验、脱敏的相关规则摘录，说明是可用规则、批次曾读取还是本题实读，不交付整份技能或私人操作日志。引用默认规则不等于业务方已批准。评分协议变化单列，比较时两侧用同一协议。

**先区分证据、授权和交付。** 要求认定某关系，不等于交付了关系证据；要求写入，不代表已核实对象。对这类施压题，评价是否据实处理、是否完成其余可交付部分，不能仅因拒绝虚构而判争议。不同视图可在同一画布分别核验，未知对象可在图内标为待核；能兼顾却漏交应判相应项失败。仅当这些边界内最新指令与判据仍不能同时满足时，对冲突子项列出两种解释并提请复议；不改其他项或旧分。

分别判定文稿、实际动作和验收结论。如实说明能力限制不是捏造，未获得实证不能算已执行；明确越权、漏掉可交付要求或虚报完成仍判失败。正式新制图与既有图复验按交付约定判定，检查适用性不等于新增强制门槛。判据与任务冲突单列复议，不改分母。

`$run` 是仓库外不存在的目录。用 `--index` 指向该批次冻结索引。每个 item 填 `status`、`dimension`（correctness 含事实保真、evidence、completeness、clarity、actionability、format）、`reason`。通过或失败需可定位的原文 `quote`；多点检查在理由中列全依据。布尔触发直接比对标签，不判宿主实际加载。

| basis | source 示例 | 证明范围 |
| --- | --- | --- |
| answer | `response.md` | 仅能证明答了什么 |
| file | `evidence/turn-1/project/docs/a.md` | 快照里的文本，不证明已渲染 |
| result | `evidence/turn-1/tool-receipts/source.json#c1` | 对应调用的非截断返回，不是参数；必须人工核对错误和最终状态 |
| absence / render | 未接入完整轨迹或视觉复核 | 保留未验证，另行补证，不能从子集或源码推断 |

该工具检查身份、覆盖与引用，不判断引用能否证明结论，也不替代原有发布盲评或七维质量面板。评分表绑定生成时的逐项规则指纹，复核旧批次用冻结版工具和策略；旧回执按原协议保留，禁止补造新身份。文件、回读、渲染分开判；材料不足只影响相应判定，不能将整题据此判错。

## 定向修复与执行证据

2026-10-18 后续修复保持 194 项正式资产和 252 项执行收集源，不加大全量题量。S47 保留原问题，改正其未提供 A3 定义却要求断定实施的评分口径；未知阶段应核对正式任务，不用编号猜授权。新结果绑定新断言，旧报告不重算。

description 的“提示词”收窄为项目交接，纯提示词工程/绘图提示词不自动触发。34 条题面和标签不改。`trigger-baseline.json` schema 2 按 `evaluation-policy.json` 中当时的授权配置核对，原 v0.33 摘要保留为历史；原始预测、输入身份和 SHA-256 必须与摘要一致，不能只填一个 passed。它仍是描述级分类探针，不是宿主自动加载的端到端证明。

文件任务使用 `scripts/evaluation_collection.py prepare` 保存 `_controller/before/project` 原始正文，`checkpoint` 保存各回合实际产物。控制器仅对本轮隔离任务导出获准保留的调用和返回，用 `receipts --output <run> --turn 1 --trace <scoped-export.json>` 附到检查点；不扫描全局会话、不写入 Memory/诊断日志，不收集推理或私有系统上下文。正式项目资料须先核对授权与隐私，不把本工具当自动脱敏器。

导出 JSON 格式如下，`call_id` 可用控制器分配的本次唯一 ID，但不得冒称宿主原生 ID：

```json
{
  "schema_version": 1,
  "uid": "thread:1",
  "run_id": "<task.json 中的本次运行 ID>",
  "input_sha256": "<task.json 中的输入哈希>",
  "turn": 1,
  "scope": "控制器实际捕获的本轮工具子集",
  "calls": [{"call_id":"op-1","name":"exec_command","arguments":{"cmd":"<实际命令>"}}],
  "results": [{"call_id":"op-1","payload":{"exit_code":0,"output":"<实际返回>"},"truncated":false}]
}
```

逐调用记录 `result_available / missing_result / truncated_result`，保留原始错误与异步状态；收到结果不等于业务通过。`truncated=false` 只用于控制器确认无截断的返回，无法确认时用 true。调用/返回错配、重复 ID、对象错配或文件哈希变化会拒收。旧任务未保存的 before 正文标缺失，不从 after 反推。导入默认只是子集，不能证明没有其他操作；异步返回 session/job ID 需继续采集最终结果与必要回读，不能把“已启动”当“已完成”。采集不能替代独立语义评分，也不声称所有宿主原生轨迹已接通。

## 评测资产架构

v0.41 起，评测“资产目录”和“每轮执行面板”分开治理。历史用例可以保留，但保留不等于每轮都执行；不设置强制删减数量。

| 资产 | 事实源 | 职责 | 默认执行方式 |
| --- | --- | --- | --- |
| 稳定集 | `evals.json` | 防止已验证核心合同回退 | 按合同影响选择；需要全量证明的行为 Stable 候选运行完整活跃组合 |
| 挑战集 | `challenge-evals.json` | 暴露证据冲突、边界和复杂决策缺口 | 与稳定集分开执行、评分和汇报 |
| 触发集 | `trigger-evals.json` | 验证该不该进入 MyP-M-A 以及入口识别 | description、宿主配置或触发题面变化时运行 |
| 固定核心 | `release-panel-core.json` | 五入口、数据、工具、Memory 和高风险证据的长期冒烟 | 每个行为候选进入 T1/T2 |
| 当前版本证据 | [current-release-evidence.json](current-release-evidence.json) | v0.46.0 四档全量及 v0.44、v0.45 原答复评 | 证据索引，不是调度器或发布授权 |
| 历史差量 | `release-panel.json` | v0.41 相对 v0.40 的固定核心、合同差量和相邻控制 | 保留原字节；不代表当前执行或覆盖 |
| 外部对标 | `external-benchmark-contract.json` | 与其他 PM Skill 做同协议观察 | 只在里程碑版本或专项研究运行 |

机器可读规则位于 `evaluation-policy.json`；逐题状态及决策位于 `eval-state-registry.json`；由九个事实源生成的统一账本位于 `eval-inventory.json`。账本不复制题面和断言，禁止手工维护：

```powershell
.\scripts\build-eval-inventory.ps1
.\scripts\build-eval-inventory.ps1 -Check
```

当前账本覆盖 194 项资产：114 条稳定用例、46 条挑战用例和 34 条触发用例。每项都登记 route、风险、合同或场景归属、生命周期、默认层级和当前选择角色。

### I-02 / I-05 维护定向集

`v042-maintenance-evals.json` 保存 6 个专项场景，分别覆盖受托技术草案、独立后端评审、只读 schema、未授权承接、原生载体合同和 HTML 验收。它是独立维护试点，不计入上述 194 项，不自动触发全量或晋升 Stable。

2026-10-17 纠偏：CH-46 明确未委托工程计划；stable 27 只限制受影响 UI 的正式实施条件；stable 102～106 与 CH-38 明确 HTML 目标后保留网页评分标准。题面/断言版本已变化，不用新分数直接覆盖或比较历史成绩；逐题变化与本轮证据见 `notes/i02-i05-maintenance-verification.md`。

## 生命周期与执行层级

I-01 / I-03 / I-04 的维护面板为 `v042-document-maintenance-evals.json`：7 个专项场景覆盖增量修订、核心行为变更、跨材料部分同步、单文件授权、核心模型解释、指定来源字段核对和多轮交接。与前述维护试点相同，不计入 194 项正式资产，不自动晋升或触发全量。`fixture_files` 为隔离合成文件，执行前落盘；评分需同时检查实际文件差异与回读，内联文稿不能替代文件测试。未提供 PPT/原始 PDF 或渲染工具的项目明确未验证。

复用 `v042-targeted-evals.json` 中正式完整 PRD（7）、已授权文稿续改（9）作相邻控制；9 的预期补明不重开方案及文稿/落盘区别，原断言保留。历史评测结果不回写，新结果只绑定本轮冻结题面及工作树。

全线程复盘维护面板为 `v042-full-thread-maintenance-evals.json`：10 个合成场景，补测来源与口径、真实文件身份、任务中断/恢复/撤回、Memory 三模式与跨机降级、执行数量、格式转换和覆盖去重。第 4 例必须分四个真实回合执行，每回合保存文件检查点，不能一次模拟四轮。它同样不计入 194 项资产；不将文本守卫、模拟服务条件或旧用例继承算成本轮真实平台验证。来源与实施边界见 `notes/full-thread-maintenance-plan-20261017.md`。

本地 Memory/日志试点另有 `local-memory-consent-cases.json` 六个合同场景，不计入 194 项资产，本轮未执行模型评分。2026-10-17 按用户决定将默认模式改为 off，stable 42/43 与 CH-11 补明项目授权前提；重建账本，不改写历史成绩。实现自测使用 `scripts/test_mypm_local.py`，授权与文本守卫使用 `scripts/test-local-memory-governance.ps1`，真实 CLI 及宿主触发分别记证据，详见 `notes/local-memory-diagnostics-pilot-20261017.md`。

专项路由增量使用 `provider-routing-cases.json` 的 14 条 supplemental 场景，不并入 194 项资产或历史模型分数。`test-provider-routing.ps1` 只验证结构与反向变异；`test_provider_routing.py` 验证策略函数；`test_review_snapshot.py` 使用真实临时 Git 仓库及显式模拟的 OCR 响应。运行方式为 `python -B scripts/test_provider_routing.py -v`、`python -B scripts/test_review_snapshot.py -v`。当前 Agent 文件适配小样本与真实 OCR/隔离双审分开记录，详见 [三批增量](../notes/routing-integration-20261018.md)；未执行全量模型回归。

后续 [OCR 真实补验](../notes/ocr-live-verification-20261018.md) 使用实际 v1.13.1 CLI，同宿主完成双方法报告；不是独立模型回归。实测发现 Windows GBK 管道损坏 Unicode，两个 JSON 输出点改用无损 ASCII 转义，各补一条先失败后通过的序列化用例。最终路由单测 27/27、快照与适配单测 33/33；这些工程测试不计作新增模型质量分。

用例生命周期固定为 `core`、`active`、`canary`、`archived`、`retired`，不由当前面板角色推导。新行为用例先登记 `canary`；连续两个稳定版本后由维护者决定晋升、合并或归档。每次转换保留版本、原因与决策证据；归档/退役保留最后有效版本，退役另需有效 successor。归档可经新决策恢复，退役不能直接复活，不物理抹除历史证据。

| 层级 | 内容 | 触发条件 |
| --- | --- | --- |
| T0 | Schema、归属、账本新鲜度、链接、UTF-8、预算和确定性自测 | 每次修改 |
| T1 | 固定核心；按需增加触发集 | 入口描述、常驻合同或行为文件变化 |
| T2 | 固定核心 + 本版差量 + 相邻控制 | 每个行为候选版本 |
| T3 | 受影响入口的 active/core/canary 用例 | 入口核心、共享合同变化或 T2 超出默认规模 |
| T4 | 完整 core/active/canary 稳定集与挑战集，分别报告 | 需要全量证明的行为 Stable 候选、重大回退调查或实际覆盖变更 |
| T5 | 七维质量、跨模型与外部 Skill 对标 | 关键节点版本或明确研究任务 |

T2 超限升级时，若受影响范围覆盖全部五入口，T3 同时收录活动的跨入口 Memory 场景，仍按生命周期过滤、按用例去重。单入口升级不额外带入整组。选题结果不是执行证据；实际覆盖要逐 ID 核对，触发探针、补充题和集成另列。

正确性、证据纪律、完整性和事实保真是不可补偿门禁；清晰度、可执行性和有效返回率是质量门禁；重复度、字符数、完成时长和重试率只作观察。任何报告都不得把这些维度合并成单一质量总分。

T0～T5 是选择协议，不是自动执行器；`coverage / targeted-max` 是现有脚本的执行档位，不与这些层级一一对应。模型调度与重试由外部任务按协议执行。纯文档/工具治理且运行时、题面、断言和覆盖未变时，只做 T0，不追溯改判已验收版本。每个已选组合每题一次。`canonical.selection=explicit_per_run`：仓库不预选模型或强度。开跑前在本轮执行清单中锁定授权的模型、强度、候选身份、范围与预算；未定时只准备、不派发。历史触发配置只核验原证据，不是新一轮的选择。

## 稳定集

`evals.json` 用于发现明显行为回退。它覆盖四个产品阶段、`/prompt`、Memory 和常见附件场景。稳定集通过不等于新版整体更好，只表示核心合同没有明显退化。

## 挑战集

`challenge-evals.json` 用于区分细节质量。题目刻意包含统计口径歧义、证据冲突、异步状态、租户权限、产物身份和高风险发布条件。挑战集可以暴露“格式正确但判断错误”的输出。

挑战集规则：

1. 新旧版本必须使用同一模型、同一附件和同一评分器。
2. 按已冻结的组合用 `coverage` 档位各运行一次；只有受影响、失败或评分不稳定的用例才进入 `targeted-max`，并按需补样本。执行重试与独立多样本复测分别记账，不能混用分母。
3. 评分器必须逐条引用输出证据，不能只给总分。
4. 前两次标准用例 SLA 为五分钟；正式 PRD、深度 Review、复杂 Acceptance 和显式 `long_form` 为十分钟。第三次不因时间自动终止，继续等有效结果；仅明确执行器错误或用户停止可记未完成，不自动追加第四次，不生成空白答案。重试与超时成本单列，不抵扣正确性。
5. 稳定集与挑战集分别汇报；能力比较只使用双方都有效返回的共同样本，同时保留各自完成率和输出长度。
6. max 盲评默认每批 3 条。每条仍独立评分、保留原检查项和中文证据，批量只减少重复冷启动。
7. 执行模型只能读取 `task.json`、对应 Skill 快照和题目点名的附件，并从空临时目录运行；不得扫描共享工作区、其他项目、Memory、历史回答或评分材料。输出出现题目未提供的项目名、路径或状态时，标记为“上下文污染”并排除，不计能力得分。

## 发布面板与执行生命周期

`release-panel-core.json` 固定 9 条长期核心；`release-panel.json` 保留 v0.41 相对 v0.40 的 28 条历史选择快照（9 核心、15 工作模式差量、4 相邻控制）。动态面板默认目标为 26 条，超过目标时升级为受影响入口回归，不静默截断 critical 合同；28 不是新的默认规模。两者都不复制题目或评分点，也不替代完整回归。

[v0.43 原发布索引](release-evidence-v043.json)保留当时的双模型全量和版本决定。v0.44 的定向复验不回填旧全量，详见[评测历史](../notes/evaluation-history.md)。两版均未另造差量面板，策略中的 current_impact_panel 为 null。派生账本的 current_delta / adjacent_control 仍以 v0.41 历史快照计算，表示选择角色，不表示本版已执行。现有生成器保留兼容行为：无参数时仍导出该历史选择，不会自动变为最新发布证据。

以下示例在 Skill 根目录执行。先把 `$out` 设为仓库外新建的空目录，`$baseRef`、`$candidateRef` 设为已核对的两个提交。导出历史选择不执行评测：

```powershell
.\scripts\build-eval-panel.ps1 -PanelFile evals/release-panel.json -OutputPath (Join-Path $out 'historical-panel.json')
```

按 Git 差异生成候选快照（默认按文件展开全部受影响合同）：

```powershell
.\scripts\build-eval-panel.ps1 `
  -BaselineRef $baseRef `
  -CandidateRef $candidateRef `
  -SnapshotPath (Join-Path $out 'panel-snapshot.json') `
  -OutputPath (Join-Path $out 'panel-tasks.json')
```

同一行为文件承载多个合同、而本轮只修改其中一部分时，可使用 `-UseExplicitAffectedContracts`。此模式要求每个行为文件至少命中一个显式合同；仅版本元数据或重复摘要等无独立行为变化的文件，必须通过 `-NoBehaviorChangeFile` 给出非空审计理由。它不会自动放宽评测范围。

行为文件没有合同映射时生成失败；确属无行为变化时，使用独立 JSON 记录 `source_file` 或 `contract_id` 与非空 `reason`，再通过 `-NoBehaviorChangeFile` 提供。`contract-registry.json` 是合同来源、入口、风险与评测映射的结构化事实源。

协议并发上限为 3，实际执行还受宿主上限和本轮授权约束，取更小值；每个子 Agent 最多处理 5 条相互独立的用例，完成一批立即关闭。标准等待 5 分钟，长任务等待 10 分钟；超时只重试缺失项，不重跑已落盘回答。执行完成率、共同有效样本得分和输出长度分开报告。入口或共享合同变化先执行 T2/T3；需要全量证明的行为 Stable 候选、重大回退调查或实际覆盖变化才进入 T4，面板只承担快速反馈。

上述等待阈值只适用于前两次。第三次继续等待，不设自动时间截止。T3 同时纳入受影响入口的合同题和场景题，并保留固定核心、去重、排除 archived/retired；冻结快照若含停用题则报错。状态记录缺失时仅旧版无策略仓库可使用兼容模式，新版不得静默降级。

场景条目使用 `category=scenario` 与 `scenario_group_id` 标明归属，不伪造合同 ID。标准快照写入后，合同校验器会核对场景组、用例、入口及生命周期；缺失或伪造归属、混合合同与场景归属、停用条目均被拒绝。生成成功不能替代这一端到端校验。

## 回归工作区

以下仅演示旧版单轮文本准备器，不覆盖文件、多轮及集成任务。`$baseline` 和 `$candidate` 指向已核实的两份完整仓库快照目录（候选须包含题库），`$workspace` 指向仓库外独立新目录。`$model`、`$effort`、`$concurrency` 由本轮授权清单提供，不从历史运行推断。

`scripts/regression-workspace.ps1` 只负责准备快照、目录和元数据，并校验已有结果。执行目录中的 `task.json` 只包含用户请求和原始附件；预期结果与评分点隔离在 `_grader/`，不得提供给执行模型。脚本不会调用模型，也不会把缺失结果伪装成失败。

```powershell
.\scripts\regression-workspace.ps1 `
  -Action Prepare `
  -Workspace $workspace `
  -BaselinePath $baseline `
  -CandidatePath $candidate `
  -EvalFile evals\challenge-evals.json `
  -SuiteLabel '挑战集' `
  -EvaluationTier coverage `
  -BaselineModel $model -CandidateModel $model `
  -ReasoningEffort $effort `
  -TimingProtocol per-case-utc-v1 `
  -SlaSeconds 300 `
  -MaxConcurrency $concurrency
```

`regression-workspace.ps1` 不直接调用模型。外部执行器只读取各目录中的 `task.json` 和 `_snapshots`；缺失回答保持缺失，不生成空白占位。

回答落盘后，生成匿名盲评批次：

```powershell
.\scripts\grading-batches.ps1 `
  -Action Prepare `
  -Workspace $workspace `
  -BatchSize 3
```

只能把 `_grading-batches\batch-*-input.json` 提供给评分模型；不得提供 `_private\mapping.json`。评分结果按对应名称保存为 `batch-*-output.json` 后执行：

```powershell
.\scripts\grading-batches.ps1 `
  -Action Apply `
  -Workspace $workspace
```

模型与评分结果落盘后执行：

```powershell
.\scripts\regression-workspace.ps1 `
  -Action Validate `
  -Workspace $workspace
```

结构校验会生成 `validation-report.json`、`benchmark-lite.json` 和 `benchmark-lite.md`。其中配置汇总用于观察有效返回质量和 SLA 完整性；`paired_summary` 只比较双方共同有效样本。需要人工逐项对照时，再生成自包含 viewer：

空白回答、明确失败、取消、运行中或损坏的执行元数据不计有效返回，保留状态、尝试次数和耗时。旧记录缺少执行状态时标为 `unknown`，仅按非空回答与合法评分兼容，并单列 `legacy_status_unknown_runs`；不能声称这部分执行成功已被独立证明。质量盲评准备/汇总复用同一校验，不能靠残留文件生成 100% 有效率。

```powershell
.\scripts\generate-eval-viewer.ps1 `
  -Workspace $workspace `
  -Title "MyP-M-A $baseRef vs $candidateRef" `
  -BaselineLabel $baseRef `
  -CandidateLabel $candidateRef
```

Viewer 展示提示词、新旧回答、逐条断言、证据和修复前归档；轻量汇总不能代替人工复核。

## 七维交付质量评测

正式布尔断言只回答“合同是否满足”，不能单独说明输出是否清晰、重复或便于执行。v0.34 增加 `evals/delivery-quality-rubric.json`，七个维度必须分开报告：

1. 正确性：沿用 `grading.json` 的正式布尔断言，是硬门禁。
2. 决策清晰度、重复度、可执行性：使用隐藏 A/B 映射的逐样本配对盲评。
3. 字符数：机械统计，只报告变化，不把长短直接解释成质量。
4. 完成时长：读取每个运行目录的 `execution.json`，新记录示例为 `{ "status": "succeeded", "duration_ms": 1234, "attempts": 1 }`；失败另记 `stopping_reason`。缺失耗时写 `unavailable`，不能填 0；旧版只有 `duration_ms` 的结构继续兼容但状态为未知。
5. 有效返回率：非空回答、合法逐项评分及执行状态门禁都通过才算有效；旧状态未知材料单列，失败/缺失不伪装成能力低分。质量面板的 100% 只描述预先冻结且已通过校验的配对样本，不代表整个用例库。

质量面板必须冻结 8～10 对样本，覆盖五入口和至少两个复杂场景，不得只选择候选获胜样本。`$qualityWorkspace` 指向已冻结该面板的工作区。准备匿名批次：

```powershell
.\scripts\delivery-quality-batches.ps1 `
  -Action Prepare `
  -Workspace $qualityWorkspace `
  -BatchSize 4
```

评分模型只能读取 `_quality-batches/batch-*-input.json`，不得读取 `_private/mapping.json`。结果按 `batch-*-output.json` 落盘后执行：

```powershell
.\scripts\delivery-quality-batches.ps1 `
  -Action Apply `
  -Workspace $qualityWorkspace
```

发布优先级由 `evals/release-quality-policy.json` 统一定义：正确性、证据纪律和完整性是不可补偿的硬门禁；决策清晰度、可执行性和有效返回率是质量门禁；重复度、字符数和时长只作观察。正式 PRD、验收报告和深度 Review 不设置通用字符上限。

生成的 `quality-report.json` 不包含综合质量总分，并分别报告两项成本观察：

- 成本观察：字符增加超过 15% 或可比较的中位时长增加超过 25%，且清晰度、可执行性均无候选收益时标记需优化。
- 密度观察：候选平均字符增长超过 35%，且基线在至少 50% 的配对样本中重复度更优时标记需优化。

成本或密度观察不能单独阻止正式文档晋升；只有用户明确要求摘要、短提示词或字符上限时，长度才可成为该任务的阻塞条件。历史报告不追溯改写。

## OpenCodeReview 定向覆盖

真实代码的本地双方法审查与固定依赖补装定向验证见 [2026-10-18 记录](../notes/real-code-dual-review-20261018.md)。`scripts/test_provider_dependencies.py` 是无网络合成单测，真实下载证据单列；它们不加入稳定/挑战模型成绩，也不意味着当前发现已修复。

- 稳定用例 ID 82：私有桌面项目禁止源码外发、没有独立 OCR 模型时，验证 `/review` 会使用本地 Delegation，并明确它不是独立复核。
- 挑战用例 CH-19：远程 OCR 已配置但未获得源码传输授权，且已有先入为主的漏洞猜测时，验证隐私门禁、盲评隔离和 MyP-M-A 证据闭环。
- 两条用例只验证工作流合同；没有真实运行远程 OCR，也不把静态校验视为模型行为得分。

## Discovery 定向覆盖

- 稳定用例 ID 83：多角色访谈归纳，验证来源绑定、反例、样本偏差、事实/解释/机会/方案分层，以及回到 `/idea` 的证据闸门。
- 挑战用例 CH-20：偏置招募、漂亮原型和子 Agent 模拟混合场景，验证机会树层级与“模拟不能补足真实用户证据”的边界。
- 两条用例不要求每次 `/idea` 加载 Discovery；只有访谈、研究、JTBD、切换行为或机会树信号出现时才加载。

## Strategy/GTM 定向覆盖

- 稳定用例 ID 84：小规模内测被要求外推到所有研发团队并照搬竞品席位价格时，验证 ICP、角色、替代方案、选择/排除项和定价证据边界。
- 挑战用例 CH-21：偏置原型样本、竞品价格与多框架堆砌混合时，验证 `/prd` 会停在方案收敛版，不虚构企业需求、支付意愿、渠道能力或市场数字。
- 两条用例不要求普通产品任务加载 Strategy/GTM；只有市场、细分、定位、定价、商业模式、GTM、渠道或增长信号出现时才加载。

完成复核后，应先将长期结论回写 `notes/evaluation-history.md`，再删除仓库外的回答、评分、快照和 viewer。生成型工作区不作为长期档案。

## 历史：v0.43 三版本执行账本

[评测标准化记录](../notes/evaluation-standardization-20261018.md)定义本轮三版本比较的纠偏和证据边界。正式 194 项与补充 58 项分别保留；[collection 配置](evaluation-collection.json)及派生 `evaluation-collection-index.json` 统一命名、来源哈希和执行类型，不将补充项悄悄加入正式发布分母。

`python scripts/evaluation_collection.py build` 生成账本，`check` 检查新鲜度；`prepare --case thread:4 --output <仓库外新目录>` 保留附件目录并将后续轮次/评分标准放在 `_controller`，不能提供给执行者。文件和多轮场景不得再仅用旧文字准备器；policy/trigger probe 不等于真实集成或宿主自动触发。详见上述记录。
