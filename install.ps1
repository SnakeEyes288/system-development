# Universal System Development Skill - Auto-Installer for Windows (PowerShell)
param (
    [string]$Target = "all"
)

$ErrorActionPreference = "Stop"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

$TargetsMap = @{
    "antigravity" = "$HOME\.gemini\config\skills\system-development"
    "agents"      = "$HOME\.agents\skills\system-development"
    "claude"      = "$HOME\.claude\skills\system-development"
    "codex"       = "$HOME\.codex\skills\system-development"
}

Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host " 🚀 System Development Skill - Multi-Agent Installer" -ForegroundColor Cyan
Write-Host "==========================================================" -ForegroundColor Cyan

$Destinations = @()
if ($Target -eq "all") {
    $Destinations = $TargetsMap.Values
} elseif ($TargetsMap.ContainsKey($Target.ToLower())) {
    $Destinations = @($TargetsMap[$Target.ToLower()])
} else {
    $Destinations = @($Target)
}

$ItemsToCopy = @("SKILL.md", "CONTEXT.md", "README.md", "references", "scripts", "tests", "docs")

foreach ($dest in $Destinations) {
    if (-not (Test-Path $dest)) {
        New-Item -ItemType Directory -Path $dest -Force | Out-Null
    }
    $targetDir = (Resolve-Path -LiteralPath $dest).Path
    if ($targetDir -eq (Resolve-Path -LiteralPath $ScriptDir).Path) { continue }
    $entry = Join-Path $targetDir "SKILL.md"
    if ((Test-Path -LiteralPath $entry -PathType Leaf) -and
        (Select-String -LiteralPath $entry -Pattern '^name: system-development\s*$' -Quiet)) {
        $archive = Join-Path ([IO.Path]::GetTempPath()) ("system-development-legacy-" + [guid]::NewGuid())
        foreach ($item in @("assets/ui-catalog","references/ui-catalog.md","references/ui-matrix.md",
                            "scripts/ui_catalog.py","scripts/ui_matrix.py","tests/test_ui_catalog.py","tests/test_ui_matrix.py")) {
            $legacy = Join-Path $targetDir $item
            if (Test-Path -LiteralPath $legacy) {
                $resolved = (Resolve-Path -LiteralPath $legacy).Path
                if (-not $resolved.StartsWith(($targetDir.TrimEnd('\') + '\'), [StringComparison]::OrdinalIgnoreCase)) {
                    throw "Unexpected legacy item: $resolved"
                }
                $saved = Join-Path $archive $item
                New-Item -ItemType Directory -Path (Split-Path -Parent $saved) -Force | Out-Null
                Move-Item -LiteralPath $resolved -Destination $saved
            }
        }
        if (Test-Path -LiteralPath $archive) { Write-Host "Previous UI catalog files: $archive" }
    }
    foreach ($item in $ItemsToCopy) {
        $srcPath = Join-Path $ScriptDir $item
        if (Test-Path $srcPath) {
            Copy-Item -Path $srcPath -Destination $dest -Recurse -Force
        }
    }
    Write-Host " [OK] Installed successfully to: $dest" -ForegroundColor Green
}

Write-Host "`n🎉 Installation complete! Available to your AI Agents." -ForegroundColor Cyan
