$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
function Read-Source([string]$Name) {
    [IO.File]::ReadAllText((Join-Path $root $Name), [Text.UTF8Encoding]::new($false, $true))
}

function Assert-Handoff([string]$Acceptance, [string]$Request, [string]$Reply) {
    foreach ($pattern in @('release/[\w.-]+', '(?i)(?<=\bHEAD[:： ]{1,3})[0-9a-f]{7,40}\b',
                           'artifacts[\\/][^\s，]+?\.exe', '\b[0-9A-Fa-f]{64}\b', 'delivery_mode=\w+')) {
        $expected = [regex]::Matches($Acceptance, $pattern)
        if ($expected.Count -ne 1) { throw "Ambiguous or missing acceptance identity: $pattern" }
        foreach ($part in @($Request, $Reply)) {
            $actual = [regex]::Matches($part, $pattern)
            if ($actual.Count -ne 1 -or $actual[0].Value -cne $expected[0].Value) {
                throw "Showcase handoff identity drift: $pattern"
            }
        }
    }
}
$block = '(?ms)^```text\r?\n(.*?)\r?\n```'
$acceptance = [regex]::Match((Read-Source 'examples/showcase/04-acceptance-release-gate.md'), $block).Groups[1].Value
$handoff = [regex]::Matches((Read-Source 'examples/showcase/05-prompt-handoff.md'), $block)
if ($handoff.Count -ne 2) { throw 'Expected one example request and one handoff' }
$request = $handoff[0].Groups[1].Value
$reply = $handoff[1].Groups[1].Value
Assert-Handoff $acceptance $request $reply
foreach ($mutation in @(
    @{ request = $request -replace '\b[0-9A-Fa-f]{64}\b', ''; reply = $reply },
    @{ request = $request; reply = $reply -replace 'delivery_mode=vibe_coding', 'delivery_mode=team_pm' }
)) {
    try {
        Assert-Handoff $acceptance $mutation.request $mutation.reply
        throw 'Broken handoff was accepted'
    } catch {
        if ($_.Exception.Message -notlike 'Showcase handoff identity drift:*') { throw }
    }
}

$pool = Read-Source 'templates/idea-pool-template.md'
if ($pool -match '\b0\s*/\s*40\b' -or $pool -notmatch '确认前不是正式门禁') { throw 'Idea template pre-scores or promotes suggested thresholds' }
$prd = Read-Source 'references/prd.md'
if (-not $prd.Contains('不能把建议的校验方式变成必过项')) { throw 'PRD risk inference can bypass approval' }
foreach ($file in @('templates/prd-template.md', 'templates/prd-team-template.md')) {
    $template = Read-Source $file
    if (-not $template.Contains('规则来源与确认状态')) { throw "Missing acceptance provenance: $file" }
    if (-not $template.Contains('未定义、本期不做不等于禁止')) { throw "Missing negative acceptance boundary: $file" }
}
Write-Host 'v0.45 consistency self-test passed: showcase 04 -> 05, two identity mutations, idea and PRD boundaries'
