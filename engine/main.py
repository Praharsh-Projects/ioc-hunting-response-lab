from __future__ import annotations

import argparse
import json
from pathlib import Path

from .ingest import load_iocs, load_logs
from .match import match_iocs
from .report import write_reports
from .score import aggregate_summary, score_finding


def run(ioc_dir: str | Path, log_dir: str | Path, output_dir: str | Path) -> dict:
    iocs = load_iocs(ioc_dir)
    logs = load_logs(log_dir)
    findings = [score_finding(item) for item in match_iocs(iocs, logs)]
    summary = aggregate_summary(findings)
    write_reports(output_dir, findings, summary)
    return {"findings": findings, "summary": summary}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ioc-dir", required=True)
    parser.add_argument("--log-dir", required=True)
    parser.add_argument("--output-dir", default="reports")
    args = parser.parse_args()

    result = run(args.ioc_dir, args.log_dir, args.output_dir)
    print(json.dumps(result["summary"], indent=2))


if __name__ == "__main__":
    main()

