class Solution:
    def frequencySort(self, s: str) -> str:
        count={}
        lst=[]
        for i in s:
            if i in count:
                count[i]+=1
            else:
                count[i]=1
        for key, values in sorted(count.items(), key=lambda x: x[1], reverse=True):
            lst.append(key*values)
        
        result="".join(lst)
        return result


        