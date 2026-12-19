class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        count={}
        for i in words[0]:
            if i in count:
                count[i]+=1
            else:
                count[i]=1

        for j in words[1:]:
            temp={}
            for k in j:
                if k in temp:
                    temp[k]+=1
                else:
                    temp[k]=1
            for key in count:
                if key in temp:
                    count[key]=min(temp[key],count[key])
                else:
                    count[key]=0
        lst=[] 
        for key,value in count.items():
            for _ in range(value):
                lst.append(key)
        return lst
                    