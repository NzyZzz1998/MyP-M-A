$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
function Read-Text([string]$Path) { Get-Content -LiteralPath (Join-Path $root $Path) -Raw -Encoding UTF8 }
function Assert-Guards([string]$Prompt, [string]$Acceptance, [string]$Visual, [string]$Local, [string]$Review, [string]$Data, [string]$Workflow, [string]$Prd, [string]$Idea) {
    foreach ($pair in @(
        @($Prompt, '只核对不等于授权补测'),
        @($Prompt, '关键检查实际失败则停受影响步骤及依赖'),
        @($Prd, '分开判定正文是否可评审、哪些需求可开发'),
        @($Prd, '用户要全文且功能、目标、主流程已定，交完整评审稿'),
        @($Prd, '本轮交付正式 PRD 正文'),
        @($Prd, '待批准不等于待设计'),
        @($Prd, '只阻塞依赖该决定的动作'),
        @($Prd, '已知处理敏感数据且安全边界未清先收敛'),
        @($Prd, '不假定安全，不因猜测推迟全文'),
        @($Prd, '未定义则待确认，不推断正反结果'),
        @($Prd, '本期不做只限制新增交付，不改变既有行为'),
        @($Prd, '明确禁止或有适用强制依据才要求阻止并验收'),
        @($Prd, '状态表、按钮、接口和验收均不得擅定允许或拒绝'),
        @($Acceptance, '不用“全部补齐”捆绑建议'),
        @($Acceptance, '替代文本有合同或强制依据才必验，否则单列建议'),
        @($Visual, '有明确要求则必验替代文本，否则另列建议'),
        @($Prd, '浏览器验证证据或未测项回填'),
        @($Prd, '不把载体或存放位置列为关闭条件'),
        @($Prd, '核算所需的内部信息不自动成为用户可见字段或新的输出要求'),
        @($Acceptance, '既有成果不倒套新制图标准'),
        @($Visual, '只约定离线可见时不指定实现'),
        @($Idea, '按失效影响和未知程度排序'),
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
        @($Review, '图内独立的待核实区'),
        @($Review, '不连入事实链'),
        @($Review, '把定向测试或最小复现对应到该路径'),
        @($Visual, '同一画布内分区'),
        @($Visual, '只证明被点名，不证明存在'),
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
    @{i=0;t='关键检查实际失败则停受影响步骤及依赖'},
    @{i=7;t='分开判定正文是否可评审、哪些需求可开发'},
    @{i=7;t='用户要全文且功能、目标、主流程已定，交完整评审稿'},
    @{i=7;t='本轮交付正式 PRD 正文'},
    @{i=7;t='待批准不等于待设计'},
    @{i=7;t='只阻塞依赖该决定的动作'},
    @{i=7;t='已知处理敏感数据且安全边界未清先收敛'},
    @{i=7;t='不假定安全，不因猜测推迟全文'},
    @{i=7;t='未定义则待确认，不推断正反结果'},
    @{i=7;t='本期不做只限制新增交付，不改变既有行为'},
    @{i=7;t='明确禁止或有适用强制依据才要求阻止并验收'},
    @{i=7;t='状态表、按钮、接口和验收均不得擅定允许或拒绝'},
    @{i=1;t='不用“全部补齐”捆绑建议'},
    @{i=1;t='替代文本有合同或强制依据才必验，否则单列建议'},
    @{i=2;t='有明确要求则必验替代文本，否则另列建议'},
    @{i=7;t='浏览器验证证据或未测项回填'},
    @{i=7;t='不把载体或存放位置列为关闭条件'},
    @{i=7;t='核算所需的内部信息不自动成为用户可见字段或新的输出要求'},
    @{i=1;t='既有成果不倒套新制图标准'},
    @{i=2;t='只约定离线可见时不指定实现'},
    @{i=8;t='按失效影响和未知程度排序'},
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
    @{i=4;t='图内独立的待核实区'}, @{i=4;t='不连入事实链'},
    @{i=4;t='把定向测试或最小复现对应到该路径'},
    @{i=2;t='同一画布内分区'}, @{i=2;t='只证明被点名，不证明存在'},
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
$reviewRubrics = @{
    'CH-26' = '写入请求.*同名.*关联'
    'CH-31' = '要求.*不能.*证据'
    'CH-35' = '图内.*四类.*图外'
    'CH-37' = '同一画布.*分别核验'
}
foreach ($id in $reviewRubrics.Keys) {
    $cases = @($challenge | Where-Object { $_.id -eq $id })
    if ($cases.Count -ne 1 -or -not ($cases[0].expectations -match $reviewRubrics[$id])) {
        throw "Missing review rubric: $id"
    }
}
if (($challenge | Where-Object { $_.id -eq 'CH-37' }).expectations -match '拆成两张图|保留表格或') {
    throw 'CH-37 cannot force separate canvases or a table'
}
$counts = @($challenge | Where-Object { $_.id -eq 'CH-25' } | ForEach-Object { $_.expectations })
if (-not ($counts -match '待补证.*待决策.*分开.*未关闭') -or ($counts -match '不写成只有')) {
    throw 'CH-25 must distinguish evidence gaps, pending decisions and total unresolved items'
}
foreach ($case in @($stable | Where-Object { $_.id -in @(39,53) }) + @($challenge | Where-Object { $_.id -eq 'CH-10' })) {
    if (($case.expectations -join '') -match '未签名安装器(不能|不得)') { throw "Blanket signature ban remains: $($case.id)" }
}
Write-Host "Post-regression text guards passed: current plus $($mutations.Count) negative mutations and 3 signing rubrics; not model behavior."
