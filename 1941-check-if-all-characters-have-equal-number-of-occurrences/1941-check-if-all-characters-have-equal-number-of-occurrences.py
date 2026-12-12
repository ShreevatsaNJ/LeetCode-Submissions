class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        count={}
        for i in s:
            if i in count:
                count[i]+=1
            else:
                count[i]=1
        result=set(count.values())
        if len(result)==1:
            return True
        else:
            return False

            