import pytest

from problems.array_string.running_sum_of_1d_array import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [
        # Example 1
        ([1, 2, 3, 4], [1, 3, 6, 10]),
        # Example 2
        ([1, 1, 1, 1, 1], [1, 2, 3, 4, 5]),
        # Example 3
        ([3, 1, 2, 10, 1], [3, 4, 6, 16, 17]),
        # Single element
        ([5], [5]),
        # Negative numbers
        ([-1, -2, -3, 4], [-1, -3, -6, -2]),
        # Zeros
        ([0, 0, 0], [0, 0, 0]),
    ],
)
def test_running_sum(nums, expected):
    sol = Solution()
    assert sol.runningSum(nums) == expected
