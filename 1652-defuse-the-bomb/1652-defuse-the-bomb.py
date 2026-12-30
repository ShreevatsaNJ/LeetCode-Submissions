class Solution:
    def decrypt(self, code: list[int], k: int) -> list[int]:
        lst = []
        n = len(code)
        if k > 0:
            code = code + code
            for i in range(n):
                total = sum(code[i+1:i+k+1])
                lst.append(total)
        elif k < 0:
            code = code + code
            for i in range(n):
                total = sum(code[i+n+k:i+n])
                lst.append(total)
        else:
            return [0] * n
        return lst