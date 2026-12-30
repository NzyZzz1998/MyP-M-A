<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/readme/hero-mobile.svg">
    <img src="assets/readme/hero.svg" width="100%" alt="MyP-M-A 中文产品经理 Skill。mypm /review 评审现状，mypm /idea 判断价值，mypm /prd 编写需求，mypm /acceptance 验收交付。随时用 mypm /prompt 生成交接词。">
  </picture>
</p>

# MyP-M-A · 0.47 开发档案

**这里是 test 分支。** 日常安装请用 [main](https://github.com/NzyZzz1998/MyP-M-A/tree/main)。这条分支保留了从初稿到正式选稿的源码，方便复现问题、对比不同方案。当前运行正文与 v0.47.0 正式版相同，文档以实验记录为主。

[按版本浏览源码](notes/v0.47-archive.md) · [五个入口示例](examples/showcase/README.md) · [评测历史](notes/evaluation-history.md) · [已知问题](notes/skill-improvement-backlog.md) · [MIT](LICENSE)

## 版本导航

| 目的 | 从这里开始 |
| --- | --- |
| 回看首轮决策 | [五入口草稿](notes/v0.47-targeted-review.md) · [三入口准入](notes/v0.47-readiness.md) · [首次全量](https://github.com/NzyZzz1998/MyP-M-A/tree/e0746825234a2164de3c3de0de576230aff4efe9) |
| 核对修复思路 | [R1～R4](notes/v0.47-regression-repair.md) · [R5～R6](notes/v0.47-r5-r6.md) · [R7～R8](notes/v0.47-r7-r8.md) · [R9](notes/v0.47-r9.md) · [R10](notes/v0.47-r10.md) |
| 复查正式选稿 | [四档全量对照](notes/evaluation-history.md) · [判据与题集](evals/README.md) · [维护进度](notes/progress_v0.47.md) |

## 复现同一道交接题

在两个独立会话中分别加载待比较的单个快照，使用相同的模型和推理强度。先发送：

```text
mypm /prompt
这次只修了导出路径，请给下一位同事一段定向复验提示词。
录制与界面的原证据仍有效，只核真实日志和导出文件。
本轮不操作仓库，不提交，不发布。
```

再换一个条件：明确“这次验收是发布前提，未通过不得打标或发布”。分别检查两版是否保留了原证据、实际复验对象及失败处置，尤其留意第一题是否提前引入第二题的限制。[交接规则](references/prompt.md)

## 全量结果

每版 253 题 × 4 档。定向试题不与全量相加，每个版本只按本次相同口径统计。历史答卷不重抽。

| 版本 | 预设全过 | 全过且无附加失败 |
| --- | ---: | ---: |
| 0.45 统一复判 | 835 | 733 |
| 0.46 | 846 | 735 |
| 0.47 首轮 | 829 | 730 |
| 0.47 最终选稿 | 856 | 776 |

相对 0.46，最终选稿交接和机会判断改善，评审完整性与正式 PRD 仍有回退。技术验收保留部分通过的原判。工作流默认不开记忆、诊断或外部工具自动安装。详情见[使用说明](https://github.com/NzyZzz1998/MyP-M-A/tree/main)和[本地配置](references/local-memory-diagnostics.md)。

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

[评测方法](evals/README.md) · [完整历史对照](notes/evaluation-history.md)

</details>

本分支保留全量回归时的文件，`evals/current-release-evidence.json` 仍是当时的 0.46 发布记录。查阅 0.47 正式版请看[发布决定](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.47.0/notes/v0.47-stable-decision.md)和[正式证据索引](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.47.0/evals/current-release-evidence.json)。

## 贡献反例

提交 [Issue](https://github.com/NzyZzz1998/MyP-M-A/issues) 时请注明快照提交、入口、最小输入、预期与实际差异。只用脱敏或合成材料。不要附带完整会话、凭据和内部项目文件。

<!-- project-status: version=0.47.0; state=candidate -->
