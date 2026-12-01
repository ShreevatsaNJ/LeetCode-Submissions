class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        lst = []
        groups = {}

        for i in strs:
            ans = "".join(sorted(i))

            if ans in groups:
                groups[ans].append(i)
            else:
                groups[ans] = [i]

        for key, value in groups.items():
            lst.append(value)

        return lst

