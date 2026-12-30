class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        max_value=0
        for i in sentences:
            lst=i.split(" ")
            if len(lst)>max_value:
                max_value=max(len(lst),max_value)
        return max_value
        
