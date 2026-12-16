import pytest
from source import factorial


@pytest.mark.parametrize(
    "n, expected",
    [
        (0, 1),
        (1, 1),
        (2, 2),
        (3, 6),
        (5, 120),
        (10, 3628800),
        (20, 2432902008176640000),
    ],
)
def test_factorial_returns_expected_value(n, expected):
    assert factorial(n) == expected


@pytest.mark.parametrize("n", [-1, -2, -5, -10])
def test_factorial_negative_number_raises_value_error(n):
    with pytest.raises(ValueError):
        factorial(n)