import pytest
from source import is_prime


@pytest.mark.parametrize(
    "n, expected",
    [
        (-10, False),
        (-1, False),
        (0, False),
        (1, False),
        (2, True),
        (3, True),
        (4, False),
        (5, True),
        (9, False),
        (25, False),
        (29, True),
        (97, True),
        (100, False),
    ],
)
def test_is_prime_matches_definition(n, expected):
    assert is_prime(n) is expected