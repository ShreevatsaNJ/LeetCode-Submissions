class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        total={}
        for k in chars:
            if k in total:
                total[k]+=1
            else:
                total[k]=1
        i=0
        len1=0
        while(i<len(words)):
            count={}
            for j in words[i]:
                if j in count:
                    count[j]+=1
                else:
                    count[j]=1
            valid=True
            for key,value in count.items():
                if key not in chars or total[key]<value:
                    valid=False
                    break
            if valid:
                len1+=sum(count.values())
            i+=1
        return len1
