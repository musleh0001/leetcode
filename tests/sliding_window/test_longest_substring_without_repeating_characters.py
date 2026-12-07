import pytest

from problems.sliding_window.longest_substring_without_repeating_characters import (
    Solution,
)


@pytest.mark.parametrize(
    "s, expected",
    [
        # Standard examples
        ("abcabcbb", 3),
        ("bbbbb", 1),
        ("pwwkew", 3),
        # Empty and single character
        ("", 0),
        ("a", 1),
        (" ", 1),
        # All unique characters
        ("abcdef", 6),
        # Repeating at the start / middle / end
        ("aab", 2),
        ("dvdf", 3),
        ("abba", 2),
        ("tmmzuxt", 5),
        # Spaces, digits, and symbols
        ("a b c a", 3),
        ("1231234", 4),
        ("!@#$%!@#", 5),
    ],
)
def test_longest_substring_without_repeating_characters(s: str, expected: int) -> None:
    sol = Solution()
    assert sol.lengthOfLongestSubstring(s) == expected
