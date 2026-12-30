from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        """
        Modify nums in-place such that each unique element appears only once.
        Return the number of unique elements k.
        Two Pointers (Slow & Fast)

        Time Complexity: O(n)
        Space Complexity: O(1)
        """

        if not nums:
            return 0

        write = 1

        for read in range(1, len(nums)):
            if nums[read] != nums[write - 1]:
                nums[write] = nums[read]
                write += 1

        return write
