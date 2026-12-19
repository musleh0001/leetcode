import pytest

from problems.array_string.richest_customer_wealth import Solution


@pytest.mark.parametrize(
    "accounts, expected",
    [
        # Example 1
        ([[1, 2, 3], [3, 2, 1]], 6),
        # Example 2
        ([[1, 5], [7, 3], [3, 5]], 10),
        # Example 3
        ([[2, 8, 7], [7, 1, 3], [1, 9, 5]], 17),
        # Single customer, single bank
        ([[42]], 42),
        # Single customer, multiple banks
        ([[1, 2, 3, 4]], 10),
        # Multiple customers, single bank
        ([[5], [10], [3]], 10),
        # Zeros
        ([[0, 0], [0, 0]], 0),
    ],
)
def test_maximum_wealth(accounts, expected):
    sol = Solution()
    assert sol.maximumWealth(accounts) == expected
