class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        lst=[]
        count=[]
        for i in nums:
            if i %2==0:
                lst.append(i)
            else:
                count.append(i)
        return lst+count