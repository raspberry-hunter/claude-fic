# Builds the Modern AU EPUBs from the line files (Line Map section 5 and 6a).
#
#   powershell -ExecutionPolicy Bypass -File "tools\build_epubs.ps1"            # build books whose files changed
#   powershell -ExecutionPolicy Bypass -File "tools\build_epubs.ps1" -Force     # rebuild everything
#   powershell -ExecutionPolicy Bypass -File "tools\build_epubs.ps1" -Book "line e"   # only books whose title contains this
#   powershell -ExecutionPolicy Bypass -File "tools\build_epubs.ps1" -List      # list books and word counts, build nothing
#
# Each line file's "Reading order" is the manifest. A line file may hold several books ("### Book N: *Title*");
# otherwise its book_title is the title. Books go to dist\ (ignored by git). Needs Pandoc.
# This file is ASCII on purpose: Windows PowerShell 5.1 misreads non-ASCII in scripts saved without a BOM.

param(
    [string[]]$Book,
    [switch]$Force,
    [switch]$List,
    [string]$Author = 'C',
    [string]$OutDir
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
if (-not $OutDir) { $OutDir = Join-Path $root 'dist' }
$css = Join-Path $PSScriptRoot 'epub.css'
$utf8 = New-Object System.Text.UTF8Encoding($false)

$DOT = [string][char]0x00B7      # middle dot
$ARROW = [string][char]0x2192    # right arrow
$extraKinds = 'side', 'continuation', 'alternate', 'retired'

function Read-Text([string]$path) { [System.IO.File]::ReadAllText($path, [System.Text.Encoding]::UTF8) }

function Split-FrontMatter([string]$text) {
    $text = $text -replace "`r`n", "`n"
    $fm = [ordered]@{}
    $body = $text
    if ($text.StartsWith("---`n")) {
        $end = $text.IndexOf("`n---`n", 4)
        if ($end -gt 0) {
            foreach ($l in $text.Substring(4, $end - 4).Split("`n")) {
                if ($l -match '^([A-Za-z_]+):\s?(.*)$') { $fm[$Matches[1]] = $Matches[2].Trim() }
            }
            $body = $text.Substring($end + 5)
        }
    }
    return @{ fm = $fm; body = $body }
}

# --- Index the fiction files by name -----------------------------------------
$files = @{}
Get-ChildItem -Path $root -Recurse -Filter *.md | Where-Object {
    $rel = $_.FullName.Substring($root.Length + 1)
    $_.Name -notlike '00-*' -and $_.Name -ne 'README.md' -and $_.Name -ne 'CLAUDE.md' -and
    $rel -notlike 'reference\*' -and $rel -notlike 'tools\*' -and $rel -notlike 'dist\*'
} | ForEach-Object { $files[[System.IO.Path]::GetFileNameWithoutExtension($_.Name)] = $_.FullName }

# --- Parse the line files into books ------------------------------------------
function New-BookObj([string]$title, [string]$lineFile) {
    return [pscustomobject]@{ Title = $title; LineFile = $lineFile; Previously = $null; Prologue = $null
                              Entries = New-Object System.Collections.ArrayList }
}

function Get-Books([string]$lineFile) {
    $parsed = Split-FrontMatter (Read-Text $lineFile)
    $lines = $parsed.body.Split("`n")
    $books = New-Object System.Collections.ArrayList
    $cur = $null
    $section = ''
    $linePrev = ''
    foreach ($ln in $lines) {
        if ($ln -match '^## (.+)$') { $section = $Matches[1].Trim(); continue }
        if ($section -eq 'Previously' -and $ln.Trim()) { $linePrev += ($ln.Trim() + "`n`n") }
        if ($section -ne 'Reading order') { continue }

        if ($ln -match '^### Book \d+:\s*\*(.+?)\*') {
            $cur = New-BookObj $Matches[1] $lineFile; [void]$books.Add($cur); continue
        }
        if (-not $cur -and $ln.Trim()) {
            if ($ln -match '^(Two|Three|Four|Five) books') { continue }
            $cur = New-BookObj $parsed.fm['book_title'] $lineFile; [void]$books.Add($cur)
        }
        if (-not $cur) { continue }
        $last = $null
        if ($cur.Entries.Count -gt 0) { $last = $cur.Entries[$cur.Entries.Count - 1] }

        if ($ln -match '^### (.+)$') {
            [void]$cur.Entries.Add([pscustomobject]@{ Type = 'group'; Title = $Matches[1].Trim(); Previously = $null; Premise = $null; Special = $false })
        } elseif ($ln -match '^\*\*(.+?)\*\*') {
            [void]$cur.Entries.Add([pscustomobject]@{ Type = 'group'; Title = $Matches[1].Trim(); Previously = $null; Premise = $null; Special = $false })
        } elseif ($ln -match '^(Outtakes|Alternates)\b') {
            [void]$cur.Entries.Add([pscustomobject]@{ Type = 'group'; Title = $Matches[1]; Previously = $null; Premise = $null; Special = $true })
        } elseif ($ln -match '^\*Previously:\*\s*(.+)$') {
            if ($last -and $last.Type -eq 'group') { $last.Previously = $Matches[1].Trim() } else { $cur.Previously = $Matches[1].Trim() }
        } elseif ($ln -match '^\*What changes:\*\s*(.+)$') {
            if ($last -and $last.Type -eq 'group') { $last.Premise = $Matches[1].Trim() }
        } elseif ($ln -match '^Prologue[^:]*:\s*(.+?), from the start up to and including "(.+?)"') {
            $cur.Prologue = [pscustomobject]@{ Stem = $Matches[1].Trim(); EndLine = $Matches[2] }
        } elseif ($ln -match '^\d+\.\s+(.+?)(\s+\*\(.*)?$') {
            [void]$cur.Entries.Add([pscustomobject]@{ Type = 'item'; Stem = $Matches[1].Trim() })
        } elseif ($ln -match '^-\s+([^:]+):\s+\*') {
            [void]$cur.Entries.Add([pscustomobject]@{ Type = 'item'; Stem = $Matches[1].Trim() })
        }
    }
    # A single-book line without its own "Previously" lines uses the line file's Previously section,
    # unless that says there is none or points to the groups.
    if ($books.Count -eq 1 -and -not $books[0].Previously) {
        $groupsHave = @($books[0].Entries | Where-Object { $_.Type -eq 'group' -and $_.Previously }).Count -gt 0
        $lp = $linePrev.Trim()
        if (-not $groupsHave -and $lp -and $lp -notmatch '^(None|See each)') { $books[0].Previously = $lp }
    }
    return $books
}

# --- Turn one file into book text -------------------------------------------
function Convert-Body([string]$body, [string]$endLine) {
    $out = New-Object System.Text.StringBuilder
    $seenTitle = $false
    $esc = { param($t) $t = $t.Trim() -replace '^(\d+|[IVXLCDMivxlcdm]+)\.', '$1\.'; return ($t -replace '^([-+*])\s', '\$1 ') }
    foreach ($ln in $body.Split("`n")) {
        if (-not $seenTitle -and $ln -match '^# ') { $seenTitle = $true; continue }
        if ($ln.Trim()) { $seenTitle = $true }
        if ($ln -match '^#{2} (.+)$' -or $ln -match '^# (.+)$') {
            [void]$out.Append("`n::: {.sec}`n" + (& $esc $Matches[1]) + "`n:::`n`n")
        } elseif ($ln -match '^#{3,6} (.+)$') {
            [void]$out.Append("`n::: {.sec2}`n" + (& $esc $Matches[1]) + "`n:::`n`n")
        } elseif ($ln.Trim() -eq '---') {
            [void]$out.Append("`n* * *`n`n")
        } else {
            [void]$out.Append($ln + "`n")
        }
        if ($endLine -and $ln.Trim() -eq $endLine) { break }
    }
    return $out.ToString().Trim() + "`n`n"
}

function Get-Number([string]$stem) {
    $tok = $stem.Split(' ')[0]
    return ($tok -replace '-(NCI|EOC|COR|AC|IC)$', '')
}

function Get-ExtraLabel($fm, [string]$stem) {
    $k = $fm['kind']
    $strip = { param($s) ($s -replace '^\S+\s+', '') }
    if ($k -eq 'side') {
        $to = ''
        if ($stem -match '^EXTRA-([0-9]+[A-Za-z0-9]*?)-\d') { $to = ' to ' + $Matches[1] }
        return "Extra $DOT side piece$to"
    }
    if ($k -eq 'continuation') { return "Extra $DOT continues `"" + (& $strip $fm['continues_piece']) + "`"" }
    if ($k -eq 'alternate') { return "Alternate $DOT a second take on `"" + (& $strip $fm['alternate_of']) + "`"" }
    if ($k -eq 'retired') { return "Outtake $DOT retired draft" }
    return ''
}

function Count-Words([string]$s) { return @($s -split '\s+' | Where-Object { $_ -match '\w' }).Count }

function Build-Markdown($bk) {
    $sb = New-Object System.Text.StringBuilder
    $words = 0
    $used = New-Object System.Collections.ArrayList
    [void]$used.Add($bk.LineFile)

    if ($bk.Previously) {
        [void]$sb.Append("# Previously {#previously}`n`n" + $bk.Previously + "`n`n")
    }
    if ($bk.Prologue) {
        $p = $files[$bk.Prologue.Stem]
        if (-not $p) { throw "$($bk.Title): prologue file '$($bk.Prologue.Stem)' not found" }
        [void]$used.Add($p)
        $sf = Split-FrontMatter (Read-Text $p)
        $txt = Convert-Body $sf.body $bk.Prologue.EndLine
        $words += Count-Words $txt
        [void]$sb.Append("# Prologue: " + (Get-Number $bk.Prologue.Stem) + " $DOT " + $sf.fm['title'] + " {#prologue}`n`n")
        [void]$sb.Append("::: {.extra-label}`nFrom the main line, up to the point where this line begins`n:::`n`n" + $txt)
    }

    # Work out ids, levels and skip targets first.
    $plan = New-Object System.Collections.ArrayList
    $inGroup = $false; $special = $false; $prevMain = $false; $n = 0
    foreach ($e in $bk.Entries) {
        $n++
        if ($e.Type -eq 'group') {
            $inGroup = $true; $special = $e.Special; $prevMain = $false
            [void]$plan.Add([pscustomobject]@{ E = $e; Id = "g$n"; Level = 1; Main = $true; Doc = $null })
            continue
        }
        $path = $files[$e.Stem]
        if (-not $path) { throw "$($bk.Title): '$($e.Stem)' is in the reading order but isn't a file" }
        $doc = Split-FrontMatter (Read-Text $path)
        $isExtra = $extraKinds -contains $doc.fm['kind']
        $base = 1; if ($inGroup) { $base = 2 }
        $level = $base
        if ($isExtra -and $prevMain -and -not $special) { $level = $base + 1 }
        if (-not $isExtra) { $prevMain = $true }
        [void]$plan.Add([pscustomobject]@{ E = $e; Id = "i$n"; Level = $level; Main = (-not $isExtra); Doc = $doc; Path = $path })
    }

    for ($i = 0; $i -lt $plan.Count; $i++) {
        $pe = $plan[$i]
        $hashes = '#' * $pe.Level
        if ($pe.E.Type -eq 'group') {
            [void]$sb.Append("$hashes " + $pe.E.Title + " {#" + $pe.Id + " .group}`n`n")
            if ($pe.E.Premise) { [void]$sb.Append("::: {.premise}`n" + $pe.E.Premise + "`n:::`n`n") }
            if ($pe.E.Previously) { [void]$sb.Append("::: {.previously}`n*Previously:* " + $pe.E.Previously + "`n:::`n`n") }
            continue
        }
        [void]$used.Add($pe.Path)
        $fm = $pe.Doc.fm
        $title = $fm['title']
        if ($pe.Main) {
            [void]$sb.Append("$hashes " + (Get-Number $pe.E.Stem) + " $DOT " + $title + " {#" + $pe.Id + "}`n`n")
        } else {
            [void]$sb.Append("$hashes " + $title + " {#" + $pe.Id + " .extra}`n`n")
            [void]$sb.Append("::: {.extra-label}`n" + (Get-ExtraLabel $fm $pe.E.Stem) + "`n:::`n`n")
            $target = $null; $tgtGroup = $false
            for ($j = $i + 1; $j -lt $plan.Count; $j++) { if ($plan[$j].Main) { $target = $plan[$j].Id; $tgtGroup = ($plan[$j].E.Type -eq 'group'); break } }
            $skipText = "Skip to next installment"; if ($tgtGroup) { $skipText = "Skip past the extras" }
            if ($target) { [void]$sb.Append("::: {.skip}`n[$skipText $ARROW](#$target)`n:::`n`n") }
        }
        $txt = Convert-Body $pe.Doc.body $null
        $words += Count-Words $txt
        [void]$sb.Append($txt)
    }
    return [pscustomobject]@{ Text = $sb.ToString(); Words = $words; Used = $used }
}

function Get-Slug([string]$title) {
    $s = $title -replace '\s*/\s*', ' - ' -replace ':', ' -' -replace '[\\*?"<>|]', ''
    return ($s -replace '\s+', ' ').Trim()
}

function Get-Hash([string[]]$paths) {
    $sha = [System.Security.Cryptography.SHA256]::Create()
    $ms = New-Object System.IO.MemoryStream
    foreach ($p in $paths) { $b = [System.IO.File]::ReadAllBytes($p); $ms.Write($b, 0, $b.Length) }
    $h = $sha.ComputeHash($ms.ToArray())
    return ([System.BitConverter]::ToString($h) -replace '-', '')
}

# --- Main --------------------------------------------------------------------
$allBooks = New-Object System.Collections.ArrayList
Get-ChildItem -Path $root -Recurse -Filter '00-Line *.md' | Where-Object { $_.DirectoryName -ne $root } |
    Sort-Object FullName | ForEach-Object { foreach ($b in (Get-Books $_.FullName)) { [void]$allBooks.Add($b) } }

if ($Book) {
    $allBooks = @($allBooks | Where-Object { $t = $_.Title; @($Book | Where-Object { $t -like "*$_*" }).Count -gt 0 })
    if ($allBooks.Count -eq 0) { throw "No book title contains: $($Book -join ', ')" }
}

$pandoc = $null
if (-not $List) {
    $cmd = Get-Command pandoc -ErrorAction SilentlyContinue
    if (-not $cmd) { throw 'Pandoc not found. Install it from https://pandoc.org/installing.html' }
    $pandoc = $cmd.Source
    $work = Join-Path ([System.IO.Path]::GetTempPath()) 'modern-au-epub'
    New-Item -ItemType Directory -Force -Path $OutDir, $work | Out-Null
}

$statePath = Join-Path $OutDir 'build-state.txt'
$state = @{}
if (Test-Path $statePath) {
    foreach ($l in [System.IO.File]::ReadAllLines($statePath)) { $p = $l.Split("`t"); if ($p.Count -eq 2) { $state[$p[0]] = $p[1] } }
}

$built = 0; $skipped = 0
foreach ($bk in $allBooks) {
    $md = Build-Markdown $bk
    $slug = Get-Slug $bk.Title
    $pages = [int]($md.Words / 275)
    $warn = ''; if ($md.Words -gt 135000) { $warn = '  ** over the 135k limit for the Kindle **' }
    $line = '{0,-48} {1,8:N0} words  ~{2,3} pages{3}' -f $bk.Title, $md.Words, $pages, $warn
    if ($List) { Write-Output $line; continue }

    $out = Join-Path $OutDir ($slug + '.epub')
    $hash = Get-Hash (@($PSCommandPath, $css) + @($md.Used))
    if (-not $Force -and (Test-Path $out) -and $state[$slug] -eq $hash) { Write-Output "$line  (unchanged)"; $skipped++; continue }

    $mdPath = Join-Path $work ($slug + '.md')
    [System.IO.File]::WriteAllText($mdPath, $md.Text, $utf8)
    $pargs = @($mdPath, '-f', 'markdown-yaml_metadata_block-implicit_figures', '-t', 'epub3', '-o', $out,
               '--toc', '--toc-depth=3', '--split-level=3', '--css', $css,
               '-M', "title=$($bk.Title)", '-M', "author=$Author", '-M', 'lang=en-GB',
               '-M', 'toc-title=Contents')
    & $pandoc @pargs
    if ($LASTEXITCODE -ne 0) { throw "Pandoc failed on $($bk.Title)" }
    $state[$slug] = $hash
    Write-Output "$line  built"
    $built++
}

if (-not $List) {
    $lines = $state.Keys | Sort-Object | ForEach-Object { "$_`t$($state[$_])" }
    [System.IO.File]::WriteAllLines($statePath, [string[]]$lines, $utf8)
    Write-Output "$built built, $skipped unchanged. Books are in $OutDir"
}
