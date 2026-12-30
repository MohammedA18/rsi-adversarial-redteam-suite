"""RSI Data Curation and Adversarial Red-Teaming Suite."""

from .constraints import ConstraintResult, verify_constraints
from .rsi_curator import RSIRecord, compute_hallucination_delta
from .taxonomy import FailureMode, classify_failure

__all__ = [
    "ConstraintResult",
    "FailureMode",
    "RSIRecord",
    "classify_failure",
    "compute_hallucination_delta",
    "verify_constraints",
]
