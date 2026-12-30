<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/readme/hero-mobile.svg">
    <img src="assets/readme/hero.svg" width="100%" alt="MyP-M-A 中文产品经理 Skill。mypm /review 评审现状，mypm /idea 判断价值，mypm /prd 编写需求，mypm /acceptance 验收交付。随时用 mypm /prompt 生成交接词。">
  </picture>
</p>

<p align="center">
  <a href="#五个入口">选择入口</a> ·
  <a href="#安装与上手">安装</a> ·
  <a href="#从需求到验收">完整示例</a> ·
  <a href="#选择工作方式">协作模式</a> ·
  <a href="#可选能力">扩展能力</a> ·
  <a href="#本版验证">版本对比</a>
</p>

**MyP-M-A** 是面向产品经理、独立开发者和 Vibe Coding 团队的中文 Skill。把用户反馈、需求原文或测试记录交给你常用的 Agent，判断问题值不值得做，写出可评审的 PRD，再用实际结果核对交付。

**v0.47.0 正式版** · [下载 ZIP](https://github.com/NzyZzz1998/MyP-M-A/archive/refs/tags/v0.47.0.zip) · [查看示例](examples/showcase/README.md) · [更新记录](CHANGELOG.md) · [MIT 许可](LICENSE)

## 五个入口

在对话里选一条，接上你的材料。可以从任何阶段开始，点击第一列查看完整示例。

| 入口 | 直接这样问 | 你会拿到 |
| --- | --- | --- |
| [**mypm /review**](examples/showcase/01-review-project-map.md) | 只读用户看得见导出按钮，这就算越权吗？ | 已知事实、可能影响、还缺的证据 |
| [**mypm /idea**](examples/showcase/02-idea-value-test.md) | 74% 的小票分类修改来自四家商户。先补字典，还是接入 AI？ | 投入建议、替代方案、改变决定的条件 |
| [**mypm /prd**](examples/showcase/03-prd-async-export.md) | 导出最多 50,000 行，超限拒绝。写出边界、失败提示和验收用例。 | 业务规则、异常分支、验收标准和待确认项 |
| [**mypm /acceptance**](examples/showcase/04-acceptance-release-gate.md) | 128 项测试都过了，但重启后设置恢复成旧值。能交付吗？ | 通过、未通过和待验证的依据，下一步复验范围 |
| [**mypm /prompt**](examples/showcase/05-prompt-handoff.md) | 把结论交给下一轮，只复验保存问题，不改代码。 | 一段带范围、证据与停止条件的交接词 |

定位问题用 **/review**，判断交付是否符合约定用 **/acceptance**。**/prompt** 只写交接词，不会执行其中的任务。

## 0.47 的变化

> **mypm /review** 我把第 2 行的订单 B 转给同事。列表刷新后第 2 行变成 C，页面仍选着第 2 行。同事收到的是 B，要撤回重转吗？

**先别撤回。** 同事收到的是 B。真正需要核对的是，刷新后再点「处理」，操作会落在哪一单。

| 环节 | 已知情况 | 下一步 |
| --- | --- | --- |
| 刚才的转交 | 同事收到了 B | 不重复转交 |
| 刷新后的选中项 | 第 2 行已换成 C | 对照列表与详情的订单编号，找出从哪里开始不一致 |
| 下一次操作 | 还不知道实际会处理哪一单 | 在测试环境比对选中项、确认提示和请求中的订单编号，避免误操作 |

这个合成案例里，**上一次做对了，不代表下一次不会做错**。从 0.46 升级不需要换命令。0.47 更关注操作前后的对象、权限和结果，也会区分以下场景：

- **评估试点**：只有一个站点节省了 16% 的时间，不能据此认定整体达到了 15% 的推广条件。是否保留单站，要看局部收益和已有约定。
- **中断后交接**：保存时断网，同事后来又改过记录。应先对照原请求和落盘证据。没有回执，不能直接说保存失败，更不能擅自重提。
- **验收改动**：修复只影响导出路径时，区分仍适用的旧证据、需要重新验证的行为和本次未获授权的操作。

## 安装与上手

需要能加载 `SKILL.md` 及其配套目录的应用。基础流程无需额外 Skill、数据库或常驻服务。

1. [下载 v0.47.0](https://github.com/NzyZzz1998/MyP-M-A/archive/refs/tags/v0.47.0.zip) 并解压。找到直接包含 [SKILL.md](SKILL.md)、`references/` 和 `templates/` 的目录，将它命名为 `mypm`。
2. 通过应用的技能管理功能导入整个目录，或放进它的技能目录。已有同名安装时请先看[更新与卸载](#更新与卸载)。
3. 刷新技能列表或新建会话，确认能找到 **mypm**，用上面的订单例子试一次。

<details>
<summary>通过 Git 安装 · Codex / Claude Code</summary>

首次安装只选一条。命令跟随稳定分支；需要固定版本时，改用上面的标签压缩包。

```sh
# Codex
git clone --branch main https://github.com/NzyZzz1998/MyP-M-A.git "$HOME/.agents/skills/mypm"
```

```sh
# Claude Code
git clone --branch main https://github.com/NzyZzz1998/MyP-M-A.git "$HOME/.claude/skills/mypm"
```

</details>

## 从需求到验收

不用项目文件。在同一个会话里走一遍「待读清单」的需求变更，观察一个新决定怎样影响规则、交互和测试。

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

**这部分暂不通过。** 手机端自动打开违反了第二轮确认的规则，属于**未通过**。两份记录来自不同读者，无法证明同一读者换端后能继续操作，属于**待验证**。即使补齐换端记录，自动打开的问题仍需单独修复和复验。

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
- **日志服务于改进 Skill**：用本地 SQLite 记录入口、纠正、返工和交付。按任务查看多次尝试，区分改错、需求变更和新增证据。可按任务查看末次交付和版本跨度。同一文档改了六轮，仍是一个任务；报告已交付，功能可能还没测。

日志不保存对话全文，不自动上传。关闭后保留历史记录。配置放在目标项目根目录的 `.mypm.local.json`，不要提交私有配置或数据库。处理公司材料前请确认所在应用的数据发送范围。

[启用、查看与停用](references/local-memory-diagnostics.md) · [配置示例](templates/local-memory-config.example.json)

</details>

## 模型建议

MyP-M-A 不绑定某个模型。日常梳理和短交接可以从中档开始；多份资料冲突、复杂状态或跨角色验收，优先用高档复核最影响决定的部分。本轮 GPT-6.3 Astra 高档与 Ultra 分别有 202 和 204 份全过且无附加失败，差距很小。更高档位不能代替缺失的证据。

## 本版验证

**相对 0.46，机会判断和交接改善最明显，评审仍有遗漏。** 四档合计 1,012 份，预设检查全部通过的答卷从 846 增至 856；其中没有附加明确错误的从 735 增至 776。两个数字都按答卷计数，不是检查项平均分。

| 入口 | 答卷数 | 0.45 | 0.46 | 0.47 |
| --- | ---: | ---: | ---: | ---: |
| 评审 | 128 | 104 | 108 | 104 |
| 机会判断 | 120 | 72 | 58 | 78 |
| PRD | 232 | 139 | 150 | 151 |
| 验收 | 120 | 77 | 82 | 84 |
| 交接 | 128 | 90 | 87 | 99 |

上表统计**全过且无附加失败**的份数。五入口共 728 份；另有 148 份未指定入口、136 份触发预测，不并入五入口。

**实际使用时请留意**：正式 PRD 里的建议可能在验收表中变成硬性要求；评审偶尔会漏掉复现步骤；局部复验的限制也可能被扩大到无关发布动作。交付前请核对原始约定，尤其是失败分支和授权范围。[已知问题及跟进计划](notes/skill-improvement-backlog.md)

<details>
<summary>四档明细与统计口径</summary>

| 模型与强度 | 预设全过 / 253 | 全过且无附加失败 / 253 | 稳定集检查项 | 挑战集检查项 |
| --- | ---: | ---: | ---: | ---: |
| GPT-6.2 Sol 中 | 193 | 182 | 861/883 | 336/376 |
| GPT-6.3 Astra 中 | 212 | 188 | 864/883 | 347/376 |
| GPT-6.3 Astra 高 | 224 | 202 | 869/883 | 349/376 |
| GPT-6.3 Astra Ultra | 227 | 204 | 873/883 | 353/376 |

每档 114 道稳定题、46 道挑战题、59 道补充题和 34 道触发预测。9 项本地集成另计。全过的 856 份里，80 份另有明确错误，因此全过且无附加失败为 776 份。建议与观察不算附加错误。单项检查与整题分母不同。

历史版本沿用同题同档原答，0.45 用统一口径复判。正式版相对 0.47 首轮候选，预设全过 829 → 856，全过且无附加失败 730 → 776。显式团队 PRD 后一口径从首轮的 48/60 降至 41/60，0.46 为 44/60。单轮数据不等于线上成功率，触发预测不代表宿主实测。

[评测方法](evals/README.md) · [完整历史对照](notes/evaluation-history.md) · [发布决定](notes/v0.47-stable-decision.md)

</details>

## 更新与卸载

Git 安装请在安装目录运行 `git status -sb` 和 `git remote get-url origin`。确认工作区干净、来源正确且分支符合预期，再执行 `git pull --ff-only`。**更新不会切换分支**：[main](https://github.com/NzyZzz1998/MyP-M-A/tree/main) 跟随稳定版，[test](https://github.com/NzyZzz1998/MyP-M-A/tree/test) 跟随开发进度。

手动安装请先备份本地改动和私有配置，再用目标版本替换旧目录。更新后刷新会话。卸载时从应用移除 `mypm`，或把目录移出技能搜索路径。已配置的记忆、日志和启动钩子需要[单独停用](references/local-memory-diagnostics.md)。

[更新记录](CHANGELOG.md) · [当前稳定分支](https://github.com/NzyZzz1998/MyP-M-A/tree/main) · [历史版本](notes/version-tags.md)

## 参与贡献

欢迎在 [Issues](https://github.com/NzyZzz1998/MyP-M-A/issues) 提交一个可复现的反例。比如：

> 要求“第三个导出任务改为排队”，回答却把同时运行的上限从 2 改成了 3。预期仍然最多运行 2 个，排队顺序待确认。

附上版本或提交、使用的应用、最小输入、实际和预期结果。请用虚构数据替换公司资料，不要粘贴凭据、客户信息或私有日志。提交行为改动时附上对应的验证用例，在仓库根目录运行 `pwsh -NoProfile -File ./scripts/validate-skill.ps1 -Strict`。

## 许可

本版 MyP-M-A 的自有代码、技能说明、模板和文档采用 [MIT 许可证](LICENSE)。允许使用、修改、分发和商用。分发副本或实质性部分时，请保留版权声明和许可声明。

第三方 Skill、工具及素材仍适用各自的许可，详见[扩展清单](capabilities/provider-registry.json)和[能力清单](capabilities/registry.json)。

<!-- project-status: version=0.47.0; state=local-committed -->
