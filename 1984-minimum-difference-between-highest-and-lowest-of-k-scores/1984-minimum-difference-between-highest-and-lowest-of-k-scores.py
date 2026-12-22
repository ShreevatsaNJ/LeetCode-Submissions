class Solution:
    def minimumDifference(self, nums: list[int], k: int) -> int:
        nums.sort()

        min_value = float('inf')

        for i in range(len(nums)-k+1):
            difference = nums[i+k-1] - nums[i]
            min_value = min(min_value, difference)

        return min_value