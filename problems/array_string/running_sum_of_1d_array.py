from typing import List


class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        """
        1480. Running Sum of 1d Array
        https://leetcode.com/problems/running-sum-of-1d-array/

        Given an array nums. We define a running sum of an array as
        runningSum[i] = sum(nums[0]...nums[i]).

        Return the running sum of nums.

        In-place prefix sum approach.
        """

        for index in range(1, len(nums)):
            nums[index] = nums[index - 1] + nums[index]

        return nums
