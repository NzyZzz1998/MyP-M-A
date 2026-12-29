<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/readme/hero-mobile.svg">
    <img src="assets/readme/hero.svg" width="100%" alt="MyP-M-A 中文产品经理 Skill。mypm /review 评审现状，mypm /idea 判断价值，mypm /prd 编写需求，mypm /acceptance 验收交付。随时用 mypm /prompt 生成交接词。">
  </picture>
</p>

<p align="center">
  <a href="#安装与上手">安装</a> ·
  <a href="#使用场景">入口</a> ·
  <a href="#从-v045-升级">对比</a> ·
  <a href="#模型建议">模型</a> ·
  <a href="#试写一份-prd">PRD</a> ·
  <a href="#可选能力">扩展</a> ·
  <a href="#本版验证">评测</a>
</p>

**MyP-M-A**（My Product Manager Assistant）是一款中文产品经理 Skill。把需求草稿、用户反馈或测试记录交给你常用的 Agent，和它一起判断需求值不值得做、写出团队能评审的 PRD，再按约定核对交付。

**v0.46.0 正式版** · [下载稳定版 ZIP](https://github.com/NzyZzz1998/MyP-M-A/archive/refs/heads/main.zip) · [从 v0.45 升级](#从-v045-升级) · [MIT 许可](LICENSE)

本版重点是**改需求时不丢原来的约定**。例如把“允许编辑本人资料”写进 PRD 时，还要核对角色表、异常处理和验收用例，避免顺带改掉已有的查看权限。

## 评审示例：导出权限冲突

> **mypm /review** 旧权限表不允许普通成员导出。新草案允许导出本人的记录，还没批准。实测导出的文件里有同事的记录。哪些问题现在就能判？

**导出同事的记录已经越权。** 两份规则都不允许这样做。真正需要负责人决定的是：成员能否导出**自己的**记录。

| 权限决定 | 实现与测试的调整 |
| --- | --- |
| 保留旧规 | 拦截普通成员的导出请求，保留拒绝用例，标明草案未生效。 |
| 批准新规 | 更新权限表，验证可以导出本人记录；再验证请求他人记录时会被拒绝。 |

这是合成示例。它展示了 MyP-M-A 如何把**已经能定的问题、还要做的选择和各自需要的证据**分开。只看一次成功导出，无法确认权限控制有效。

## 使用场景

直接在聊天里选一个入口，接上你的问题。点左栏看完整示例，不必按顺序使用。

| 场&nbsp;景 | 可以直接这样问 |
| --- | --- |
| [评审](examples/showcase/01-review-project-map.md) | **mypm /review** 只读用户看得到导出按钮。能据此判定越权吗？还要查什么？ |
| [判断](examples/showcase/02-idea-value-test.md) | **mypm /idea** 74% 的小票分类修改集中在四家商户。花三周接入 AI，还是先补商户字典？ |
| [需求](examples/showcase/03-prd-async-export.md) | **mypm /prd** 导出上限为 50,000 行，超限拒绝。请写出边界、失败提示和验收用例。 |
| [验收](examples/showcase/04-acceptance-release-gate.md) | **mypm /acceptance** 128 项自动测试通过，但重启后设置恢复了旧值。能发版吗？ |
| [交接](examples/showcase/05-prompt-handoff.md) | **mypm /prompt** 把结论交给下一轮，只修保存问题，不提交、不发布。 |

**入口选择**：定位问题用 **/review**；想判断这次能否交付，用 **/acceptance**。也可以直接说“用 mypm 帮我看看”，附上材料和要做的决定。**/prompt** 只生成交接词，不执行其中的任务。

## 从 v0.45 升级

五个入口和两种交付模式保持不变。带上旧稿和本次已确认的修改，直接说明哪些地方不能动。

> **mypm /prd** 只修改“谁可以编辑”，不改变查看范围。请同步更新角色、示例和验收用例；把建议交互单列，不当成上线条件。

| 场景 | 本版重点 | 仍需人工核对 |
| --- | --- | --- |
| 修改团队 PRD | 从正文追到角色表、业务规则、失败处理和验收目标 | 待确认的建议有没有在其他章节变成必做项 |
| 判断是否继续投入 | 对照当前替代方案、剩余损失和不同证据组合 | 已满足停止条件时，另一条分支是否还要求投入 |
| 核对实际交付 | 分清已尝试、已生效、未触发和缺少证据 | 本轮没执行，不能推出整个项目从未开始 |

[同题对比](#本版验证)中，团队 PRD 从 46/60 提至 53/60，机会判断从 100/120 降至 95/120。新版本更适合多次修改正式文档；关键取舍仍建议对着原始材料复核。

按[更新说明](#更新与卸载)替换完整技能目录，保留自己的项目配置。

## 安装与上手

使用能加载 `SKILL.md` 和配套文件的应用。基础评审和写作不依赖其他 Skill、数据库或常驻服务。

1. **选择版本**：日常使用请下载[稳定版 ZIP](https://github.com/NzyZzz1998/MyP-M-A/archive/refs/heads/main.zip)。需要复现旧结果时，单独使用[上一稳定版 v0.45.0](https://github.com/NzyZzz1998/MyP-M-A/archive/refs/tags/v0.45.0.zip)。
2. **导入目录**：解压后，把直接包含 [SKILL.md](SKILL.md)、`references/` 和 `templates/` 的文件夹命名为 `mypm`，按应用的技能导入方式加载。不要只导入单个文件，也不要同时加载两份同名 Skill。
3. **试一次**：刷新技能列表或新开会话，确认能找到 **mypm**。发送本页开头的权限问题，检查回答有没有把导出本人记录和导出同事记录分开。

<details>
<summary>用 Git 安装公开稳定版（Codex / Claude Code）</summary>

首次安装时按应用选一条，在**终端**执行。已有安装请先看[更新与卸载](#更新与卸载)。

```sh
# Codex
git clone --branch main https://github.com/NzyZzz1998/MyP-M-A.git "$HOME/.agents/skills/mypm"
```

```sh
# Claude Code
git clone --branch main https://github.com/NzyZzz1998/MyP-M-A.git "$HOME/.claude/skills/mypm"
```

</details>

## 模型建议

**日常写 PRD、整理需求和交接，建议从 GPT-6.3 Astra 中档开始。** 多份规则冲突、跨系统权限评审或发布验收，优先用 Astra 高档。常用 GPT-6.2 Sol 中档也可以继续用，涉及权限和放行时请再对照原始证据。

MyP-M-A 不绑定特定模型。以上建议只依据本版实测；使用其他模型时，可以先用本页示例核对结果。

<details>
<summary>正式版四组配置的实测结果</summary>

| 配置 | PRD | 评审 | 验收 |
| --- | ---: | ---: | ---: |
| Sol 中 | 43/58 | 25/32 | 22/30 |
| Astra 中 | 52/58 | 29/32 | 24/30 |
| Astra 高 | 49/58 | 31/32 | 24/30 |
| Astra Ultra | 48/58 | 31/32 | 20/30 |

以上按明确指定的入口统计预设检查全部通过的回答。计入其他题目后，四档分别为 195、212、222、217 份全过（各 253 份）。中档在本轮 PRD 题上通过数最多，高档整体通过数最多。

每题每档只作答一次。建议先用自己的需求样本核对选档，不根据少数几题的差距判断模型强弱。[评测口径与限制](#本版验证)

</details>

## 试写一份 PRD

拿“待读清单”试一次完整的需求变更。在同一个会话里依次发送以下三段内容，不需要项目文件。

### 1. 编写团队评审稿

```text
mypm /prd
delivery_mode=team_pm

为“待读清单”写一份团队评审用的正式 PRD。
只改桌面和手机网页上的待读列表和打开操作。
登录读者只能看自己的清单，退出后清除页面信息。
保留加入时的书名；过期后说明原因，不得打开。
进入列表、切回前台、点击打开时都核对当前资格。
核对失败保留列表和位置，可重试，不得进入正文。
确认资格恢复后，无需重新添加即可打开。
沿用已有登录和同步规则，不改添加、移除和排序。
两端都要验证，并保留一次同人同书的换端记录。
重试成功后是否自动打开还没定。
设计负责交互稿，研发决定实现。只在对话里写需求。
```

**先看一眼验收表。** 一份能拿去评审的 PRD，至少要让设计和测试分清这三种情况：

| 读者场景 | 产品行为 |
| --- | --- |
| 书改名后，阅读资格到期 | 清单保留加入时的书名，显示过期原因，不能打开。 |
| 核对资格时断网 | 保留列表和位置，可重试，暂不进入正文。没查到结果，不能说“已过期”。 |
| 阅读资格恢复 | 重新核对通过后允许打开，无需重新添加。重试后是否自动打开仍待确认。 |

### 2. 同步一项决策变更

> 已确认：重试成功后留在清单，读者再次点击才能进入正文。只改受影响的规则、交互和验收用例。

这次改动影响重试后的去向，不能取消点击时的资格核对，也不改变过期书的保留规则。

### 3. 区分未通过和待验证

```text
mypm /acceptance
只根据同一候选版本的以下模拟记录判断，不执行补测。
桌面端：甲的书过期后仍在清单，不能打开。
手机端：乙的书核对失败，重试确认可读后自动进入正文。
测试报告说“两端都成功打开过”，没有换端记录。
哪些要求没通过？哪些还不能判断？
```

**应暂缓交付。** 手机端自动打开违反了第二轮确认的规则，属于**未通过**。两份记录来自不同读者，无法证明同一读者换端后能继续操作，属于**待验证**。即使补齐换端记录，自动打开的问题仍需单独修复和复验。

[团队 PRD 模板](templates/prd-team-template.md) · [五个入口的完整示例](examples/showcase/README.md) · [换个场景：异步导出](examples/showcase/03-prd-async-export.md)

## 选择工作方式

默认按你的委托判断。意图不明确时采用团队模式；同一个需求在两种模式下的业务规则和通过标准一致。

- **团队协作**（`delivery_mode=team_pm`）：说清角色、状态、分支、失败处理和验收条件。设计负责交互稿，研发选择实现，不在需求里替他们指定表结构或接口。
- **Vibe Coding**（`delivery_mode=vibe_coding`）：明确委托 Agent 继续实现时，补充原型、开发计划、实现约束、验证和回退。比如“商品停用后不能再下单”，要查**新建、复制、批量导入**是否都校验了商品状态，同时保护历史订单的展示。

选择模式不等于授权改代码、提交或发布。[职责边界](references/work-mode-boundary.md) · [团队 PRD](templates/prd-team-template.md) · [开发协作模板](templates/prd-template.md) · [共享规则怎么改](references/development-handoff.md)

<details>
<summary>查看从接手项目到验收的工作流</summary>

图中的开发承接是可选阶段，不是第六个命令。团队项目可以在 PRD 评审后把设计、实现和测试分给对应角色，等有交付物再验收。

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/readme/product-loop-mobile.svg">
    <img src="assets/readme/product-loop.svg" width="100%" alt="评审现状、判断需求、写 PRD，按授权承接开发，最终按实际产物验收。任何阶段都可以用 /prompt 交接。">
  </picture>
</p>

</details>

## 可选能力

需要专门取证时，在原入口里点名工具。没有安装、无法核对版本或缺少授权时，仍可根据已有材料分析，并说明缺了哪一步。

| 使用场景 | 提问示例 |
| --- | --- |
| 梳理存量系统 | **/review** 用 panova 追踪“取消订单”：谁能操作，哪个系统写入结果，哪些入口可能绕过限制？ |
| 核对改动范围 | **/acceptance** 用 oil-diff 对照已冻结的差异，列出受影响的业务路径、已实测的部分和证据缺口。 |

这两项是 v0.45 的[只读方法适配](references/business-evidence-adapters.md)。仅在明确选择、确需取证且本地入口校验通过时使用，不会自动下载安装、运行上游脚本或启动服务。变更解读不能代替代码审查或验收。

<details>
<summary>需求调研、原型与图表</summary>

- **统一术语**：两个部门对“已完成”的理解不一致时，指定 `domain-modeling` 对照已有定义，整理术语冲突和待确认的决定。
- **异步调研**：指定 `to-questionnaire`，把没解决的问题整理成问卷，已回答的跳过。生成草稿不会代发。
- **原型与图表**：说明目标和已有材料，按应用可用的工具生成或核对。画出流程图不等于实际跑通流程。

前两项是需单独安装、明确选择的扩展。自动补装默认关闭，只在单独授权后检查已登记的缺失项，不覆盖已有安装。登记来源变化后需要重新授权。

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
- **日志服务于改进 Skill**：用本地 SQLite 记录入口、纠正、返工和交付。按任务查看多次尝试，区分改错、需求变更和新增证据。v0.45 可按任务查看末次交付和版本跨度。同一文档改了六轮，仍是一个任务；报告已交付，功能可能还没测。

日志不保存对话全文，不自动上传。关闭后保留历史记录。配置放在目标项目根目录的 `.mypm.local.json`，不要提交私有配置或数据库。处理公司材料前请确认所在应用的数据发送范围。

[启用、查看与停用](references/local-memory-diagnostics.md) · [配置示例](templates/local-memory-config.example.json)

</details>

## 本版验证

**每版 253 道题，4 档配置，共 1,012 份回答。** 下表比较同题同档回答，统计一道题的预设检查全部通过的份数。v0.44、v0.45 复用原答，按 v0.46 的口径重新判定；与各版发布时的历史成绩分开记录。

| 范围 | v0.44 | v0.45 | v0.46 |
| --- | ---: | ---: | ---: |
| 评审 | 92/128 | 112/128 | 116/128 |
| 需求 | 160/232 | 178/232 | **192/232** |
| 判断 | 97/120 | **100/120** | 95/120 |
| 验收 | 90/120 | 89/120 | 90/120 |
| 交接 | 92/128 | 94/128 | 95/128 |
| 全部 | 783/1,012 | 835/1,012 | **846/1,012** |
| 全过且未发现附加失败 | 643/1,012 | 733/1,012 | 735/1,012 |

前五行按请求中明确指定的入口分组。总数还包括 148 份其他题面和 136 份入口触发预测。每档为 114 道稳定题、46 道挑战题、34 道触发预测和 59 道补充题。9 项集成验证另计。

四档按 Sol 中、Astra 中、高、Ultra 排列。稳定集逐项通过 848/883、862/883、872/883、870/883；挑战集逐项通过 344/376、343/376、346/376、346/376。单项通过与整题全过分开统计。

**本版的收益集中在 PRD。** 相比 v0.45，75 份回答转为全过，64 份反向变化。原本全过的 846 份里，另有 111 份被标记存在预设检查以外的风险。排除附加失败后，三版中最近两版只相差 2 份，不能据此认为所有场景都变好。

**已知限制**：机会判断可能遗漏混合结果；异常验收可能只有操作步骤，缺少应看到的结果。进度、权限、发布条件请回到原始决定和实际产物核对。以上数据不是线上成功率。[查看跟踪项](notes/skill-improvement-backlog.md)

[版本决定](notes/v0.46-requirements-validation.md#18-版本决定) · [评测方法](evals/README.md) · [详细结果](notes/evaluation-history.md) · [证据索引](evals/current-release-evidence.json)

## 更新与卸载

Git 安装请在安装目录运行 `git status -sb` 和 `git remote get-url origin`。确认工作区干净、来源正确且分支符合预期，再执行 `git pull --ff-only`。**更新不会切换分支**：[main](https://github.com/NzyZzz1998/MyP-M-A/tree/main) 跟随稳定版，[test](https://github.com/NzyZzz1998/MyP-M-A/tree/test) 跟随开发进度。

手动安装请先备份本地改动和私有配置，再用目标版本替换旧目录。更新后刷新会话。卸载时从应用移除 `mypm`，或把目录移出技能搜索路径。已配置的记忆、日志和启动钩子需要[单独停用](references/local-memory-diagnostics.md)。

[更新记录](CHANGELOG.md) · [上一稳定版 v0.45.0](https://github.com/NzyZzz1998/MyP-M-A/tree/v0.45.0) · [历史预览版与正式版对比](https://github.com/NzyZzz1998/MyP-M-A/tree/v0.45.0#从预览版升级)

## 参与贡献

欢迎在 [Issues](https://github.com/NzyZzz1998/MyP-M-A/issues) 提交一个可复现的反例。比如：

> 要求“第三个导出任务改为排队”，回答却把同时运行的上限从 2 改成了 3。预期仍然最多运行 2 个，排队顺序待确认。

附上版本或提交、使用的应用、最小输入、实际和预期结果。请用虚构数据替换公司资料，不要粘贴凭据、客户信息或私有日志。提交行为改动时附上对应的验证用例，在仓库根目录运行 `pwsh -NoProfile -File ./scripts/validate-skill.ps1 -Strict`。

## 许可

本版 MyP-M-A 的自有代码、技能说明、模板和文档采用 [MIT 许可证](LICENSE)。允许使用、修改、分发和商用。分发副本或实质性部分时，请保留版权声明和许可声明。

第三方 Skill、工具及素材仍适用各自的许可，详见[扩展清单](capabilities/provider-registry.json)和[能力清单](capabilities/registry.json)。

<!-- project-status: version=0.46.0; state=local-committed -->
