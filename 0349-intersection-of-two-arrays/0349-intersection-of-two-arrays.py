class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        lst=[]
        for i in nums1:
            if i in nums2:
                if i in lst:
                    pass
                else:
                    lst.append(i)
        return lst