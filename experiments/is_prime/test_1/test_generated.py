import pytest
from source import is_prime


@pytest.mark.parametrize("n", [-10, -3, -2, -1, 0, 1])
def test_numbers_less_than_two_are_not_prime(n):
    assert is_prime(n) is False


@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97])
def test_prime_numbers_return_true(n):
    assert is_prime(n) is True


@pytest.mark.parametrize("n", [4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 22, 24, 25, 26, 27, 28, 30, 32, 33, 34, 35, 36, 49, 51, 57, 63, 81, 91, 100])
def test_composite_numbers_return_false(n):
    assert is_prime(n) is False


@pytest.mark.parametrize("n", [4, 9, 25, 49, 121, 169])
def test_perfect_squares_greater_than_one_are_not_prime(n):
    assert is_prime(n) is False


@pytest.mark.parametrize("n", [2, 3])
def test_smallest_prime_numbers_return_true(n):
    assert is_prime(n) is True


def test_two_is_prime():
    assert is_prime(2) is True


def test_one_is_not_prime():
    assert is_prime(1) is False


def test_zero_is_not_prime():
    assert is_prime(0) is False


@pytest.mark.parametrize("n", [97, 101, 997])
def test_larger_prime_numbers_return_true(n):
    assert is_prime(n) is True


@pytest.mark.parametrize("n", [99, 100, 1000])
def test_larger_composite_numbers_return_false(n):
    assert is_prime(n) is False