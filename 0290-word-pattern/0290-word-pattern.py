class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        count = {}
        words = s.split()

        if len(pattern) != len(words):
            return False

        for i in range(len(pattern)):
            if pattern[i] in count:
                if count[pattern[i]] != words[i]:
                    return False
            else:
                if words[i] in count.values():
                    return False
                count[pattern[i]] = words[i]

        return True