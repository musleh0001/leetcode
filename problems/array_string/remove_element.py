from typing import List


class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        """
        Modify nums in-place to remove all occurrences of val and return the new length k.

        Time Complexity: O(n)
        Space Complexity: O(1)
        """

        write = 0

        for read in range(len(nums)):
            if nums[read] != val:
                nums[write] = nums[read]
                write += 1

        return write
