# Subsequence after one replacement

[Problem link](https://leetcode.com/problems/subsequence-after-one-replacement/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/subsequence-after-one-replacement/


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        if m == 1:
            return True
        elif m > n:
            return False

        left, i = [], 0
        for c in s:
            while i < n:
                if c == t[i]:
                    left.append(i)
                    i += 1
                    break
                i += 1
            else:
                break
        if len(left) == m or (len(left) == m - 1 and left[-1] < n - 1):
            return True

        i = n - 1
        for j in range(m - 1, -1, -1):
            c = s[j]
            while i >= 0:
                if c == t[i]:
                    if (j == 1 and i > 0) or (
                        j > 1 and len(left) >= j - 1 and left[j - 2] < i - 1
                    ):
                        return True
                    i -= 1
                    break
                i -= 1
        return False
```
## Tags

* [String](/Collections/string.md#string) > [Subsequence](/Collections/string.md#subsequence)
* [Array scanning](/Collections/array-scanning.md#array-scanning) > [From both ends of array](/Collections/array-scanning.md#from-both-ends-of-array) > [Element exclusion](/Collections/array-scanning.md#element-exclusion)
* [Greedy](/Collections/greedy.md#greedy)
