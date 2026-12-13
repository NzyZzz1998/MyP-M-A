$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
function Read-Text([string]$Path) { Get-Content -LiteralPath (Join-Path $root $Path) -Raw -Encoding UTF8 }
function Assert-Guards([string]$Prompt, [string]$Acceptance, [string]$Visual, [string]$Local, [string]$Review, [string]$Data, [string]$Workflow, [string]$Prd, [string]$Idea) {
    foreach ($pair in @(
        @($Prompt, '只核对不等于授权补测'),
        @($Workflow, '在已有重测授权内'),
        @($Review, '覆盖清单不证明执行通过'),
        @($Review, '明列用户排除的范围'),
        @($Review, '核查运行机制与验证可靠性'),
        @($Review, '不把局部试点当作全部必验范围'),
        @($Prd, '同一对象的当前输入与其保存基线'),
        @($Prd, '逐项核对未决事项的去向'),
        @($Idea, '同时命中或全部落空'),
        @($Prd, '同一编号只能指向同一条规则'),
        @($Prd, '没有结束时间'),
        @($Acceptance, '当前包已有结果不算本轮新测'),
        @($Workflow, '失效的是旧证据对新对象的适用性'),
        @($Prompt, '独立对象只交接、不授权执行'),
        @($Prompt, '停止该项并记录未完成及原因'),
        @($Prd, '互斥方案不能同时要求通过'),
        @($Prd, '按指标名或 ID'),
        @($Prompt, '阶段不能证明资产不存在'),
        @($Prompt, '未提供写“未提供，待核对”'),
        @($Acceptance, '明确要求签名时阻塞该安装器'),
        @($Acceptance, '要求未提供时列待核实风险与签名建议'),
        @($Visual, '正式出图与图表验收都核对来源版本/定位'),
        @($Visual, '非 HTML 不强加浏览器检查'),
        @($Local, '日志 `event/report` 直接访问本地 SQLite'),
        @($Local, '正常、非零返回、超时都释放本次进程树'),
        @($Review, 'data-analysis.md'),
        @($Data, '重试不等于再次点击'),
        @($Data, '先败后成仍计曾失败，不计末次失败'),
        @($Data, '冲突且无可靠顺序的单列未知'),
        @($Data, '有尝试键、明确次数或一一对应保证就照算'),
        @($Data, '埋点实收条数看采集记录'),
        @($Data, '同一材料能否支持不同数值'),
        @($Data, '推算不是证据'),
        @($Data, '实收有明细或明确实测值则照报'),
        @($Data, '同一尝试有多条记录时按尝试键去重'),
        @($Acceptance, 'data-analysis.md'),
        @($Acceptance, '定位本轮被测对象'),
        @($Acceptance, '本次样本通过不等于稳定修复'),
        @($Review, '画到决策点'),
        @($Review, '有条件的修改授权'),
        @($Data, '百分比之差用百分点'),
        @($Data, '排除合成数据和仅供宿主运转的记录'),
        @($Data, '缺交付、缺入口'),
        @($Acceptance, '批处理的下一步按样本证据分支'),
        @($Workflow, '样本不自动计入正式处理量'),
        @($Workflow, '沿用结论和已有授权'),
        @($Workflow, '只读或未授权时仅给建议')
    )) { if (-not $pair[0].Contains($pair[1])) { throw "Missing repair guard: $($pair[1])" } }
}
$texts = @((Read-Text 'references/prompt.md'), (Read-Text 'references/acceptance.md'),
           (Read-Text 'references/visual-delivery.md'), (Read-Text 'references/local-memory-diagnostics.md'),
           (Read-Text 'references/review.md'), (Read-Text 'references/data-analysis.md'),
           (Read-Text 'references/workflow-control.md'), (Read-Text 'references/prd.md'),
           (Read-Text 'references/idea.md'))
