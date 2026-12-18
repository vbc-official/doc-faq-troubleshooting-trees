<#
.SYNOPSIS
PowerShell runner for standalone skill repository doc-faq-troubleshooting-trees.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/doc-faq-troubleshooting-trees'
)

$ErrorActionPreference = 'Stop'
$SkillId = '422'
$SkillSlug = 'doc-faq-troubleshooting-trees'
$RepoUrl = 'https://github.com/vbc-official/doc-faq-troubleshooting-trees.git'

$RequiredInputs = @(
    @{ Field = 'Top Symptoms / Tickets'; Detail = 'Exact error messages, HTTP codes, or user-visible failure symptoms.' },
    @{ Field = 'Diagnostic Checks'; Detail = 'Logs, CLI commands, UI indicators, or settings to inspect to narrow down causes.' },
    @{ Field = 'Verified Fixes & Workarounds'; Detail = 'Concrete steps to resolve each root cause and when to escalate.' },
    @{ Field = 'Escalation Path'; Detail = 'What diagnostic bundle/info the user should attach if they still need support.' }
)
$Checklist = @(
    'Symptom-indexed Troubleshooting Guide with Quick Triage Table and binary diagnostic steps.',
    'Mermaid decision tree (optional/helpful for multi-branch flows).',
    'Verified Fix + Confirmation step for every root cause.',
    'Escalation checklist specifying exact diagnostic info to gather.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Building Symptom-to-Fix Troubleshooting Decision Trees and FAQs'
            Category = 'Technical & Business Writing'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
