$ErrorActionPreference = 'Stop'
$scriptPath = Join-Path $PSScriptRoot 'Audit-Devices.ps1'
$result = @(& $scriptPath)
if (($result.DeviceId -join ',') -ne 'demo02,demo03,demo05') { throw 'Unexpected devices' }
if ($result[1].Review -ne 'Review encryption | Stale') { throw 'Incorrect flags' }
if ($result[2].Review -ne 'Verify encryption | Check sync date') { throw 'Unknown fields' }
if (@(& $scriptPath -MaxAge 29).Count -ne 4) { throw 'Age boundary' }
'Passed'
