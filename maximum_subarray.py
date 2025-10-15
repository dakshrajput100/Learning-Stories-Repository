class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_so_far = nums[0]
        curr_max = nums[0]

        for i in range(1, len(nums)):
            curr_max = max(nums[i], nums[i] + curr_max)
            max_so_far = max(curr_max, max_so_far)

        return max_so_far
