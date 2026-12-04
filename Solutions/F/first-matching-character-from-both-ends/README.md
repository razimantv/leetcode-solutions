# First matching character from both ends

[Problem link](https://leetcode.com/problems/first-matching-character-from-both-ends/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/first-matching-character-from-both-ends/


class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range((n + 1) // 2):
            if s[i] == s[n - 1 - i]:
                return i
        return -1
```
## Tags

* [Simple implementation](/Collections/simple-implementation.md#simple-implementation)
