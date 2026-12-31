class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count={}
        lst=[]
        for i in arr:
            if i in count:
                count[i]+=1
                if i in lst:
                    lst.remove(i)
            else:
                count[i]=1
                lst.append(i)
        if len(lst)>=k:
            return lst[k-1]
        return ""