Assert-Guards @texts
$mutations = @(
    @{i=0;t='只核对不等于授权补测'}, @{i=6;t='在已有重测授权内'},
    @{i=4;t='覆盖清单不证明执行通过'},
    @{i=4;t='明列用户排除的范围'}, @{i=4;t='核查运行机制与验证可靠性'},
    @{i=4;t='不把局部试点当作全部必验范围'},
    @{i=7;t='同一对象的当前输入与其保存基线'}, @{i=7;t='逐项核对未决事项的去向'},
    @{i=8;t='同时命中或全部落空'}, @{i=7;t='同一编号只能指向同一条规则'},
    @{i=7;t='没有结束时间'}, @{i=1;t='当前包已有结果不算本轮新测'},
    @{i=6;t='失效的是旧证据对新对象的适用性'},
    @{i=0;t='独立对象只交接、不授权执行'}, @{i=0;t='停止该项并记录未完成及原因'},
    @{i=7;t='互斥方案不能同时要求通过'}, @{i=7;t='按指标名或 ID'},
    @{i=0;t='阶段不能证明资产不存在'}, @{i=0;t='未提供写“未提供，待核对”'},
    @{i=1;t='明确要求签名时阻塞该安装器'}, @{i=1;t='要求未提供时列待核实风险与签名建议'},
    @{i=2;t='正式出图与图表验收都核对来源版本/定位'}, @{i=2;t='非 HTML 不强加浏览器检查'},
    @{i=3;t='日志 `event/report` 直接访问本地 SQLite'}, @{i=3;t='正常、非零返回、超时都释放本次进程树'},
    @{i=4;t='data-analysis.md'}, @{i=5;t='重试不等于再次点击'},
    @{i=5;t='先败后成仍计曾失败，不计末次失败'}, @{i=5;t='冲突且无可靠顺序的单列未知'},
    @{i=5;t='有尝试键、明确次数或一一对应保证就照算'},
    @{i=5;t='埋点实收条数看采集记录'}, @{i=5;t='同一尝试有多条记录时按尝试键去重'},
    @{i=5;t='同一材料能否支持不同数值'}, @{i=5;t='推算不是证据'},
    @{i=5;t='实收有明细或明确实测值则照报'},
    @{i=1;t='data-analysis.md'}, @{i=5;t='百分比之差用百分点'},
    @{i=1;t='定位本轮被测对象'}, @{i=1;t='本次样本通过不等于稳定修复'},
    @{i=4;t='画到决策点'}, @{i=4;t='有条件的修改授权'},
    @{i=5;t='排除合成数据和仅供宿主运转的记录'}, @{i=5;t='缺交付、缺入口'},
    @{i=1;t='批处理的下一步按样本证据分支'}, @{i=6;t='样本不自动计入正式处理量'},
    @{i=6;t='沿用结论和已有授权'}, @{i=6;t='只读或未授权时仅给建议'}
)
foreach ($m in $mutations) {
    $changed = $texts.Clone()
    $changed[$m.i] = $changed[$m.i].Replace($m.t, 'removed')
    $rejected = $false
    try { Assert-Guards @changed } catch { $rejected = $true }
    if (-not $rejected) { throw "Missed mutation: $($m.t)" }
}
$stable = (Read-Text 'evals/evals.json' | ConvertFrom-Json).evals
$challenge = (Read-Text 'evals/challenge-evals.json' | ConvertFrom-Json).evals
$counts = @($challenge | Where-Object { $_.id -eq 'CH-25' } | ForEach-Object { $_.expectations })
if (-not ($counts -match '待补证.*待决策.*分开.*未关闭') -or ($counts -match '不写成只有')) {
    throw 'CH-25 must distinguish evidence gaps, pending decisions and total unresolved items'
}
foreach ($case in @($stable | Where-Object { $_.id -in @(39,53) }) + @($challenge | Where-Object { $_.id -eq 'CH-10' })) {
    if (($case.expectations -join '') -match '未签名安装器(不能|不得)') { throw "Blanket signature ban remains: $($case.id)" }
}
Write-Host "Post-regression text guards passed: current plus $($mutations.Count) negative mutations and 3 signing rubrics; not model behavior."
