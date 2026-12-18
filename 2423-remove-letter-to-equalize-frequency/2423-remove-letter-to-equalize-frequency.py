class Solution:
    def equalFrequency(self, word: str) -> bool:
        count = {}
        for i in word:
            if i in count:
                count[i] += 1
            else:
                count[i] = 1

        lst = list(count.values())
        i = 0
        while i < len(lst):
            temp = lst.copy()
            temp[i] -= 1
            if 0 in temp:
                temp.remove(0)
            if len(set(temp)) == 1:
                return True
            i += 1
        return False




