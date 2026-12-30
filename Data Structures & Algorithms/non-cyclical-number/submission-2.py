class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set ()

        def calculation(n):
            return sum (  (int(c) ** 2 for c in str(n)))

        while n!= 1 and n not in seen:
            seen.add(n)
            n = calculation(n)

        return n == 1