class Solution:
    def func(self, num):
        x = 0
        for n in num:
            x += int(n) ** 2

        return x

    def isHappy(self, n: int) -> bool:
        x = n
        seen = set()
        while n != 1:
            n = self.func(str(n))
            if n in seen:
                return False

            seen.add(n)

            if n == 1:
                return True

        return True