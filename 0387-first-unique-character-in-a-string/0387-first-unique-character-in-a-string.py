class Solution:
    def firstUniqChar(self, s: str) -> int:
        count={}
        for i in s:
            if i in count:
                count[i]+=1
            else:
                count[i]=1
        for key,value in count.items():
            if value==1:
                return s.index(key)
        return -1