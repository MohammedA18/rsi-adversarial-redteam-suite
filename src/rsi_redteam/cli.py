"""CLI runner for adversarial red-team stress suites and RSI hallucination audits."""

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List

from .constraints import verify_constraints
from .rsi_curator import RSIRecord, compute_hallucination_delta
from .taxonomy import classify_failure


def run_suite(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Execute red-team constraint checks and RSI delta calculations."""
    cases_out: List[Dict[str, Any]] = []
    for case in payload.get("redteam_cases", []):
        res = verify_constraints(case["response"], case["constraints"])
        mode = classify_failure(res.violations, logic_contradiction=case.get("logic_contradiction", False))
        cases_out.append(
            {
                "case_id": case["case_id"],
                "passed": res.passed and mode.value == "PASS",
                "failure_mode": mode.value,
                "violations": res.violations,
            }
        )

    rsi_records = [RSIRecord(**r) for r in payload.get("rsi_records", [])]
    rsi_summary = compute_hallucination_delta(rsi_records) if rsi_records else {}

    passed_count = sum(1 for c in cases_out if c["passed"])
    return {
        "redteam_summary": {
            "total_cases": len(cases_out),
            "passed_cases": passed_count,
            "pass_rate": round(passed_count / len(cases_out), 4) if cases_out else 0.0,
        },
        "rsi_summary": rsi_summary,
        "cases": cases_out,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run RSI & Adversarial Red-Teaming Audit.")
    parser.add_argument("--input", required=True, help="Path to red-team JSON payload.")
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    print(json.dumps(run_suite(data), indent=2))


if __name__ == "__main__":
    main()
