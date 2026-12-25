import pytest

from problems.array_string.range_sum_query_immutable import NumArray


@pytest.mark.parametrize(
    "nums, queries",
    [
        # Example 1
        ([-2, 0, 3, -5, 2, -1], [(0, 2, 1), (2, 5, -1), (0, 5, -3)]),
        # Single element
        ([5], [(0, 0, 5)]),
        # Negative numbers
        ([-1, -2, -3, -4], [(0, 1, -3), (1, 3, -9), (2, 2, -3)]),
        # Zeros
        ([0, 0, 0], [(0, 2, 0), (1, 1, 0)]),
    ],
)
def test_range_sum_query_immutable(nums, queries):
    num_array = NumArray(nums)
    for left, right, expected in queries:
        assert num_array.sumRange(left, right) == expected
