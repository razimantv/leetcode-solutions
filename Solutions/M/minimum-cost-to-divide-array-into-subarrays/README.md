# Minimum cost to divide array into subarrays

[Problem link](https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/


class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        nsum = list(accumulate(nums))
        csum = list(accumulate(cost))

        dp = [k * csum[-1]]
        for i, x in enumerate(nsum):
            cur = inf
            for j in range(i + 1):
                cur = min(
                    cur,
                    dp[j] + x * (csum[i] - (csum[j - 1] if j else 0))
                    + k * (csum[-1] - csum[i]),
                )
            dp.append(cur)

        return dp[-1]
```
## Tags

* [Prefix](/Collections/prefix.md#prefix) > [Sum](/Collections/prefix.md#sum)
* [Dynamic programming](/Collections/dynamic-programming.md#dynamic-programming) > [Complexity reduction with algebra](/Collections/dynamic-programming.md#complexity-reduction-with-algebra)
