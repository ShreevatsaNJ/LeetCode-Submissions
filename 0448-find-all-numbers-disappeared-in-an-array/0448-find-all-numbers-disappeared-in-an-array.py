class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n=len(nums)
        lst=set(nums)
        arr=[]
        for i in range(1,n+1):
            if i not in lst:
                arr.append(i)
        return arr
        
