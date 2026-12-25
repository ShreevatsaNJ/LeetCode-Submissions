class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k=len(s1)
        if k>len(s2):
            return False

        first=s2[:k]
        if sorted(s1)==sorted(first):
            return True 

        for r in range(k,len(s2)):
            first=first[1:]+s2[r]
            if sorted(s1)==sorted(first):
                return True
                
        return False