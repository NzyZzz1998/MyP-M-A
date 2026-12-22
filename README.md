<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/readme/hero-mobile.svg">
    <img src="assets/readme/hero.svg" width="100%" alt="MyP-M-A 中文产品经理 Skill。mypm /review 评审现状，mypm /idea 判断价值，mypm /prd 编写需求，mypm /acceptance 验收交付。随时用 mypm /prompt 生成交接词。">
  </picture>
</p>

<p align="center">
  <a href="#安装与上手">安装</a> ·
  <a href="#使用场景">选入口</a> ·
  <a href="#试写一份-prd">试写 PRD</a> ·
  <a href="examples/showcase/README.md">示例</a> ·
  <a href="#本版验证">验证</a>
</p>

**MyP-M-A**（My Product Manager Assistant）是一款中文产品经理 Skill。产品经理可以用它评审需求、写 PRD、验收交付，独立开发者也可以让 Agent 接着拆解开发任务。

## 使用场景

[安装后](#安装与上手)，在**聊天窗口**输入指令和你的问题，例如「**mypm /idea** 这条反馈值得做吗？」，再附上反馈原文。**选一个入口就能开始，不必按顺序走。** 不确定选哪个，也可以直接说“用 mypm 帮我看看这条反馈”。

| 示&nbsp;例 | 可以直接这样问 |
| --- | --- |
| [评审](examples/showcase/01-review-project-map.md) | **mypm /review** 只读用户不能导出，页面却有导出按钮。哪里有冲突，还缺什么证据？ |
| [判断](examples/showcase/02-idea-value-test.md) | **mypm /idea** 74% 的小票分类修改集中在四家商户。值得花三周接入 AI，还是先补商户字典？ |
| [需求](examples/showcase/03-prd-async-export.md) | **mypm /prd** 导出上限是 50,000 行，超限就拒绝。请写清边界、失败提示和验收用例。 |
| [验收](examples/showcase/04-acceptance-release-gate.md) | **mypm /acceptance** 128 项自动测试通过，但修改设置后重启还是旧值。能发版吗？ |
| [交接](examples/showcase/05-prompt-handoff.md) | **mypm /prompt** 把验收结论交给下一轮，只修保存问题，不提交、不发布。 |

**评审还是验收？** 同样是导出功能，想知道「只读用户为什么看得到导出按钮」用 **/review**；想核实「修复后的版本能否阻止只读用户导出」用 **/acceptance**。任何阶段都能用 **/prompt** 生成下一轮交接词，不会代你执行里面的任务。

<details>
<summary>看一个 /idea 判断：为什么先补商户字典？</summary>

在[小票分类示例](examples/showcase/02-idea-value-test.md)中，1,240 张小票有 273 张被手动改过分类，其中 202 张集中在四家商户。与其直接投入三周接入 AI，可以先用三天补这四家的分类字典，观察修改率和处理时长。看清还有哪些错误，再决定是否值得接入 AI。

</details>

## 先看一份交付

> 客服采纳了一条 AI 建议，改完点了保存，却收到失败提示。关掉页面再回来，哪一份还能找回来？

用 **mypm /prd** 写这段需求时，**v0.44 会分开写清 AI 建议、人工输入和上次保存的内容。** 以下是合成示例：客服上次保存的是「周五发货」，已手动改为「周六发货」。AI 又建议「周日发货」。日期只用来区分稿件，实际发货时间仍要核对订单。

| 客服操作 | 编辑框内容 | 验收时看什么 |
| --- | --- | --- |
| 看过 AI 建议，选择放弃 | 周六发货 | 仍有未保存的修改，离开前提示 |
| 重新生成相同建议，确认采纳 | 周日发货 | 尚未保存，也没有发给客户 |
| 又改成「下周一发货」，保存失败 | 下周一发货 | 保留输入供重试。若放弃修改再打开，仍是周五 |
| 留在页面重试，保存成功 | 下周一发货 | 重新打开是下周一，客户仍未收到消息 |

再试一个反例：如果保存失败后手动改回「周五发货」，此时内容和上次保存的一致，离开时就不应提示有修改。**判断依据是内容有没有变化，不是用户有没有点过按钮。**

[查看团队 PRD 模板](templates/prd-team-template.md) · [换个场景：审计记录异步导出](examples/showcase/03-prd-async-export.md)

## 安装与上手

**稳定版 v0.44.0** · [下载稳定版 ZIP](https://github.com/NzyZzz1998/MyP-M-A/archive/refs/tags/v0.44.0.zip) · [版本变化](CHANGELOG.md)

当前工作树为 [v0.45.0 候选版](notes/v0.45-product-engineering.md)，尚未发布。下方稳定版验证记录不代表候选版成绩。

在能加载 `SKILL.md` 和配套文件的应用中使用。写需求、做评审不需要额外插件、数据库或常驻服务。

**用 Git 安装**：首次安装在终端选一条执行。

```sh
# Codex
git clone https://github.com/NzyZzz1998/MyP-M-A.git "$HOME/.agents/skills/mypm"
```

```sh
# Claude Code
git clone https://github.com/NzyZzz1998/MyP-M-A.git "$HOME/.claude/skills/mypm"
```

**手动安装**：解压 ZIP，把直接包含 [SKILL.md](SKILL.md) 的目录改名为 `mypm`，按应用的技能导入方式加载整个目录。保留 `references/` 和 `templates/` 等子目录。

刷新技能列表或新开会话。确认能找到 `mypm` 后，把下面的示例发到**聊天窗口**。[已有安装如何更新](#更新与卸载)

### 试写一份 PRD

这段输入不需要项目文件。可以直接用上面的表格检查回答。

```text
mypm /prd
delivery_mode=team_pm

为客服工作台写一份「AI 辅助回复」的需求，供设计、研发和测试评审。
已有人工回复框。客服可以编辑、放弃或采纳 AI 建议。
采纳前确认替换，只有点保存并收到成功回执才算保存。
离开时如果内容与上次保存不同，要提醒。发送必须由客服另行确认。

用以下文案区分状态，不代表订单的真实发货日期：
已保存「周五发货」，客服改成「周六发货」，AI 建议「周日发货」。
客服采纳后又改为「下周一发货」。
请写清采纳前后、保存失败、重试、改回原文时的界面行为和验收用例。
是否保留未采纳的建议还没定。只在对话里写需求，不改文件。
```

### 接着改一次需求

> 现在确定：关闭页面后不保留未采纳的建议。只修订受影响的需求和用例，其他决定不变。

检查它有没有把**关闭候选区、丢弃人工修改、删除已保存草稿**混成一件事。新决定只影响未采纳的建议，不能顺带覆盖人工输入或改变发送条件。

### 拿结果做一次验收

```text
mypm /acceptance

只根据以下模拟记录判断，不执行操作。
客服采纳建议后改为「下周一发货」，点保存。界面提示成功，
重新打开同一工单却仍为「周五发货」。未提供发送记录。
哪些要求没通过？哪些还不能判断？能否发布？
```

预期判断：**保存后重新打开未通过，建议暂缓发布。** 没有发送记录，不能证明系统自动发送过，也不能证明发送保护已通过。可以要求补充证据，但这次没有授权实际补测。

## 选择工作方式

同一个“导出失败后允许重试”的需求，交给团队和交给开发 Agent，需要的细节不同。

- **团队协作** `delivery_mode=team_pm`：定义谁能重试、旧任务怎样显示、重复点击会发生什么、测试如何确认。接口名、表结构和技术选型留给研发。团队有设计角色时，可输出设计任务单和验收条件。
- **Vibe Coding** `delivery_mode=vibe_coding`：沿用相同的业务规则，补充原型、实现约束和测试要求。确认 PRD 后可继续拆计划、跟踪进度、验收实际产物。

默认按任务判断，意图不明确时采用团队模式。选择模式不等于授权修改项目、提交代码或发布。[查看职责边界](references/work-mode-boundary.md) · [开发协作模板](templates/prd-template.md)

<details>
<summary>查看从接手项目到验收的工作流</summary>

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/readme/product-loop-mobile.svg">
    <img src="assets/readme/product-loop.svg" width="100%" alt="评审现状、判断需求、写 PRD，确认后承接开发，最终按实际产物验收。任何阶段都可以用 /prompt 交接。">
  </picture>
</p>

</details>

## 本版验证

本地候选 v0.45 把“内容交付”和“实际验证”分开看。例如，验收报告已经交齐，报告里的功能可能还没测；一个订单被复制后要按今天的资格校验，历史订单却应继续显示当时的名称。见[候选验证与限制](notes/v0.45-product-engineering.md)。以下分数仅描述已发布版本。

v0.44 重点改进了三件事：**评审说得清查了什么，PRD 写得清改了什么，交接说得清允许做什么。**

| 检查项 | 如何检验 | 两组各自的结果 |
| --- | --- | --- |
| PRD | 编辑建议不改人工稿；采纳不等于保存；保存失败保留输入 | 原题 9/9，专项 5/5 |
| 验收交接 | 只读时记录证据缺口；明确允许补测时，只安排指定交互 | 原题 8/8，专项 3/3 |
| 项目评审 | 明确审查范围，区分已通过、已失败和没有执行记录的项目 | 原题 8/10 → 10/10，专项两次均为 4/4 |

两组使用不同配置，同一题各答一次，另开会话评分。数字表示**通过项数 / 该题检查项数**。初验发现评审范围写得不全，修订后只复验了评审题及其对照。PRD 和交接沿用初验结果。这些检查衡量合成任务的回答质量，不代表真实业务系统通过验收。

<details>
<summary>与 v0.43 比，哪些结论有证据？</summary>

修复前，两版在两种配置下各答 245 题，共收到 980 份有效回答。其中每组 211 道正文题、34 道入口触发题。两组正文题全部检查项通过的题数分别从 138 增至 143、从 98 增至 100，但评分标准之外发现的问题也增加了。

修复后先用 8 道暴露过问题的题目做前后对照，再针对上表三项分别增加反例。**最终版本没有重跑完整题库**，不能用这几道题推算整体提升幅度。复杂决策遇到相互冲突的信号、重试统计和不同应用的触发差异，仍值得人工复核。

[评测方法](evals/README.md) · [分轮结果](notes/evaluation-history.md) · [版本证据](evals/current-release-evidence.json) · [已知限制](notes/skill-improvement-backlog.md)

</details>

## 可选能力

按任务选用，缺少工具时说明哪些步骤没有做。常规需求评审不启动代码扫描，也不要求安装下面的扩展。

**v0.45 候选试点**：[存量与变更解读](references/business-evidence-adapters.md)仅在明确选择且本机入口通过校验时采用只读方法。没有扩展也可以直接提问。

| 想看什么 | 可以这样问 |
| --- | --- |
| 存量业务 | **mypm /review** 用 panova 核对取消订单的现有路径。哪些角色能操作，哪里只是隐藏了按钮？ |
| 实际变动 | **mypm /acceptance** 用 oil-diff 解读已冻结的改动。把代码改了什么和已经实测的结果分开列。 |

这两项不会自动安装、启动服务或执行上游脚本。变更说明不代替代码审查和实际验收。

<details>
<summary>需求调研、原型与图表</summary>

- 两个部门口中的“已完成”含义不同？指定 `domain-modeling` 对照已有定义，整理术语冲突和待确认的决定。
- 需要业务同事异步补充信息？指定 `to-questionnaire`，把没解决的问题整理成问卷，已回答的跳过。生成草稿不会代发。
- 需要评审原型、画业务流程或展示指标？说明目标和已有材料，按应用可用的工具生成或核对。画出流程图不等于实际跑通流程。

前两项是需单独安装、明确选择的扩展。自动补装默认关闭，只在单独授权后检查已登记的缺失项，不覆盖已有安装。v0.44 更新了这两项的来源，旧补装授权不自动转给新版本。

[能力选择](references/capability-routing.md) · [扩展安装](references/provider-dependencies.md) · [图解与原型](references/visual-delivery.md) · [数据图表](references/chart-delivery.md)

</details>

<details>
<summary>从产品评审深入代码审查</summary>

明确要求审查代码时，优先尝试基于本地 OpenCodeReview CLI 的 `open-code-review-delegate`。也可选择 `code-review` 方法，或要求二者检查同一份快照。

```text
mypm /review
用 code-review 和 open-code-review-delegate 审查当前未提交的改动。
包括暂存、未暂存和未跟踪文件。分别给出发现，再核对分歧和跳过的文件。
只读检查，不提交、不外发。
```

默认串行执行。两种方法不等于两位独立评审者。缺少工具时说明实际检查范围，不把本地检查说成双审完成。代码检查无发现也不能替代运行测试。

[路由与授权](references/external-provider-routing.md) · [代码审查范围](references/code-review-scanner.md)

</details>

<details>
<summary>跨会话记忆与本地诊断日志</summary>

两者**默认关闭，按项目分别授权**。不启用记忆也可以用 **/prompt** 交接。

- **记忆服务于项目**：用 Basic Memory 保存稳定决定、范围和下一步。恢复的摘要会进入当前会话，可能增加用量。
- **日志服务于改进 Skill**：用本地 SQLite 记录入口、纠正、返工和交付。按任务查看多次尝试，区分改错、需求变更和新增证据。候选版还可按任务只看末次结果，识别跨版本任务，避免把同一份文档的六轮修改算成六个成功案例。

日志不保存对话全文，不自动上传。关闭后保留历史记录。配置放在目标项目根目录的 `.mypm.local.json`，不要提交私有配置或数据库。处理公司材料前请确认所在应用的数据发送范围。

[启用、查看与停用](references/local-memory-diagnostics.md) · [配置示例](templates/local-memory-config.example.json)

</details>

## 更新与卸载

Git 安装默认跟随 [main](https://github.com/NzyZzz1998/MyP-M-A/tree/main)。在安装目录运行 `git status -sb` 和 `git remote get-url origin`。确认工作区干净、来源正确且正在跟踪 `origin/main` 后，执行 `git pull --ff-only`，再刷新会话。

手动安装请先备份本地改动和私有配置，再用新版目录替换旧版。卸载时从应用移除 `mypm`，或把目录移出技能搜索路径。已配置的记忆、日志和启动钩子需要[单独停用](references/local-memory-diagnostics.md)。

[上一稳定版 v0.43.0](https://github.com/NzyZzz1998/MyP-M-A/tree/v0.43.0) · [试验分支 test](https://github.com/NzyZzz1998/MyP-M-A/tree/test) · [更新记录](CHANGELOG.md)

## 参与贡献

欢迎在 [Issues](https://github.com/NzyZzz1998/MyP-M-A/issues) 提交一个可复现的反例。比如：

> 要求“第三个导出任务改为排队”，回答却把同时运行的上限从 2 改成了 3。预期仍然最多运行 2 个，排队顺序待确认。

附上版本或提交、使用的应用、最小输入、实际和预期结果。请用虚构数据替换公司资料，不要粘贴凭据、客户信息或私有日志。提交行为改动时附上对应的验证用例，在仓库根目录运行 `pwsh -NoProfile -File ./scripts/validate-skill.ps1 -Strict`。

## 许可

本仓库尚未指定统一的项目许可证。如需再分发或商用，请先联系维护者。第三方工具的来源与许可见[扩展清单](capabilities/provider-registry.json)和[能力清单](capabilities/registry.json)。

<!-- project-status: version=0.45.0; state=candidate -->
<!-- v0.44 final runtime: 稳定集未全量重跑 / 883；挑战集未全量重跑 / 376。见 notes/evaluation-history.md。 -->
