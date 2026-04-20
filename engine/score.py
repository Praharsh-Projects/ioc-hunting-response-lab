from __future__ import annotations


def score_finding(finding: dict) -> dict:
    severity = "medium"
    recommendation = "Review correlated logs and validate whether containment is needed."

    if finding["ioc_type"] in {"hash", "domain"}:
        severity = "high"
        recommendation = "Isolate impacted asset and block the matched indicator where possible."
    if finding["ioc_type"] == "ip" and finding["event_type"] == "network":
        severity = "high"
        recommendation = "Validate the source IP, block if malicious, and review inbound and outbound traffic."
    if finding["ioc_type"] == "username":
        severity = "medium"
        recommendation = "Review account activity, reset credentials if misuse is confirmed, and enforce MFA checks."

    enriched = dict(finding)
    enriched["severity"] = severity
    enriched["containment_recommendation"] = recommendation
    return enriched


def aggregate_summary(findings: list[dict]) -> dict:
    summary = {"total": len(findings), "critical": 0, "high": 0, "medium": 0, "low": 0}
    for finding in findings:
        summary[finding["severity"]] += 1
    return summary

