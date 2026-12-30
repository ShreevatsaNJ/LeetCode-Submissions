class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        temp=list(heights)
        
        heights.sort()
        expected=heights
        count=0
        for i in range(len(temp)):
            if expected[i]!=temp[i]:
                count+=1
        return count