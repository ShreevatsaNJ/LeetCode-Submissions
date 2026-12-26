class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        
        summ=sum(nums[:k])
        max_sum=0
        total={}

        for i in nums[:k]:
            if i in total:
                total[i]+=1
            else:
                total[i]=1

        if len(total)==k:
            max_sum=max(summ,max_sum)

        for i in range(k,len(nums)): 
            summ=summ-nums[i-k]
            total[nums[i-k]]-=1

            if total[nums[i-k]]==0:
                del total[nums[i-k]]

            if nums[i] in total:
                total[nums[i]]+=1 
            else:
                total[nums[i]]=1 

            summ+=nums[i]
            if len(total)==k:
                max_sum=max(summ,max_sum)

        return max_sum

