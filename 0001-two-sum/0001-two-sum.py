class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        """ for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i]+nums[j]==target:
                    return i,j """
        count = {}
        for i in range(len(nums)):
            count[nums[i]] = i
            
        for i in range(len(nums)):
            if target -nums[i] in count:
                if count[target - nums[i]] != i:
                    return [i,count[target-nums[i]]]