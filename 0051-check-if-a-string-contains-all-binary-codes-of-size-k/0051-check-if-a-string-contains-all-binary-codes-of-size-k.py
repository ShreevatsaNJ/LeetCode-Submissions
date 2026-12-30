class Solution:
    def hasAllCodes(self, s: str, k: int) -> bool:
        sett=set()
        first=s[:k]
        sett.add(first)
        for i in range(k,len(s)):
            first=first[1:]+s[i]   
            sett.add(first)
        if len(sett)==2**k:
            return True
        return False
