class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        total=sum(nums)
        n=len(nums)
        count=n*(n+1)//2
        missing_number=count-total
        return missing_number