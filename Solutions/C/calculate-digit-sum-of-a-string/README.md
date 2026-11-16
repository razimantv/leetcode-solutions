# Calculate digit sum of a string

[Problem link](https://leetcode.com/problems/calculate-digit-sum-of-a-string/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/calculate-digit-sum-of-a-string/


class Solution:
    def digitSum(self, s: str, k: int) -> str:
        while len(s) > k:
            s = "".join(str(sum(map(int, t))) for t in batched(s, k))
        return s
```
## Tags

* [Simple implementation](/Collections/simple-implementation.md#simple-implementation)
