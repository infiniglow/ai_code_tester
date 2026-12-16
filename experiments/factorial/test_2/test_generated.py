import pytest

from source import factorial


@pytest.mark.parametrize(
    "n, expected",
    [
        (0, 1),
        (1, 1),
        (2, 2),
        (3, 6),
        (4, 24),
        (5, 120),
        (10, 3628800),
    ],
)
def test_factorial_non_negative_integers(n, expected):
    assert factorial(n) == expected


@pytest.mark.parametrize("n", [-1, -2, -5, -100])
def test_factorial_negative_raises_value_error(n):
    with pytest.raises(ValueError):
        factorial(n)