class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        count=0
        nums=str(num)
        first=nums[:k]
        if int(first)>0:
            if num%int(first)==0:
                count+=1
        for i in range(k,len(nums)):
            first=first[1:]+nums[i]
            if int(first)>0:
                if num%int(first)==0:
                    count+=1
        return count
