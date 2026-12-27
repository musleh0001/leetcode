from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int | float:
        """
        Return the maximum profit from buying and selling stock on a single transaction.

        Time Complexity: O(n)
        Space Complexity: O(1)
        """

        min_price = prices[0]
        max_profit = 0

        for price in prices:
            max_profit = max(max_profit, price - min_price)
            min_price = min(min_price, price)

        return max_profit
