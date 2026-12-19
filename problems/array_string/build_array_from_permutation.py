from typing import List


class Solution:
    def buildArray(self, nums: List[int]) -> List[int]:
        """
        1920. Build Array from Permutation
        https://leetcode.com/problems/build-array-from-permutation/

        Given a zero-based permutation nums (0-indexed), build an array ans of
        the same length where ans[i] = nums[nums[i]] for each 0 <= i < nums.length
        and return it.
        """
        
        return [nums[num] for num in nums]
