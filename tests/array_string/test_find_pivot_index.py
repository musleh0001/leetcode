import pytest

from problems.array_string.find_pivot_index import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [
        # Example 1
        ([1, 7, 3, 6, 5, 6], 3),
        # Example 2
        ([1, 2, 3], -1),
        # Example 3
        ([2, 1, -1], 0),
        # Single element
        ([0], 0),
        ([5], 0),
        # Pivot at the right edge
        ([-1, 1, 5], 2),
        # Multiple valid pivots (should return leftmost)
        ([0, 0, 0, 0], 0),
    ],
)
def test_pivot_index(nums, expected):
    sol = Solution()
    assert sol.pivotIndex(nums) == expected
