# Active Defense & Compliance Hardening Lab

An end-to-end SOC engineering lab series demonstrating baseline security auditing, automated CIS hardening, threat intelligence integration, and adversary simulation inside an isolated VirtualBox environment.

## Lab Series Roadmap

| Phase | Focus Area | Tools & Frameworks | Status |
| :--- | :--- | :--- | :--- |
| **Phase 1** | [Windows 11 Security Audit & Automated CIS Hardening](./phase-1-audit-and-hardening/) | Wazuh SCA, CIS Benchmarks, PowerShell, `secedit` | Completed (`26%` -> `72%`) |
| **Phase 2** | [Threat Intelligence Integration & Automation](./phase-2-threat-intel-misp/) | MISP 3.0, Docker, Sysmon, Wazuh Custom Rules | Completed |
| **Phase 3** | Attack Validation & Detection Testing | Atomic Red Team, Kali Linux, MITRE ATT&CK | Planned |

## Lab Architecture
- **Host OS:** KUbuntu running VirtualBox on an isolated `SOC-Lab-Network` (NAT Network)
- **Target Endpoint:** Windows 11 Pro (`win11-vm`, Wazuh Agent `001`)
- **SIEM & Threat Intel:** Ubuntu LTS running Wazuh Manager (and MISP in Phase 2)
- **Attacker:** Kali Linux
