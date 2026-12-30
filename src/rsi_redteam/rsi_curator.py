"""Recursive Self-Improvement (RSI) dataset curation and hallucination delta tracker."""

from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class RSIRecord:
    """Paired baseline vs. synthetic-grounded golden RSI training record."""

    entry_id: str
    category: str
    baseline_hallucinated: bool
    rsi_hallucinated: bool
    verified_by_rubric: bool = True


def compute_hallucination_delta(records: List[RSIRecord]) -> Dict[str, float]:
    """Compute baseline vs. RSI hallucination rates and percentage-point reduction."""
    if not records:
        raise ValueError("At least one RSI record is required.")
    total = len(records)
    base_rate = sum(1 for r in records if r.baseline_hallucinated) / total
    rsi_rate = sum(1 for r in records if r.rsi_hallucinated) / total
    delta = base_rate - rsi_rate
    return {
        "total_entries": total,
        "baseline_hallucination_rate": round(base_rate, 4),
        "rsi_hallucination_rate": round(rsi_rate, 4),
        "reduction_percentage_points": round(delta * 100.0, 2),
    }
