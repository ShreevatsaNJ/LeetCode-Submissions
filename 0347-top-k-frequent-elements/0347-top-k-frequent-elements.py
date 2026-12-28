class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count={}
        lst=[]
        if len(nums)==k:
            return nums
        for i in nums:
            if i in count:
                count[i]+=1
            else:
                count[i]=1
        for key,value in sorted(count.items(), key=lambda x: x[1], reverse=True):
            if len(lst)<k:
                lst.append(key)
            else:
                break
        return lst