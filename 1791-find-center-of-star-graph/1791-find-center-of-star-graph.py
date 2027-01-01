class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        first=edges[0]
        second=edges[1]
        return first[0] if first[0] in second else first[1]