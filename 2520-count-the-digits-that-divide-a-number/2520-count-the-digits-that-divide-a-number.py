class Solution:
    def countDigits(self, num: int) -> int:
        count=0
        val=num
        for i in str(num):
            if val%int(i)==0:
                count+=1
        return count