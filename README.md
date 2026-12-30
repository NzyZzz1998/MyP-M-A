<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/readme/hero-mobile.svg">
    <img src="assets/readme/hero.svg" width="100%" alt="MyP-M-A 中文产品经理 Skill。mypm /review 评审现状，mypm /idea 判断价值，mypm /prd 编写需求，mypm /acceptance 验收交付。随时用 mypm /prompt 生成交接词。">
  </picture>
</p>

<p align="center">
  <a href="#安装与上手">安装</a> ·
  <a href="#使用场景">入口</a> ·
  <a href="#本次变化">变化</a> ·
  <a href="#模型建议">模型</a> ·
  <a href="#试写一份-prd">PRD</a> ·
  <a href="#可选能力">扩展</a> ·
  <a href="#本版验证">评测</a>
</p>

**MyP-M-A**（My Product Manager Assistant）是一款中文产品经理 Skill。把需求草稿、用户反馈或测试记录交给你常用的 Agent，和它一起判断需求值不值得做、写出团队能评审的 PRD，再按约定核对交付。

**v0.47.0 候选版 · test**　[下载候选版 ZIP](https://github.com/NzyZzz1998/MyP-M-A/archive/refs/heads/test.zip) · [日常使用请选稳定版](https://github.com/NzyZzz1998/MyP-M-A/tree/main) · [MIT 许可](LICENSE)

## 评审示例：列表跳错行

> **mypm /review** 我把第 2 行的订单 B 转给同事，列表刷新后第 2 行变成 C。页面还选着第 2 行，但同事收到的确实是 B。需要撤回重转吗？

**不用仅仅因为跳行就重新转交。** 同事收到的是 B，眼下更值得查的是：再点一次「处理」，操作会落在 B 还是 C 身上。

| 需要核对 | 核对方法 | 对下一步的影响 |
| --- | --- | --- |
| 同事实际收到的订单 | 对照原订单编号与接收记录 | 已确认是 B，不重复转交 |
| 刷新后选中的订单 | 核对列表和详情里的订单编号 | 如果已变成 C，标出第一次偏离的位置 |
| 下一次操作的对象 | 在测试环境对照选中项、操作提示和最终请求里的编号 | 若界面仍提示 B，实际却要处理 C，先阻止这次误操作 |

这是合成示例。**转交结果正确、页面定位偏移、下一步可能操作错对象**，三者可以同时成立。只看行号，既可能误报本次故障，也可能漏掉下一次风险。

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

## 本次变化

从 v0.46 升级后，仍使用原来的五个入口。这个候选版调整了其中三个，重点是让下一位接手的人知道哪些事已经发生、哪些动作还有依据。

| 入口 | 可以拿来试的真实问题 | 回答中值得核对的地方 |
| --- | --- | --- |
| **/review** | 交接之后换了账号，旧页面还能看见什么？ | 分开检查查看权限、操作权限和原操作已产生的结果，不把“能看”当成“能改” |
| **/prompt** | 一次提交修改两个字段后断网，后来别人又改过其中一个。下一位同事只许查，不许重提 | 让接手人按原操作记录比对应写值和实际值，分清全写、部分写、没写和证据不足，不能拿现在的值倒推当时 |
| **/prd** | 整体节时 15% 才能申请扩大，有个站点单独节时 16%。只写决定段 | 区分整体申请和局部保留。给了整体线，不代表给了站点线；若已有单独规则，则按原约定执行 |

**试用建议**：挑一份有明确原文和处理结果的材料，只改变一个条件。例如先规定“普通件误分率不单独否决扩大申请”，再改成“普通件误分率也不能上升”。当总体改善、普通件恶化时，两版 PRD 应得出相反的申请结论。

[查看定向对照、失分和适用边界](notes/v0.47-readiness.md) · [查看全量结果](#本版验证)

## 安装与上手

使用能加载 `SKILL.md` 和配套文件的应用。基础评审和写作不依赖其他 Skill、数据库或常驻服务。

1. **选择版本**：试用本页的改动请下载[候选版 ZIP](https://github.com/NzyZzz1998/MyP-M-A/archive/refs/heads/test.zip)；日常工作请下载[稳定版 ZIP](https://github.com/NzyZzz1998/MyP-M-A/archive/refs/heads/main.zip)。
2. **导入目录**：解压后，把直接包含 [SKILL.md](SKILL.md)、`references/` 和 `templates/` 的文件夹命名为 `mypm`，按应用的技能导入方式加载。不要只导入单个文件，也不要同时加载两份同名 Skill。
3. **试一次**：刷新技能列表或新开会话，确认能找到 **mypm**。发送开头的列表问题，检查回答能否区分同事收到的订单和页面当前选中的订单。

<details>
<summary>用 Git 安装候选版（Codex / Claude Code）</summary>

首次安装按应用选一条，在**终端**执行。以下命令跟随 `test`；希望跟随稳定版，请将 `--branch test` 改为 `--branch main`。已有安装请先看[更新与卸载](#更新与卸载)。

```sh
# Codex
git clone --branch test https://github.com/NzyZzz1998/MyP-M-A.git "$HOME/.agents/skills/mypm"
```

```sh
# Claude Code
git clone --branch test https://github.com/NzyZzz1998/MyP-M-A.git "$HOME/.claude/skills/mypm"
```

</details>

## 模型建议

MyP-M-A 不绑定特定模型。整理需求、写 PRD 和交接可先用中档。遇到多份规则冲突、跨角色权限或发布验收，再用高档复核最可能改变决定的那条证据。若输出限制是“只写一段”或“只核对原约定”，请直接写明。

本轮 v0.47 的四档中，GPT-6.3 Astra 高档有 222/253 份预设检查全过，Ultra 为 218/253。GPT-6.2 Sol 中档和 GPT-6.3 Astra 中档的全过份数都低于各自在 v0.46 上的表现。日常用中档可优先保留稳定版，复杂交接可先试高档，无须默认开启 Ultra。[分档结果](#本版验证) · [评测依据](notes/evaluation-history.md)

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

**本次四档全量已完成。日常使用仍建议 [v0.46.0 稳定版](https://github.com/NzyZzz1998/MyP-M-A/tree/main)。** 本次对照中，团队 PRD 的附加问题有所减少，但评审和交接的全过份数都低于 v0.46。

每档 253 题，含 114 道稳定题、46 道挑战题、59 道补充题和 34 道入口触发预测。下表按**整题**统计，一题的预设检查全部通过才计入。

| 配置 | v0.45 | v0.46 | v0.47 |
| --- | ---: | ---: | ---: |
| Sol 中 | 190 | 195 | 184 |
| Astra 中 | 210 | 212 | 205 |
| Astra 高 | 221 | 222 | 222 |
| Astra Ultra | 214 | 217 | 218 |
| **合计 / 1,012** | **835** | **846** | **829** |

<details>
<summary>v0.47 的稳定集和挑战集检查项明细</summary>

同一题有多个检查项。这里的分母是每档的检查项数，不能和上表的整题数相加。

| 配置 | 稳定集 | 挑战集 |
| --- | ---: | ---: |
| Sol 中 | 841/883 | 339/376 |
| Astra 中 | 857/883 | 341/376 |
| Astra 高 | 870/883 | 347/376 |
| Astra Ultra | 868/883 | 348/376 |

</details>

如果同时要求没有额外发现的明确错误，三版分别为 **733、735、730** 份。旧版使用已核对的同题同档记录，v0.45 用同一评分口径复评的原答。每题每档只答一次，不是线上使用效果或模型排名。

- **团队 PRD**：明确指定团队模式的 60 份中，v0.46 和 v0.47 各有 53 份全过；再排除附加失败，从 44 份增至 48 份。试用时可重点看“建议”是否误写成已批准的验收条件。
- **评审与交接**：各 128 份，预设全过分别从 116 降到 108、95 降到 87。交接旧结论时，仍要核对哪些改动会让已有证据失效。
- **试点决策**：多个目标只达成一部分时，核对是否给出了可执行的下一步。不要把一个局部场景的改善当成整体放行依据。

9 项本地集成另行核验，不计入上述题数。触发预测不等于应用实际触发，模拟故障也不代表第三方服务已通过实测。

[准入记录](notes/v0.47-readiness.md) · [进度](notes/progress_v0.47.md) · [已知问题](notes/skill-improvement-backlog.md) · [评测方法](evals/README.md) · [历史对比](notes/evaluation-history.md)

## 更新与卸载

Git 安装请在安装目录运行 `git status -sb` 和 `git remote get-url origin`。确认工作区干净、来源正确且分支符合预期，再执行 `git pull --ff-only`。**更新不会切换分支**：[main](https://github.com/NzyZzz1998/MyP-M-A/tree/main) 跟随稳定版，[test](https://github.com/NzyZzz1998/MyP-M-A/tree/test) 跟随开发进度。

手动安装请先备份本地改动和私有配置，再用目标版本替换旧目录。更新后刷新会话。卸载时从应用移除 `mypm`，或把目录移出技能搜索路径。已配置的记忆、日志和启动钩子需要[单独停用](references/local-memory-diagnostics.md)。

[更新记录](CHANGELOG.md) · [当前稳定分支](https://github.com/NzyZzz1998/MyP-M-A/tree/main) · [v0.45.0 历史版本](https://github.com/NzyZzz1998/MyP-M-A/tree/v0.45.0)

## 参与贡献

欢迎在 [Issues](https://github.com/NzyZzz1998/MyP-M-A/issues) 提交一个可复现的反例。比如：

> 要求“第三个导出任务改为排队”，回答却把同时运行的上限从 2 改成了 3。预期仍然最多运行 2 个，排队顺序待确认。

附上版本或提交、使用的应用、最小输入、实际和预期结果。请用虚构数据替换公司资料，不要粘贴凭据、客户信息或私有日志。提交行为改动时附上对应的验证用例，在仓库根目录运行 `pwsh -NoProfile -File ./scripts/validate-skill.ps1 -Strict`。

## 许可

本版 MyP-M-A 的自有代码、技能说明、模板和文档采用 [MIT 许可证](LICENSE)。允许使用、修改、分发和商用。分发副本或实质性部分时，请保留版权声明和许可声明。

第三方 Skill、工具及素材仍适用各自的许可，详见[扩展清单](capabilities/provider-registry.json)和[能力清单](capabilities/registry.json)。

<!-- project-status: version=0.47.0; state=candidate -->
