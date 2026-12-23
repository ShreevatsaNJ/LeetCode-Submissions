class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels=['a','e','i','o','u']
        total=0
        first=s[:k]
        for i in first:
            if i in vowels:
                total+=1
        max_value=total
        
        for i in range(k,len(s)):
            if s[i] in vowels:
                total+=1
            if s[i-k] in vowels:
                total-=1
            max_value=max(total,max_value)
        return max_value
