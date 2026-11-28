# Maximum number of items from sale ii

[Problem link](https://leetcode.com/problems/maximum-number-of-items-from-sale-ii/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/maximum-number-of-items-from-sale-ii/


class Solution:
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
        F = max(f for f, _ in items)
        cnt = [0] * (F + 1)
        for f, _ in items:
            cnt[f] += 1
        for i in range(1, F + 1):
            for j in range(2 * i, F + 1, i):
                cnt[i] += cnt[j]

        items.sort(key=lambda x: x[1])
        m, ret = items[0][1], 0
        for f, p in items:
            if p >= 2 * m:
                break
            cur = min(cnt[f] - 1, budget // p)
            ret += 2 * cur
            budget -= p * cur
        ret += budget // m
        return ret
```
## Tags

* [Mathematics](/Collections/mathematics.md#mathematics) > [Number theory](/Collections/mathematics.md#number-theory) > [Prime sieving](/Collections/mathematics.md#prime-sieving)
* [Dynamic programming](/Collections/dynamic-programming.md#dynamic-programming) > [Number theory](/Collections/dynamic-programming.md#number-theory)
* [Greedy](/Collections/greedy.md#greedy)
