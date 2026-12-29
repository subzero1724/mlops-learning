import math
RISK_THRESHOLD = 0.70


def requires_inspection(score: float) -> bool:
    """
    Determine whether a shipment requires inspection.

    Args:
        score: Prediction risk score between 0 and 1.

    Returns:
        True if inspection is required.

    Raises:
        ValueError: If score is outside the valid range.
    """

    if not 0 <= score <= 1:
        raise ValueError("Risk score must be between 0 and 1")

    return score >= RISK_THRESHOLD