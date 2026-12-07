class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        count = {}
        lst = []

        for i in words:
            if i in count:
                count[i] += 1
            else:
                count[i] = 1

        for key, value in count.items():
            lst.append(key)

        lst.sort(key=lambda x: (-count[x], x))

        return lst[:k]