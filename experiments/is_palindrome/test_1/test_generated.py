import pytest
from source import is_palindrome


@pytest.mark.parametrize(
    "text, expected",
    [
        ("", True),
        ("a", True),
        ("A", True),
        ("   ", True),
        ("Aba", True),
        ("A b a", True),
        (" A  b  a ", True),
        ("ab ba", True),
        ("12 21", True),
        ("А роза упала на лапу Азора", True),
        ("Ш а л а ш", True),
        ("abc", False),
        ("abC", False),
        ("a b", False),
        ("a b c", False),
        ("12 34", False),
    ],
)
def test_is_palindrome(text, expected):
    assert is_palindrome(text) is expected