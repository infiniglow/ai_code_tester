import pytest

from source import divide


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (6, 3, 2.0),
        (1, 2, 0.5),
        (-6, 3, -2.0),
        (6, -3, -2.0),
        (0, 5, 0.0),
        (5, 1, 5.0),
        (-5, -1, 5.0),
    ],
)
def test_divide_returns_expected_quotient(a, b, expected):
    assert divide(a, b) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (1.5, 0.5, 3.0),
        (-2.5, 0.5, -5.0),
        (0.0, 3.0, 0.0),
    ],
)
def test_divide_with_float_inputs(a, b, expected):
    assert divide(a, b) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("a", "b"),
    [
        (1, 0),
        (0, 0),
        (-1, 0),
        (1.0, 0.0),
    ],
)
def test_divide_by_zero_raises_zero_division_error(a, b):
    with pytest.raises(ZeroDivisionError):
        divide(a, b)