class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        str1=""
        str2=""
        for i in word1:
            str1+="".join(i)
        for i in word2:
            str2+="".join(i)
        if str1==str2:
            return True
        return False