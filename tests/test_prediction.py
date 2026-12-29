import pytest

from app.prediction import requires_inspection


@pytest.mark.parametrize(
    "score, expected",
    [
        (0.00, False),
        (0.01, False),
        (0.50, False),
        (0.69, False),
        (0.70, True),
        (0.71, True),
        (0.90, True),
        (0.99, True),
        (1.00, True),
    ],
)
def test_valid_prediction(score, expected):
    result = requires_inspection(score)

    assert result is expected


@pytest.mark.parametrize(
    "score",
    [
        -0.01,
        -1.00,
        1.01,
        2.00,
    ],
)
def test_invalid_prediction(score):
    with pytest.raises(ValueError):
        requires_inspection(score)
