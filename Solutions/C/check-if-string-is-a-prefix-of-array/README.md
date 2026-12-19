# Check if string is a prefix of array

[Problem link](https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/


class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        m, n = len(s), 0
        for i, w in enumerate(words):
            n += len(w)
            if n > m:
                return False
            elif n == m:
                return "".join(words[: i + 1]) == s
        return False
```
## Tags

* [Array scanning](/Collections/array-scanning.md#array-scanning)
