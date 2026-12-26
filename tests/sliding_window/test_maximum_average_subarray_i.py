from typing import List

import pytest

from problems.sliding_window.maximum_average_subarray_i import Solution


@pytest.mark.parametrize(
    "nums, k, expected",
    [
        # Standard examples
        ([1, 12, -5, -6, 50, 3], 4, 12.75),
        ([5], 1, 5.0),
        # k equals length of nums
        ([1, 2, 3, 4], 4, 2.5),
        # k equals 1
        ([4, 2, 1, 3, 3], 1, 4.0),
        # All negative numbers
        ([-1, -2, -3, -4, -5], 2, -1.5),
        ([-10, -5, -2, -8], 3, -5.0),
        # All zeros
        ([0, 0, 0, 0], 2, 0.0),
        # Duplicate elements
        ([7, 7, 7, 7, 7], 3, 7.0),
        # Strictly ascending / descending
        ([1, 2, 3, 4, 5], 3, 4.0),
        ([5, 4, 3, 2, 1], 3, 4.0),
        # Mixed positive, negative, and zero
        ([-1, 0, 1, 2, -2, 3], 3, 1.0),
        # Boundary values
        ([10000, -10000, 10000], 2, 0.0),
    ],
)
def test_maximum_average_subarray_i(
    nums: List[int], k: int, expected: float
) -> None:
    sol = Solution()
    assert sol.findMaxAverage(nums, k) == pytest.approx(expected)
