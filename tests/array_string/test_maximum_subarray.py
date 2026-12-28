import pytest

from problems.array_string.maximum_subarray import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [
        # Standard Example 1
        ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
        # Standard Example 2
        ([1], 1),
        # Standard Example 3
        ([5, 4, -1, 7, 8], 23),
        # All negative numbers
        ([-3, -2, -5, -1, -4], -1),
        # Single negative number
        ([-5], -5),
        # All zeros
        ([0, 0, 0], 0),
        # Alternating positive and negative
        ([1, -1, 1, -1, 1], 1),
        # Maximum subarray at the start
        ([10, -20, 1, 2], 10),
        # Maximum subarray at the end
        ([-10, -20, 3, 4], 7),
        # Maximum subarray in the middle
        ([-5, 4, 6, -3, 4, -10], 11),
    ],
)
def test_max_subarray(nums, expected):
    sol = Solution()
    assert sol.maxSubArray(nums) == expected
