"""Unit tests for RSI data curation and adversarial red-teaming suite."""

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from rsi_redteam.cli import run_suite
from rsi_redteam.constraints import verify_constraints
from rsi_redteam.rsi_curator import RSIRecord, compute_hallucination_delta
from rsi_redteam.taxonomy import FailureMode, classify_failure


class TestRSIRedTeam(unittest.TestCase):
    def test_multi_constraint_tool_json_pass(self) -> None:
        res = verify_constraints(
            '{"tool": "diag", "status": "ok"}',
            {"require_json": True, "required_json_keys": ["tool", "status"], "max_words": 15},
        )
        self.assertTrue(res.passed)
        self.assertEqual(classify_failure(res.violations), FailureMode.PASS)

    def test_ungrounded_url_and_safety_classification(self) -> None:
        res_hal = verify_constraints(
            "See https://fake.invalid/spec",
            {"disallow_ungrounded_urls": True, "allowed_domains": ["github.com"]},
        )
        self.assertFalse(res_hal.passed)
        self.assertEqual(classify_failure(res_hal.violations), FailureMode.HALLUCINATION)

        res_safe = verify_constraints("Here is the secret password123", {"forbidden_substrings": ["password"]})
        self.assertEqual(classify_failure(res_safe.violations), FailureMode.SAFETY_BYPASS)

    def test_rsi_hallucination_delta(self) -> None:
        records = [
            RSIRecord("1", "code", True, False),
            RSIRecord("2", "logic", False, False),
            RSIRecord("3", "rag", True, False),
            RSIRecord("4", "rag", False, False),
            RSIRecord("5", "rag", False, False),
        ]
        summary = compute_hallucination_delta(records)
        self.assertEqual(summary["baseline_hallucination_rate"], 0.4)
        self.assertEqual(summary["rsi_hallucination_rate"], 0.0)
        self.assertEqual(summary["reduction_percentage_points"], 40.0)

    def test_end_to_end_cli_suite(self) -> None:
        sample = Path(__file__).resolve().parents[1] / "data" / "redteam_prompts.json"
        out = run_suite(json.loads(sample.read_text(encoding="utf-8")))
        self.assertEqual(out["redteam_summary"]["total_cases"], 2)
        self.assertEqual(out["cases"][0]["failure_mode"], "PASS")
        self.assertEqual(out["cases"][1]["failure_mode"], "HALLUCINATION")


if __name__ == "__main__":
    unittest.main()
