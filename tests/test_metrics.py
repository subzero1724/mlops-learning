import pytest

from src.metrics import calculate_accuracy


def test_accuracy_calculation():
    y_true = [1, 0, 1, 1]
    y_pred = [1, 0, 0, 1]

    result = calculate_accuracy(y_true, y_pred)

    assert result == 0.75


def test_perfect_accuracy():
    y_true = [1, 0, 1]
    y_pred = [1, 0, 1]

    result = calculate_accuracy(y_true, y_pred)

    assert result == 1.0


def test_mismatched_data_length():
    with pytest.raises(ValueError):
        calculate_accuracy([1, 0], [1])


def test_empty_dataset():
    with pytest.raises(ValueError):
        calculate_accuracy([], [])
        
def test_intentional_failure():
    assert 1 == 2