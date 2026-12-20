class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        count={}
        for i in nums:
            if i in count:
                count[i]+=1
            else:
                count[i]=1
        total=0
        for key,value in count.items():
            if value==1:
                total+=key
        return total
