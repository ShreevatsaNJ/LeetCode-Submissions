class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        lst=[]
        for i in matrix:
            lst.append(sum(i))
        return lst
