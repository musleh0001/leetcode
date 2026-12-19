from typing import List


class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        """
        1672. Richest Customer Wealth
        https://leetcode.com/problems/richest-customer-wealth/

        You are given an m x n integer grid accounts where accounts[i][j] is
        the amount of money the i-th customer has in the j-th bank. Return the
        wealth that the richest customer has.

        A customer's wealth is the amount of money they have in all their bank
        accounts. The richest customer is the customer that has the maximum
        wealth.
        """

        maxWealth = 0
        
        for account in accounts:
            account_wealth = 0
            for wealth in account:
                account_wealth += wealth
            maxWealth = max(maxWealth, account_wealth)
            # maxWealth = max(maxWealth, sum(account))
        
        return maxWealth
