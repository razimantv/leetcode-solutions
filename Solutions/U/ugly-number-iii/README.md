# Ugly number iii

[Problem link](https://leetcode.com/problems/ugly-number-iii/)

## Solutions


### Solution.py
```py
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
```
## Tags

* [Binary search](/Collections/binary-search.md#binary-search)
* [Mathematics](/Collections/mathematics.md#mathematics) > [Number theory](/Collections/mathematics.md#number-theory) > [GCD/LCM](/Collections/mathematics.md#gcd-lcm)
* [Mathematics](/Collections/mathematics.md#mathematics) > [Number theory](/Collections/mathematics.md#number-theory) > [Inclusion-exclusion](/Collections/mathematics.md#inclusion-exclusion)
* [Mathematics](/Collections/mathematics.md#mathematics) > [Combinatorics](/Collections/mathematics.md#combinatorics) > [Inclusion-exclusion](/Collections/mathematics.md#inclusion-exclusion)
