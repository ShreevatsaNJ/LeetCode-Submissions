class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        k=len(p)
        lst=[]
        p_count={}

        for i in p:
            if i in p_count:
                p_count[i]+=1
            else:
                p_count[i]=1

        first=s[:k]
        f_count={}

        for i in first:
            if i in f_count:
                f_count[i]+=1
            else:
                f_count[i]=1

        if p_count==f_count:
            lst.append(0)

        for r in range(k,len(s)):
            f_count[first[0]]-=1
            if f_count[first[0]]==0:
                del[f_count[first[0]]]
                
            first=first[1:]+s[r]

            if s[r] in f_count:
                f_count[s[r]]+=1
            else:
                f_count[s[r]]=1

            if p_count==f_count:
                lst.append((r-len(p))+1)
        return lst