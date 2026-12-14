$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$folder = Join-Path $root 'data\processed'
$expr = Join-Path $root 'powerbi\ProductAnalytics.SemanticModel\definition\expressions.tmdl'
$files = @('Dim_Customers','Dim_Date','Dim_Device','Dim_Geography','Dim_Traffic','Fact_Events','Fact_Sessions')
foreach ($name in $files) { if (!(Test-Path -LiteralPath (Join-Path $folder ($name + '.csv')))) { throw "Missing CSV: $name" } }
# Escape Power Query M text literals, including its escape introducer.
$literal = $folder.Replace('#', '#(#)').Replace('"', '""')
$content = [IO.File]::ReadAllText($expr)
$pattern = '(?m)^expression DataFolder = .*? meta \['
if ([regex]::Matches($content,$pattern).Count -ne 1) { throw 'DataFolder expression not found or ambiguous' }
$content = [regex]::Replace($content,$pattern,[System.Text.RegularExpressions.MatchEvaluator]{ param($match) 'expression DataFolder = "' + $literal + '" meta [' })
[IO.File]::WriteAllText($expr,$content,(New-Object System.Text.UTF8Encoding($false)))
Write-Host "DataFolder configured: $folder"
