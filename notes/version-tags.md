# MyP-M-A 版本标签索引

本文记录当前本地与远端一致的 annotated tag。Tag 用于定位历史快照，不自动表示 GitHub Release、公开发布或当前推荐版本。

| Tag | 提交 | 类型 | 说明 |
| --- | --- | --- | --- |
| `v0.15.0` | `eaf7fb2` | 历史快照 | 仓库中最早可验证版本；v0.1～v0.14 无 Git 快照 |
| `v0.16.0` | `3161010` | 历史快照 | Basic Memory 工作流接入 |
| `v0.17.0` | `eeed92c` | 历史快照 | Validation Foundation |
| `v0.18.0` | `29c5ad4` | 版本快照 | 正式版本提交 |
| `v0.19.0` | `143448f` | 版本快照 | 正式版本提交 |
| `v0.20.0` | `c0e9057` | 版本快照 | Memory 事件驱动续接 |
| `v0.21.0-record` | `8b08b7b` | 历史记录 | 没有独立 `0.21.0` 源码提交；与 v0.22 一并落盘，不可当作独立代码快照 |
| `v0.22.0` | `8b08b7b` | 版本快照 | 渐进式提示词压缩 |
| `v0.23.0` | `f96f9e4` | 版本快照 | 最终状态提交 |
| `v0.24.0` | `22ac431` | 版本快照 | 正式版本提交 |
| `v0.25.0` | `cc01732` | 版本快照 | 最终状态提交 |
| `v0.26.0` | `fb6a9a6` | 版本快照 | 最终状态提交 |
| `v0.27.0` | `fb6f7f5` | 版本快照 | 正式版本提交 |
| `v0.28.0` | `88b3f7f` | Stable 快照 | 远端状态提交 |
| `v0.29.0` | `9b4c297` | Stable 快照 | 最终模型回归记录 |
| `v0.30.0` | `1546991` | Stable 快照 | 既有 annotated tag，不移动 |
| `v0.31.0` | `b5b0222` | Stable 快照 | 既有 annotated tag，不移动 |
| `v0.32.0` | `d1f19d6` | Stable 快照 | Strategy / GTM 版本 |
| `v0.33.0` | `26e2e66` | Stable 快照 | 远端状态提交 |
| `v0.34.0` | `920662d` | Stable 快照 | 远端状态提交 |
| `v0.35.0` | `c8af239` | Stable 快照 | README 治理后的最终快照 |
| `v0.36.0` | `83e619c` | Stable 快照 | 远端状态提交 |
| `v0.37.0-archive` | `dd9cdc7` | 归档候选 | 未独立发布，随后被 v0.38 吸收 |
| `v0.38.0` | `80e6abe` | Stable 快照 | 已验证历史回退版本 |
| `v0.39.0-candidate` | `67ca5f1` | Candidate | 只保存候选历史，不表示 Stable 或 Release |
| `v0.40.0` | `3bdae56` | Stable 快照 | README 最终审定后的远端版本 tag |
| `v0.41.0` | `1272717` | Stable 快照 | 团队职责边界、评测治理与 README 收口后的已同步快照 |
| `v0.42.0` | `15d65a9` | Stable 快照 | GPT-6 Astra 专项优化；四模型全量记录及 B-01 已知缺陷随版保留，维护者接受风险晋升 |
| `v0.43.0` | `v0.43.0^{commit}` | Stable 快照 | 2026-10-19 发布；c0ab8cb 的后续状态提交，包含正式 README、路由、可选 Memory/日志和已接受风险 |
| `v0.44.0` | `e6715c2` | Stable 快照 | [维护记录](v0.44-field-maintenance.md)；v0.45.0 稳定版的回退基线 |
| `v0.45.0-preview` | `3558132` | 预览快照 | `test` 发布时的版本；[预览版原始结果](https://github.com/NzyZzz1998/MyP-M-A/tree/v0.45.0-preview#本版验证) |
| `v0.45.0` | `v0.45.0^{commit}` | Stable 快照 | 正式版内容 `68d10f8`，标签含发布记录；[版本决定](v0.45-product-engineering.md) |
| `v0.47.0` | `v0.47.0^{commit}` | Stable 快照 | 正式版内容 `0592351`，标签含发布记录；[版本决定](v0.47-stable-decision.md) |

v0.46.0 正式基线为 [6c0a78a](https://github.com/NzyZzz1998/MyP-M-A/tree/6c0a78a2535ac7c2dd71d4cdf538b72565213b4c)，未单独打标。

## 历史资料索引

查某一版当时包含什么，用上表对应的 tag。查后来补齐的实施过程，用下面的存档。两者有时不同，例如 v0.41 打 tag 后才补记了同步结果。当前状态以[路线图](mypm-roadmap.md)为准。

### 开发记录

下表原件统一取自 [v0.44.0 的 notes](https://github.com/NzyZzz1998/MyP-M-A/tree/v0.44.0/notes)，逐文件核对过 Git 对象，与移出前内容相同。存档位置不代表该版发布状态。

| 版本 | 当时的结论与依据 | 原件 |
|---|---|---|
| v0.34 | [入口预算与评测门禁验收](v0.34-acceptance.md) | [计划](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/dev_plan_v0.34.md) · [进度](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/progress_v0.34.md) · [日志](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/dev_log_v0.34.md) |
| v0.36 | [外部对标和公开案例的原始要求](v0.36-capability-ecosystem-prd.md)，试点不等于默认接入 | [计划](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/dev_plan_v0.36.md) · [进度](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/progress_v0.36.md) · [日志](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/dev_log_v0.36.md) |
| v0.37 | [事实保真](v0.37-fact-fidelity-prd.md)并入 v0.38，未独立发布 | [计划](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/dev_plan_v0.37.md) · [进度](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/progress_v0.37.md) · [日志](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/dev_log_v0.37.md) |
| v0.41 | [团队交付边界](v0.41-team-boundary-prd.md)与[评测治理验收](v0.41-governance-acceptance.md) | [计划](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/dev_plan_v0.41.md) · [进度](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/progress_v0.41.md) · [日志](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/dev_log_v0.41.md) |

本地有该 tag 时，可用 `git show v0.44.0:notes/progress_v0.37.md` 读取原件，不必切换分支。v0.38 的进度仍用于自测，v0.39、v0.40 的过程文件列入[冻结基线](v0.40-baseline.json)，v0.42 的进度与日志仍由[评分校准](v0.42-eval-calibration.md)和[发布决定](v0.42-stable-decision.md)引用。这四组保留在当前目录。

### 早期研究

- 流程与提示词：[v0.19 流程优化](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/archive/v0.19-workflow-optimization.md)、[v0.21 交接基线](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/archive/v0.21-prompt-entry-baseline.md)、[提示词架构审计](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/archive/opus-5-prompt-architecture-audit.md)。
- 交付与验证：[v0.33 执行密度计划](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/archive/v0.33-execution-density-plan.md)、[工具链烟测](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/archive/v0.33-toolchain-smoke.md)。历史工具可用性不代表当前环境。
- [PM Skill 调研](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/pm-skill-reference-notes.md)留下的关键问题是“谁在什么场景遇到了问题，样本能否支撑判断”。现行做法见[机会判断](../references/idea.md)和[数据分析](../references/data-analysis.md)。
- [阶段工具审计](https://github.com/NzyZzz1998/MyP-M-A/blob/v0.44.0/notes/stage-tooling-audit.md)记录了方案尚未确认就交给开发、自动化结果被当成真机验收等风险。现行做法见[职责边界](../references/work-mode-boundary.md)、[验收与人工补证](../references/acceptance.md)和[工具选择](../references/tooling.md)。旧文的四入口及自动生成开发计划不再是默认流程。

### 后续归档

1. 版本收口后，保留决策、验收、未关闭风险和复现所需的材料。先查脚本、清单、模板和文档引用；仍需离线读取或没有等价快照的文件留在仓库。
2. 仅剩历史查阅价值的材料，先核实远端 tag 指向的提交，再用 `git rev-parse HEAD:路径` 和 `git rev-parse 标签:路径` 比较文件对象，并确认工作区没有未提交修改。若版本标签不含后补记录，选择包含完整内容的后续快照，不移动旧标签。
3. 在此处登记原件，更新入口链接，再移出副本。检查链接、严格校验和候选运行材料、题库摘要；原件不可还原或依赖受损时保留该组。归档不改写历史结论，也不算新增行为验证。

## 边界

- 可验证的 v0.15～v0.44 版本现有 30 个 annotated tag，本地与远端一致；v0.21、v0.37、v0.39 保留记录、归档、候选后缀，不将其改写为独立 Stable 发布。
- `v0.41.0` 固定在 `127271783b0ca76f7ccd68abe6aaa07cafb9b217`；后续标签状态文档提交不移动该快照，tag 不必始终指向 main 的最新提交。
- `v0.41.0` 已同步远端；GitHub Release 尚未创建，仓库可见性不变。
- `v0.42.0` 固定在 `15d65a90c047ac7858e0df72eed3aac57108abad`；annotated tag 对象为 `1c5b035ebda747dec13e12d0ffc03ca34510c853`，已推送并读回一致。Tag 内含完整 Stable 状态、模型推荐、全量结果和 B-01 已知缺陷；后续标签记录提交不移动该快照。
- v0.42 的 `main` / `test` 已同步远端；未创建 GitHub Release，未修改仓库可见性。R7 原独立技术验收未通过的事实不因打 tag 改写。
- `v0.43.0` 与本次最终 main 状态一并发布；标签内含本索引，提交身份使用 Git 原生解引用 `git rev-parse 'v0.43.0^{commit}'`，不填写自引用的未来哈希。后续 main 前进不移动该标签。发布记录见 [Stable 决定](v0.43-stable-decision.md)。
- v0.43 本次未推进远端 test，未改旧标签，未创建 GitHub Release；技术判定仍为部分通过，已知风险接受不等于修复。仅继承既有回归，本次没有新增回归。
- `v0.44.0` 的 annotated tag 对象为 `98bd3397c69d5d364f8b841ebbe3e4da332c95d7`，解引用为 `e6715c2ad35fd3b00d86ca6a71719cc58ff5d1ae`。候选分支不计入标签。
- 本索引不补造不存在的 v0.1～v0.14，也不把 v0.21 写成独立源码快照。
- 已推送 tag 不移动、不覆盖；后续 tag、Release 与仓库发布继续分别授权。
