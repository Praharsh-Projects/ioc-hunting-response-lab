from __future__ import annotations

import json
from pathlib import Path


def render_markdown(findings: list[dict], summary: dict) -> str:
    lines = [
        "# IOC Hunting Report",
        "",
        f"- Total findings: {summary['total']}",
        f"- High severity: {summary['high']}",
        f"- Medium severity: {summary['medium']}",
        "",
        "## Findings",
    ]
    for finding in findings:
        lines.extend(
            [
                f"### {finding['event_id']} -> {finding['ioc_id']}",
                f"- Event type: {finding['event_type']}",
                f"- Asset: {finding['asset']}",
                f"- IOC: {finding['ioc_type']} = {finding['ioc_value']}",
                f"- Severity: {finding['severity']}",
                f"- Containment: {finding['containment_recommendation']}",
                "",
            ]
        )
    return "\n".join(lines)


def write_reports(output_dir: str | Path, findings: list[dict], summary: dict) -> None:
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    (output / "latest_findings.json").write_text(json.dumps(findings, indent=2), encoding="utf-8")
    (output / "latest_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (output / "latest_report.md").write_text(render_markdown(findings, summary), encoding="utf-8")

