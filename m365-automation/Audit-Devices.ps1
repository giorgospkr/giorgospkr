# Offline inventory review. Accepts the normalized schema in devices.csv.
[CmdletBinding()]
param(
    [string]$Path = (Join-Path $PSScriptRoot 'devices.csv'),
    [ValidateRange(1,3650)][int]$MaxAge = 30
)
$ErrorActionPreference = 'Stop'
$seen = @{}
foreach ($row in (Import-Csv -LiteralPath $Path)) {
    $id = $row.DeviceId
    if ([string]::IsNullOrWhiteSpace($id) -or $seen.ContainsKey($id)) {
        throw 'Missing or duplicate DeviceId'
    }
    $seen[$id] = $true
    if ($row.Enabled -eq 'false') { continue }
    $issues = @()
    if ($row.Enabled -ne 'true') { $issues += 'Check status' }
    if ($row.Managed -ne 'true') { $issues += 'Verify enrollment' }
    if ($row.Encrypted -eq 'false') { $issues += 'Review encryption' }
    elseif ($row.Encrypted -ne 'true') { $issues += 'Verify encryption' }
    $days = 0
    if (-not [int]::TryParse($row.DaysSinceSync, [ref]$days) -or $days -lt 0) {
        $issues += 'Check sync date'
    } elseif ($days -gt $MaxAge) { $issues += 'Stale' }
    if ($issues.Count) {
        [pscustomobject]@{ DeviceId = $id; Review = $issues -join ' | ' }
    }
}
