class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        first=s[:3]
        count=0
        if len(set(first))==3:
            count=1
        for i in range(3,len(s)):
            first=first[1:]+s[i]
            if len(set(first))==3:
                count+=1
        return count
