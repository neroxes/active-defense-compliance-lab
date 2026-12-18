# Automated Threat Intelligence Pipeline: Windows 11 (Sysmon) → Wazuh → MISP 3.0

An end-to-end SOC detection engineering lab that automates threat intelligence enrichment. Endpoint telemetry from a Windows 11 VM (Sysmon) is forwarded to Wazuh Manager, evaluated by custom rules, and automatically queried against a self-hosted MISP 3.0 instance populated with live CIRCL OSINT feeds.

## Architecture & Data Flow

1. **Endpoint Telemetry (`win11-vm`)**: Sysmon v15.31 (SwiftOnSecurity config) logs DNS queries (Event ID 22), network connections (Event ID 3), and process creation (Event ID 1).
2. **Log Forwarding**: The Windows Wazuh Agent forwards the `Microsoft-Windows-Sysmon/Operational` EventChannel to Wazuh Manager.
3. **Rule Promotion (`local_rules.xml`)**: Custom Level 3 rules (`100621` for DNS, `100622` for Network) chain onto Wazuh's built-in Level 0 Sysmon rules (`61650`, `61605`) so events aren't silently dropped.
4. **Automated Enrichment (`custom-misp.py`)**: `wazuh-integratord` triggers the Python script, extracts IoCs (domains, IPs, hashes), and queries MISP 3.0 (`/attributes/restSearch/`).
5. **High-Severity Alerting (`100620`)**: Confirmed matches are injected back into Wazuh's analysis queue and surfaced as **Level 10** alerts with MISP event metadata.

## Repository Structure

- `configs/manager-ossec-snippet.xml` — Wazuh Manager `<integration>` blocks
- `configs/windows-agent-sysmon-snippet.xml` — Windows Agent EventChannel config
- `integrations/custom-misp.py` — Sanitized Wazuh-to-MISP Python script
- `rules/local_rules.xml` — Custom Rules `100620`, `100621`, `100622`
- `screenshots/` — End-to-end verification proof

## Proof of Execution

### 1. Live Threat Intelligence Feed (MISP 3.0 + CIRCL OSINT)
![MISP CIRCL OSINT Events](screenshots/01-misp-circl-events.png)

### 2. Simulated IoC Lookup on Windows 11 (`win11-vm`)
![Windows 11 IoC Trigger](screenshots/02-win11-ioc-trigger.png)

### 3. Enriched MISP Alert in Wazuh (`alerts.json`)
![Wazuh MISP JSON Alert](screenshots/03-wazuh-misp-json-alert.png)

### 4. Wazuh Dashboard Verification (`100621` + `100620`)
![Wazuh Dashboard Proof](screenshots/04-wazuh-dashboard-proof.png)

## Quick Deployment Notes

- **Integration Script**: Place `custom-misp.py` in `/var/ossec/integrations/`, set `chown root:wazuh` and `chmod 750`, and insert your MISP Auth Key.
- **Wazuh Manager**: Append `configs/manager-ossec-snippet.xml` to `/var/ossec/etc/ossec.conf`, merge `rules/local_rules.xml` into `/var/ossec/etc/rules/local_rules.xml`, validate with `/var/ossec/bin/wazuh-analysisd -t`, and restart `wazuh-manager`.
- **Windows Endpoint**: Install Sysmon (`Sysmon64.exe -accepteula -i sysmonconfig-export.xml`), add `configs/windows-agent-sysmon-snippet.xml` to `C:\Program Files (x86)\ossec-agent\ossec.conf`, and restart `WazuhSvc`.
