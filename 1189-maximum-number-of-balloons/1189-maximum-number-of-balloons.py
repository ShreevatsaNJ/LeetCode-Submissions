class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        str1="baloon"
        count={}
        for i in text:
            if i in count:
                if i in str1:
                    count[i]+=1
            else:
                if i in str1:
                    count[i]=1
        for key,value in count.items():
            if key == 'l' or key == 'o':
                count[key] = value // 2

        for i in "balon":
            if i not in count:
                return 0

        return min(count.values())