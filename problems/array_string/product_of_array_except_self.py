class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        """
        Given an integer array nums, return an array answer such that answer[i] is equal
        to the product of all the elements of nums except nums[i].

        The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.
        You must write an algorithm that runs in O(n) time and without using the division operation.

        Time Complexity: O(n)
        Space Complexity: O(1) auxiliary space (output array does not count towards extra space)
        """

        n = len(nums)
        answer = [1] * n 
        prefix = suffix = 1

        for left in range(n):
            right = n - 1 - left

            answer[left] *= prefix 
            prefix *= nums[left]

            answer[right] *= suffix 
            suffix *= nums[right]

        return answer 