class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        lst1=s1.split()
        lst2=s2.split()
        result=[]
        total=lst1+lst2
        count={}
        for i in total:
            if i in count:
                count[i]+=1
            else:
                count[i]=1
        for key,value in count.items():
            if value==1:
                result.append(key)
        return result