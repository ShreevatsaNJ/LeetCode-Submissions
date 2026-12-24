class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        l=0
        r=0
        n=len(nums)
        total=0
        min_length=float('inf')

        while r<n:
            total+=nums[r]
            while total>=target:
                window=(r-l)+1
                min_length=min(window,min_length)

                total-=nums[l]
                l+=1
            r+=1
            
        if min_length==float('inf'):
            return 0

        return min_length


            