<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/readme/hero-mobile.svg">
    <img src="assets/readme/hero.svg" width="100%" alt="MyP-M-A 中文产品经理 Skill。mypm /review 评审现状，mypm /idea 判断价值，mypm /prd 编写需求，mypm /acceptance 验收交付。随时用 mypm /prompt 生成交接词。">
  </picture>
</p>

<p align="center">
  <a href="#安装与上手">安装</a> ·
  <a href="#使用场景">入口</a> ·
  <a href="#试写一份-prd">试写 PRD</a> ·
  <a href="#可选能力">扩展</a> ·
  <a href="#本版验证">验证</a>
</p>

**MyP-M-A**（My Product Manager Assistant）是一个中文产品经理 Skill。把用户反馈、已有需求或测试记录发给 Agent，让它帮你决定先做什么、写出团队能评审的 PRD，或核对交付是否符合约定。

**v0.45.0 候选版** · [试用 test](#安装与上手) · [稳定版 v0.44.0](https://github.com/NzyZzz1998/MyP-M-A/archive/refs/tags/v0.44.0.zip)

## 使用场景

在**聊天窗口**选一个入口，接着写你的问题，不必从头走一遍流程。点左栏看对应的输入和交付示例。

| 场&nbsp;景 | 可以直接这样问 |
| --- | --- |
| [评审](examples/showcase/01-review-project-map.md) | **mypm /review** 只读用户看得到导出按钮。能据此判定越权吗？还要查什么？ |
| [判断](examples/showcase/02-idea-value-test.md) | **mypm /idea** 74% 的小票分类修改集中在四家商户。花三周接入 AI，还是先补商户字典？ |
| [需求](examples/showcase/03-prd-async-export.md) | **mypm /prd** 导出上限为 50,000 行，超限拒绝。请写出边界、失败提示和验收用例。 |
| [验收](examples/showcase/04-acceptance-release-gate.md) | **mypm /acceptance** 128 项自动测试通过，但重启后设置恢复了旧值。能发版吗？ |
| [交接](examples/showcase/05-prompt-handoff.md) | **mypm /prompt** 把结论交给下一轮，只修保存问题，不提交、不发布。 |

**不知道选哪个？** 直接说“用 mypm 帮我看看”，附上材料和你要做的决定。想查问题出在哪，用 **/review**；想判断某个版本能否交付，用 **/acceptance**。**/prompt** 只生成交接词，不执行其中的任务。

## 书还在待读清单里，为什么打不开？

假设一本书加入清单后到期了。产品要求是“保留原书名，到期后不能打开”。如果 PRD 只写“不可读时禁用按钮”，设计和测试还会遇到三个问题：

| 场景 | 应该看到什么 |
| --- | --- |
| 书已改名，阅读资格已过期 | 清单保留加入时的标题，显示当前不可读原因。不能打开，也不用重新添加。 |
| 核对资格时断网 | 留在原位置，允许重试，不进入正文。**没查到结果，不能告诉读者「已过期」。** |
| 资格恢复后，读者从手机切回桌面 | 切回时重新核对，确认可读后恢复入口。点击打开时再查一次，不沿用手机上的旧结果。 |

v0.45 把三个问题分开写：**历史记录保留什么，现在允许做什么，如何验证规则确实生效。** 上表根据[合成 PRD 样本](notes/evaluation-history.md)改编，展示的是产品要求，不是真机测试结果。

## 安装与上手

选择能加载 `SKILL.md` 和配套文件的应用。基础评审和写作不需要安装其他 Skill、数据库或常驻服务。

- **日常使用**：[下载 v0.44.0 稳定版](https://github.com/NzyZzz1998/MyP-M-A/archive/refs/tags/v0.44.0.zip)。
- **试用本页的 v0.45**：[下载 test 分支](https://github.com/NzyZzz1998/MyP-M-A/archive/refs/heads/test.zip)。[全量回归尚未启动](#本版验证)。

解压后，把直接包含 [SKILL.md](SKILL.md) 的文件夹改名为 `mypm`，按应用的技能导入方式加载**整个目录**。不要只复制一个文件，也不要在同一搜索路径放两份同名 Skill。

<details>
<summary>用 Git 安装候选版（Codex / Claude Code）</summary>

首次安装时按应用选一条，在**终端**执行。需要稳定版时把 `--branch test` 改为 `--branch main`。已有安装请先看[更新与卸载](#更新与卸载)。

```sh
# Codex
git clone --branch test https://github.com/NzyZzz1998/MyP-M-A.git "$HOME/.agents/skills/mypm"
```

```sh
# Claude Code
git clone --branch test https://github.com/NzyZzz1998/MyP-M-A.git "$HOME/.claude/skills/mypm"
```

</details>

刷新技能列表或新开会话，确认能找到 **mypm**。如果结果和本页不同，先核对实际加载目录里 `SKILL.md` 的 `metadata.version`。

## 试写一份 PRD

下面三轮可以直接在同一个聊天里试，不需要提供项目文件。

### 1. 写给团队评审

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

检查 PRD 里是否把**已过期**和**暂时无法核对**分开。重试后自动打开仍是待定项，不能在验收用例里变成硬性要求。

### 2. 只改一个决定

> 已确认：重试成功后留在清单，读者再次点击才能进入正文。只改受影响的规则、交互和验收用例。

这次改动影响重试后的去向，不能取消点击时的资格核对，也不改变过期书的保留规则。

### 3. 判断能不能交付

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

| 想弄清的问题 | 提问示例 |
| --- | --- |
| 旧系统到底怎么运作？ | **/review** 用 panova 追踪“取消订单”：谁能操作，哪个系统写入结果，哪些入口可能绕过限制？ |
| 改动是否覆盖了需求？ | **/acceptance** 用 oil-diff 对照已冻结的差异，列出受影响的业务路径、已实测的部分和证据缺口。 |

这两项是 v0.45 的[只读方法适配](references/business-evidence-adapters.md)。仅在明确选择、确需取证且本地入口校验通过时使用，不会自动下载安装、运行上游脚本或启动服务。变更解读不能代替代码审查或验收。

<details>
<summary>需求调研、原型与图表</summary>

- 两个部门口中的“已完成”含义不同？指定 `domain-modeling` 对照已有定义，整理术语冲突和待确认的决定。
- 需要业务同事异步补充信息？指定 `to-questionnaire`，把没解决的问题整理成问卷，已回答的跳过。生成草稿不会代发。
- 需要评审原型、画业务流程或展示指标？说明目标和已有材料，按应用可用的工具生成或核对。画出流程图不等于实际跑通流程。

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

**v0.45.0 候选已[冻结](https://github.com/NzyZzz1998/MyP-M-A/commit/6b054cc35827e4ae9a95b2a3b687efa91d17cd3f)，尚未开始全量回归。** 可以从[五个独立示例](examples/showcase/README.md)试用。以下是开发期间的定向观察，不是当前快照的全量成绩，也不代表整版优于 v0.44。

| 核对了什么 | 观察到的结果 |
| --- | --- |
| 跨端验收 | 电脑提交 71 号记录，手机恢复 73 号记录。试答保留了两端的局部成功，把同一条记录能否跨端恢复留为待验证。 |
| 团队 PRD | 合成阅读清单样本有 10 条验收用例。保留身份、过期、核对失败和换端要求；未确认的跳转建议没有变成验收条件。未做真机测试。 |
| 测试能否发现错误 | 最终订单样本在正常实现上通过 18 项测试。逐一引入 13 个故障，均被对应断言检出，未出现额外异常。另有 2 种同义改写被正确接受，2 条错误指令被拒绝。 |
| 本地诊断 | 离线回放区分了提出变更、实际改稿和禁止写入。真实工作中是否漏记仍需观察。 |

<details>
<summary>评测范围、尚未验证的部分与稳定版记录</summary>

脚本单元测试 216 项通过，严格校验 0 警告。这些检查验证工具和材料，不代表所有产品任务都答对了。

- 每套配置 253 道题：114 道稳定题、46 道挑战题、34 道入口触发题、59 道补充题。另有 9 项集成验证。
- 按检查项计：稳定集待评测 / 883，挑战集待评测 / 376。与 v0.44 可配对的 245 道题仍需按同一条件比较。
- 已知限制：一次试答把推导出的校验时点写进了必过项。已修订规则和模板，尚未独立复测。简单调研可能展开过多；措辞变化、跨端实操和外部工具的完整执行仍需复核。

[候选记录](notes/v0.45-product-engineering.md) · [评测方法](evals/README.md) · [历轮结果](notes/evaluation-history.md) · [已知问题](notes/skill-improvement-backlog.md) · [v0.44 稳定版验证](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/README.md#本版验证)

</details>

## 更新与卸载

Git 安装请在安装目录运行 `git status -sb` 和 `git remote get-url origin`。确认工作区干净、来源正确且分支符合预期，再执行 `git pull --ff-only`。**更新不会切换分支**：[main](https://github.com/NzyZzz1998/MyP-M-A/tree/main) 跟随稳定版，[test](https://github.com/NzyZzz1998/MyP-M-A/tree/test) 跟随候选版。

手动安装请先备份本地改动和私有配置，再用目标版本替换旧目录。更新后刷新会话。卸载时从应用移除 `mypm`，或把目录移出技能搜索路径。已配置的记忆、日志和启动钩子需要[单独停用](references/local-memory-diagnostics.md)。

[更新记录](CHANGELOG.md) · [稳定版 v0.44.0](https://github.com/NzyZzz1998/MyP-M-A/tree/v0.44.0)

## 参与贡献

欢迎在 [Issues](https://github.com/NzyZzz1998/MyP-M-A/issues) 提交一个可复现的反例。比如：

> 要求“第三个导出任务改为排队”，回答却把同时运行的上限从 2 改成了 3。预期仍然最多运行 2 个，排队顺序待确认。

附上版本或提交、使用的应用、最小输入、实际和预期结果。请用虚构数据替换公司资料，不要粘贴凭据、客户信息或私有日志。提交行为改动时附上对应的验证用例，在仓库根目录运行 `pwsh -NoProfile -File ./scripts/validate-skill.ps1 -Strict`。

## 许可

本仓库尚未指定统一的项目许可证。如需再分发或商用，请先联系维护者。第三方工具的来源与许可见[扩展清单](capabilities/provider-registry.json)和[能力清单](capabilities/registry.json)。

<!-- project-status: version=0.45.0; state=candidate -->
