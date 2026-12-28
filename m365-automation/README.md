# Microsoft 365 · device review queue

Prioritise follow-up before an Intune rollout. Run in PowerShell 7 from this folder.

```powershell
./Audit-Devices.ps1 | Format-Table
./Test-Audit.ps1
```

The [sample inventory](devices.csv) uses fictional IDs and normalized text flags. Map export columns to this schema before using a local copy. Keep real exports out of Git. The script reads only local CSV and never connects to a tenant.

| Device | Expected review |
| --- | --- |
| demo02 | Verify enrollment and encryption |
| demo03 | Review encryption and stale sync |
| demo05 | Verify unknown encryption and missing sync date |

Disabled records are skipped. Exactly 30 days is within the default limit. Missing or duplicate IDs stop the audit. Review current device state before any remediation.
PowerShell tests are included for local execution. They have not yet been run in PowerShell.
