# Check if all as appears before all bs

[Problem link](https://leetcode.com/problems/check-if-all-as-appears-before-all-bs/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/check-if-all-as-appears-before-all-bs/


class Solution:
    def checkString(self, s: str) -> bool:
        b = False
        for c in s:
            if c == "b":
                b = True
            elif b:
                return False
        return True
```
## Tags

* [Simple implementation](/Collections/simple-implementation.md#simple-implementation)
