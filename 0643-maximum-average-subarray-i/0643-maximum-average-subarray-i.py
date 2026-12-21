class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        average=sum(nums[:k])/k
        max_value=average

        for i in range(k,len(nums)):
            average=average-nums[i-k]/k+nums[i]/k
            max_value=max(average,max_value)
            
        return max_value
