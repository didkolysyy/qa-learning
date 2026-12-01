from text_utils import is_palindrome, count_vowels
from utils import is_even
import pytest

@pytest.mark.parametrize("palindrome, expected", [
    ("level", True),
    ("Level", True),
    ("A man a plan a canal Panama", True),
    ("No 'x' in Nixon", True),
    ("!!!", True),
    ("", True),
    ("12321", True),
    ("12345", False),
    ("Was it a car, or a cat I saw?", True),
    ("cat", False),
])
def test_is_palindrome(palindrome, expected):
    assert is_palindrome(palindrome) == expected

@pytest.mark.parametrize("text, expected", [
    ("level", 2),
    ("AEIOU", 5),
    ("A!E!I O U", 5),
    ("rhythm", 0),
    ("", 0),
])
def test_count_vowels(text, expected):
    assert count_vowels(text) == expected

@pytest.mark.parametrize("number, expected", [
    (2, True),
    (3, False),
    (0, True),
    (-2, True),
    (-3, False),
])
def test_is_even(number, expected):
    assert is_even(number) == expected