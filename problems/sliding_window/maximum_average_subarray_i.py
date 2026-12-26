from typing import List


class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        currentSum = 0

        for index in range(k):
            currentSum += nums[index]
        
        maxSum = currentSum
        for index in range(k, len(nums)):
            currentSum = currentSum - nums[index - k] + nums[index]
            maxSum = max(maxSum, currentSum)


        return maxSum / k
