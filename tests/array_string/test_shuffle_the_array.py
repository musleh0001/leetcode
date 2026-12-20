import pytest

from problems.array_string.shuffle_the_array import Solution


@pytest.mark.parametrize(
    "nums, n, expected",
    [
        # Example 1
        ([2, 5, 1, 3, 4, 7], 3, [2, 3, 5, 4, 1, 7]),
        # Example 2
        ([1, 2, 3, 4, 4, 3, 2, 1], 4, [1, 4, 2, 3, 3, 2, 4, 1]),
        # Example 3
        ([1, 1, 2, 2], 2, [1, 2, 1, 2]),
        # Minimum n = 1
        ([1, 2], 1, [1, 2]),
        # All identical
        ([5, 5, 5, 5], 2, [5, 5, 5, 5]),
    ],
)
def test_shuffle(nums, n, expected):
    sol = Solution()
    assert sol.shuffle(nums, n) == expected
