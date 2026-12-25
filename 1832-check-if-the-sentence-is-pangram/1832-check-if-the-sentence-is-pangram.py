class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        count=0
        letters="abcdefghijklmnopqrstuvwxyz"
        for i in set(sentence):
            if i in letters:
                count+=1
        if count==26:
            return True
        else:
            return False