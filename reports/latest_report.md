# IOC Hunting Report

- Total findings: 4
- High severity: 3
- Medium severity: 1

## Findings
### AUTH-001 -> IOC-USER-001
- Event type: authentication
- Asset: domain-controller-02
- IOC: username = svc-backup
- Severity: medium
- Containment: Review account activity, reset credentials if misuse is confirmed, and enforce MFA checks.

### ENDPOINT-001 -> IOC-DOM-001
- Event type: endpoint
- Asset: workstation-14
- IOC: domain = malicious-update.example
- Severity: high
- Containment: Isolate impacted asset and block the matched indicator where possible.

### ENDPOINT-001 -> IOC-HASH-001
- Event type: endpoint
- Asset: workstation-14
- IOC: hash = 44d88612fea8a8f36de82e1278abb02f
- Severity: high
- Containment: Isolate impacted asset and block the matched indicator where possible.

### NET-001 -> IOC-IP-001
- Event type: network
- Asset: proxy-01
- IOC: ip = 198.51.100.24
- Severity: high
- Containment: Validate the source IP, block if malicious, and review inbound and outbound traffic.
