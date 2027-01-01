class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        total=sum(nums)
        for i in range(len(nums)):
            pivot=i
            if i==0:
                left_sum=0
                right_sum=total-nums[pivot]
                if left_sum==right_sum:
                    return pivot
            else:
                left_sum=sum(nums[:pivot])
                right_sum=total-left_sum-nums[pivot]
                if left_sum==right_sum:
                    return pivot
        return -1