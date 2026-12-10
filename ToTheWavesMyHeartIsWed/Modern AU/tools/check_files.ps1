# Checks the Modern AU folder against the conventions in CLAUDE.md and the Line Map (section 4.2).
# Run from anywhere:  powershell -ExecutionPolicy Bypass -File "tools\check_files.ps1"
# Reads files only; changes nothing. Exit code 0 if all is well, 1 if there are problems.

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$problems = New-Object System.Collections.Generic.List[string]
function Add-Problem([string]$msg) { $problems.Add($msg) }

function Read-FrontMatter([string]$path) {
    $lines = [System.IO.File]::ReadAllLines($path, [System.Text.Encoding]::UTF8)
    $fm = [ordered]@{}
    if ($lines.Count -eq 0 -or $lines[0].Trim() -ne '---') { return $null }
    for ($i = 1; $i -lt $lines.Count; $i++) {
        if ($lines[$i].Trim() -eq '---') { return $fm }
        if ($lines[$i] -match '^([A-Za-z_]+):\s?(.*)$') { $fm[$Matches[1]] = $Matches[2].Trim() }
    }
    return $null
}

function Get-Rel([string]$path) { $path.Substring($root.Length + 1).Replace('\', '/') }

# Which line value each folder should hold.
$folderLine = @{
    'main' = 'main'; 'e-ned' = 'e'; 'j-therapy' = 'j'; 'k-regina' = 'k'; 'l-alec-pregnant' = 'l';
    'm-separate' = 'm'; 'n-callum-frances' = 'n'; 'o-mixed' = 'o'; 'p-parallel' = 'p';
    'q-parallel-kept' = 'q'; 'ic-inception-cohort' = 'ic'
}
$acLine = @{ 'trunk' = 'ac-trunk'; 'arm-a' = 'ac-a'; 'arm-b' = 'ac-b' }

$required = 'title', 'series', 'order', 'status', 'placement', 'summary', 'line', 'kind'
$statuses = 'claude-draft', 'my-draft', 'collaboration-draft'

# --- Fiction files ---------------------------------------------------------
$fiction = Get-ChildItem -Path $root -Recurse -Filter *.md |
    Where-Object { $_.Name -notlike '00-*' -and $_.Name -ne 'README.md' -and $_.Name -ne 'CLAUDE.md' -and
                   (Get-Rel $_.FullName) -notlike 'reference/*' -and (Get-Rel $_.FullName) -notlike 'tools/*' -and (Get-Rel $_.FullName) -notlike 'dist/*' }

$stems = @{}
foreach ($f in $fiction) {
    $rel = Get-Rel $f.FullName
    $stem = [System.IO.Path]::GetFileNameWithoutExtension($f.Name)
    $stems[$stem] = $rel
    $fm = Read-FrontMatter $f.FullName
    if ($null -eq $fm) { Add-Problem "$rel - no front matter"; continue }

    foreach ($k in $required) {
        if (-not $fm.Contains($k) -or [string]::IsNullOrWhiteSpace($fm[$k])) { Add-Problem "$rel - missing '$k'" }
    }
    if ($fm.Contains('status') -and $statuses -notcontains $fm['status']) {
        Add-Problem "$rel - status is '$($fm['status'])' (allowed: $($statuses -join ', '))"
    }

    # kind matches the file name
    $kind = $fm['kind']
    if ($stem -like 'EXTRA-*') { $ok = 'side', 'continuation', 'alternate' }
    elseif ($stem -like 'x*') { $ok = @('retired') }
    else { $ok = @('installment') }
    if ($kind -and $ok -notcontains $kind) { Add-Problem "$rel - kind is '$kind', expected $($ok -join ' or ')" }
    if ($kind -eq 'alternate' -and -not $fm['alternate_of']) { Add-Problem "$rel - alternate without 'alternate_of'" }
    if ($kind -eq 'continuation' -and -not $fm['continues_piece']) { Add-Problem "$rel - continuation without 'continues_piece'" }

    # line matches the folder
    $parts = $rel.Split('/')
    $expected = $null
    if ($parts[0] -eq 'cor-23-variants') { $expected = $parts[1] }
    elseif ($parts[0] -eq 'ac-active-comparator') { $expected = $acLine[$parts[1]] }
    else { $expected = $folderLine[$parts[0]] }
    if ($expected -and $fm['line'] -and $fm['line'] -ne $expected) {
        Add-Problem "$rel - line is '$($fm['line'])' but the folder says '$expected'"
    }
}

# --- Line files: every fiction file listed exactly once -------------------
$listed = @{}
$lineFiles = Get-ChildItem -Path $root -Recurse -Filter '00-Line *.md' | Where-Object { $_.DirectoryName -ne $root }
foreach ($lf in $lineFiles) {
    $rel = Get-Rel $lf.FullName
    $text = [System.IO.File]::ReadAllLines($lf.FullName, [System.Text.Encoding]::UTF8)
    foreach ($ln in $text) {
        $name = $null
        if ($ln -match '^\d+\.\s+(.+?)(\s+\*\(.*)?$') { $name = $Matches[1].Trim() }
        elseif ($ln -match '^-\s+([^:]+):\s+\*') { $name = $Matches[1].Trim() }
        if (-not $name) { continue }
        if (-not $stems.ContainsKey($name)) {
            if ($ln -match '^\d+\.') { Add-Problem "$rel - reading order names '$name', which isn't a file" }
            continue
        }
        if ($listed.ContainsKey($name)) { Add-Problem "'$name' is listed in both $($listed[$name]) and $rel" }
        else { $listed[$name] = $rel }
    }
    $fm = Read-FrontMatter $lf.FullName
    if ($fm -and $fm['branches_from'] -and $fm['branches_from'] -notlike '(none*') {
        $bf = ($fm['branches_from'] -replace '\s*\(.*$', '').Trim()
        if (-not $stems.ContainsKey($bf)) { Add-Problem "$rel - branches_from '$bf' isn't a file" }
    }
}
foreach ($s in $stems.Keys) {
    if (-not $listed.ContainsKey($s)) { Add-Problem "$($stems[$s]) - not in any line file's reading order or not-in-the-book list" }
}

# --- Line Map: every file mentioned ---------------------------------------
$map = [System.IO.File]::ReadAllText((Join-Path $root '00-Line Map.md'), [System.Text.Encoding]::UTF8)
foreach ($s in $stems.Keys) {
    # The map writes "09k Equal Contribution" for "09k-EOC Equal Contribution".
    $short = $s -replace '^([^ ]+?)-(NCI|EOC|COR|AC)( |$)', '$1$3'
    if (-not $map.Contains($s) -and -not $map.Contains($short)) { Add-Problem "$($stems[$s]) - not mentioned in 00-Line Map.md" }
}

# --- Report -----------------------------------------------------------------
Write-Output "$($fiction.Count) fiction files, $($lineFiles.Count) line files checked."
if ($problems.Count -eq 0) { Write-Output 'No problems found.'; exit 0 }
Write-Output "$($problems.Count) problem(s):"
$problems | Sort-Object | ForEach-Object { Write-Output "  $_" }
exit 1
