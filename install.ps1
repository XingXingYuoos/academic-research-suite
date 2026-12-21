param(
    [string[]]$Targets = @(
        (Join-Path $HOME ".agents\skills\academic-research-suite"),
        (Join-Path $HOME ".claude\skills\academic-research-suite"),
        (Join-Path $HOME ".codex\skills\academic-research-suite")
    )
)
$ErrorActionPreference = "Stop"
$src = Join-Path $PSScriptRoot "skills\academic-research-suite"
if (-not (Test-Path (Join-Path $src "SKILL.md"))) {
    $src = $PSScriptRoot
}
$geminiSkills = Join-Path $HOME ".gemini\config\skills"
if (Test-Path (Split-Path -Parent $geminiSkills)) {
    $Targets += (Join-Path $geminiSkills "academic-research-suite")
}

$items = @("SKILL.md", "README.md", "agents", "figure_gallery", "references", "scripts", "templates")

foreach ($dst in $Targets) {
    $parent = Split-Path -Parent $dst
    if (-not (Test-Path $parent)) { New-Item -ItemType Directory -Force -Path $parent | Out-Null }
    if (Test-Path $dst) { Remove-Item -Recurse -Force $dst }
    New-Item -ItemType Directory -Force -Path $dst | Out-Null
    foreach ($it in $items) {
        $p = Join-Path $src $it
        if (Test-Path $p) { Copy-Item -Path $p -Destination $dst -Recurse -Force }
    }
    Write-Host "Installed -> $dst"
}

$py = Get-Command python -ErrorAction SilentlyContinue
if ($py) {
    & $py.Source -X utf8 (Join-Path $Targets[0] "scripts\verify_suite.py")
}
