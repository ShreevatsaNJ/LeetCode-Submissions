class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        first=blocks[:k]
        operations=0
        for i in first:
            if i=='W':
                operations+=1
        min_count=operations
        for i in range(k,len(blocks)):
            count=0
            first=first[1:]+blocks[i]
            for j in first:
                if j=='W':
                    count+=1
            min_count=min(min_count,count)
        return min_count
             
