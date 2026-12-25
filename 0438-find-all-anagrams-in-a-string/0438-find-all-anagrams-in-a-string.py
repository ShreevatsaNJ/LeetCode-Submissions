class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        if len(p) > len(s):
            return []
        n = len(s)
        dict_p = {}
        for i in p:
            dict_p[i] = dict_p.get(i, 0) + 1

        ans = []
        temp_dict = {}
        k = len(p)
        for i in range(0, k):
            temp_dict[s[i]] = temp_dict.get(s[i], 0) + 1

        if dict_p == temp_dict:
            ans.append(0)

        for right in range(n - k):
            temp_dict[s[right]] -= 1
            if temp_dict[s[right]] == 0:
                del temp_dict[s[right]]
            temp_dict[s[right + k]] = temp_dict.get(s[right + k], 0) + 1
            
            if dict_p == temp_dict:
                ans.append(right + 1)

        return ans