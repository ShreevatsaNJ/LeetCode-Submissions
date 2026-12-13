class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        lst=[]
        count={}
        for i in nums:
            if i in count:
                count[i]+=1
            else:
                count[i]=1
        for key, value in sorted(count.items(), key=lambda x: (x[1], -x[0])):
            lst.extend([key] * value)
        return lst
        