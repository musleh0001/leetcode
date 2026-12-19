import pytest

from problems.array_string.build_array_from_permutation import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [
        # Example 1
        ([0, 2, 1, 5, 3, 4], [0, 1, 2, 4, 5, 3]),
        # Example 2
        ([5, 0, 1, 2, 3, 4], [4, 5, 0, 1, 2, 3]),
        # Single element
        ([0], [0]),
        # Identity permutation
        ([0, 1, 2, 3], [0, 1, 2, 3]),
        # Reverse permutation
        ([3, 2, 1, 0], [0, 1, 2, 3]),
    ],
)
def test_build_array(nums, expected):
    sol = Solution()
    assert sol.buildArray(nums) == expected
