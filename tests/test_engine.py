import tempfile
import unittest
from pathlib import Path

from engine.ingest import load_iocs, load_logs
from engine.main import run
from engine.match import match_iocs
from engine.score import aggregate_summary, score_finding


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.base = Path(__file__).resolve().parents[1]
        self.iocs = load_iocs(self.base / "sample_data/iocs")
        self.logs = load_logs(self.base / "sample_data/logs")

    def test_match_iocs(self):
        findings = match_iocs(self.iocs, self.logs)
        self.assertGreaterEqual(len(findings), 4)

    def test_scoring_and_summary(self):
        findings = [score_finding(item) for item in match_iocs(self.iocs, self.logs)]
        summary = aggregate_summary(findings)
        self.assertEqual(summary["total"], len(findings))
        self.assertGreaterEqual(summary["high"], 1)

    def test_end_to_end_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run(self.base / "sample_data/iocs", self.base / "sample_data/logs", tmp)
            self.assertGreaterEqual(result["summary"]["total"], 4)
            self.assertTrue((Path(tmp) / "latest_report.md").exists())

