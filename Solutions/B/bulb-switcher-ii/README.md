# Bulb switcher ii

[Problem link](https://leetcode.com/problems/bulb-switcher-ii/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/bulb-switcher-ii/

class Solution:
    def flipLights(self, n: int, p: int) -> int:
        n = min(n, 6)
        switches = [(1, 0), (2, 0), (2, 1), (3, 1)]
        seen = set()
        for mask in range(1 << 4):
            m = mask.bit_count()
            if p < m or ((p - m) & 1):
                continue
            status = [0] * n
            for id, (k, r) in enumerate(switches):
                if not mask & (1 << id):
                    continue
                for i in range(n):
                    if (i + 1) % k == r:
                        status[i] ^= 1
            seen. add(tuple(status))
        return len(seen)
```
## Tags

* [Mathematics](/Collections/mathematics.md#mathematics) > [Number theory](/Collections/mathematics.md#number-theory) > [Basic](/Collections/mathematics.md#basic)
* [Bitwise operation](/Collections/bitwise-operation.md#bitwise-operation) > [Subset enumeration](/Collections/bitwise-operation.md#subset-enumeration)
