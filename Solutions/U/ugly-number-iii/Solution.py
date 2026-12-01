# https://leetcode.com/problems/ugly-number-iii/


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = a * b // gcd(a, b)
        bc = b * c // gcd(b, c)
        ac = a * c // gcd(a, c)
        abc = ab * c // gcd(ab, c)

        def cnt(n):
            return (
                n // a + n // b + n // c
                - n // ab - n // bc - n // ac + n // abc
            )

        start, end = 0, n * min(a, b, c)
        while end - start > 1:
            mid = (start + end) // 2
            if cnt(mid) >= n:
                end = mid
            else:
                start = mid
        return end
