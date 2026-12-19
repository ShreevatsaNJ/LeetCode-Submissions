class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        count = {}
        for i in words[0]:
            if i in count:
                count[i] += 1
            else:
                count[i] = 1
        for word in words[1:]:
            temp = {}
            for j in word:
                if j in temp:
                    temp[j] += 1
                else:
                    temp[j] = 1
            for key in count:
                if key in temp:
                    count[key] = min(count[key], temp[key])
                else:
                    count[key] = 0
        result = []
        for key, value in count.items():
            for i in range(value):
                result.append(key)

        return result