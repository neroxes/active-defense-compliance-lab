# Phase 1: Windows 11 Endpoint Security Audit & Automated CIS Hardening

**Author:** Thompson Jose  
**Target Asset:** `win11-vm` (Windows 11 Pro Stand-alone VM, Wazuh Agent ID `001`)  
**Benchmarks:** CIS Windows 11 Stand-alone Benchmark v5.0.1 (Manual) / CIS Windows 11 Enterprise Benchmark v3.0.0 (Wazuh SCA)

## Compliance Impact Summary

| Metric | Pre-Hardening Baseline (14:33:54) | Post-Hardening Result (15:01:46) | Net Change |
| :--- | :---: | :---: | :---: |
| **Overall Compliance Score** | **26%** | **72%** | **+46 percentage points** |
| **Total Checks Evaluated** | 482 | 482 | 0 |
| **Passed Checks** | 125 | 345 | **+220 passed** |
| **Failed Checks** | 348 | 129 | **-219 failed (-62.9%)** |
| **Not Applicable** | 9 | 8 | -1 |

> **Full Executive Report:** [Download Windows11_CIS_Security_Audit_Hardening_Report.docx](./report/Windows11_CIS_Security_Audit_Hardening_Report.docx)

## 1. Pre-Hardening Baseline Audit
Manual inspection via Local Group Policy Editor confirmed weak stand-alone defaults (`0 passwords remembered`, `0 characters` minimum length, complexity `Disabled`), and the baseline Wazuh SCA scan recorded **26%** compliance.

![Local Group Policy Baseline](./screenshots/Screenshot_20261210_115615.png)
![Wazuh SCA Pre-Hardening 26%](./screenshots/Screenshot_20261210_143915.png)

## 2. Automated Hardening Deployment
Instead of modifying hundreds of policies manually, remediation was automated using:
- [`CIS_MSWin10.ps1`](./scripts/CIS_MSWin10.ps1) — PowerShell remediation across services, SMB/NTLM/Kerberos, Windows Defender ASR rules, Device Guard, firewall logging, and 27 `auditpol` subcategories.
- [`Win10.inf`](./scripts/Win10.inf) — Declarative `secedit` security template enforcing password/lockout policies and 34 privilege right assignments.

![PowerShell Hardening Execution](./screenshots/Screenshot_20261210_145733.png)

## 3. Post-Hardening Validation & Gap Analysis
After rebooting, the Wazuh SCA score jumped from **26% to 72%**. Code review of the automation files traced the top remaining failed checks (`26117`, `26124`, `26131`, `26011`, `26012`, `26025`–`26027`, `26060`–`26061`) to commented-out firewall/inactivity lines, `PasswordComplexity = 0` in `Win10.inf`, default account naming patterns, and Windows 10-to-11 schema differences.

![Wazuh SCA Post-Hardening 72%](./screenshots/Screenshot_20261210_150450.png)
![Wazuh SCA Remaining Failed Checks](./screenshots/Screenshot_20261210_150551.png)
