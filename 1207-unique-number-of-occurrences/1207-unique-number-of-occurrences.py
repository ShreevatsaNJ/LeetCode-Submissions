class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        count={}
        total=0
        for i in arr:
            if i in count:
                count[i]+=1
            else:
                count[i]=1
                
        values = list(count.values())
        for i in range(len(values)):
            for j in range(i + 1, len(values)):
                if values[i] == values[j]:
                    return False
        return True