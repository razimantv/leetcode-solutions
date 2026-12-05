# Resulting string after adjacent removals

[Problem link](https://leetcode.com/problems/resulting-string-after-adjacent-removals/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/resulting-string-after-adjacent-removals/


class Solution:
    def resultingString(self, s: str) -> str:
        stk = []
        for c in map(ord, s):
            if stk and abs(c - stk[-1]) in [1, 25]:
                stk.pop()
            else:
                stk.append(c)
        return "".join(map(chr, stk))
```
## Tags

* [Stack](/Collections/stack.md#stack)
