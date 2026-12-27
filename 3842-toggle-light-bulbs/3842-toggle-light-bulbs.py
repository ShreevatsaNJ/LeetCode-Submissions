class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count={}
        lst=[]
        for i in bulbs:
            if i in count:
                count[i]+=1
            else:
                count[i]=1
        for key,values in count.items():
            if values%2!=0:
                lst.append(key)
        lst.sort()
        return lst 