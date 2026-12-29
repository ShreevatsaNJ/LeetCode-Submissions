class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        count={}
        lst=[]
        for i in nums1:
            if i in count:
                count[i]+=1
            else:
                count[i]=1
        for i in nums2:
            if i in count:
                lst.append(i)
                count[i]-=1
                if count[i]==0:
                    del count[i]
        return lst