class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        lst=[]
        for i in range(len(nums)):
            pivot=nums[i]
            count=0
            for j in nums:
                if j<pivot:
                    count+=1
            lst.append(count)
        return lst

