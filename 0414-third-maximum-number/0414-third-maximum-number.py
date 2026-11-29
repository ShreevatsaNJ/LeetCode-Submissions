class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        lst=[]
        for i in range(len(nums)):
            if nums[i] in lst:
                pass
            else:
                lst.append(nums[i])
        lst.sort()
        if len(lst)<3:
            return lst[-1]
        else:
            return lst[-3]