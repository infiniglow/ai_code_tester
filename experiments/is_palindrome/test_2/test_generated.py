import pytest

from source import is_palindrome


@pytest.mark.parametrize(
    "text",
    [
        "",
        " ",
        "   ",
        "a",
        "A",
        "level",
        "Level",
        "RaceCar",
        "abba",
        "abcba",
        "Noon",
    ],
)
def test_returns_true_for_palindromes(text):
    assert is_palindrome(text) is True


@pytest.mark.parametrize(
    "text",
    [
        "ab",
        "abc",
        "hello",
        "Palindrome",
        "abca",
        "ab bc",
    ],
)
def test_returns_false_for_non_palindromes(text):
    assert is_palindrome(text) is False


@pytest.mark.parametrize(
    "text",
    [
        "ab a",
        "A bA",
        " level",
        "level ",
        "never odd or even",
        " race car ",
    ],
)
def test_ignores_spaces_when_checking_palindrome(text):
    assert is_palindrome(text) is True