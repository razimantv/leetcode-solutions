# Minimum lights to illuminate a road

[Problem link](https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/


class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        psum = [0] * (n + 2)
        for i, x in enumerate(lights):
            if x:
                psum[max(0, i - x)] += 1
                psum[min(n, i + x + 1)] -= 1
        psum = list(accumulate(psum))
        ret = 0
        for i in range(n):
            if not psum[i]:
                ret += 1
                psum[i + 1] = psum[i + 2] = 1
        return ret
```
## Tags

* [Prefix](/Collections/prefix.md#prefix) > [Sum](/Collections/prefix.md#sum) > [For range updates](/Collections/prefix.md#for-range-updates)
* [Array scanning](/Collections/array-scanning.md#array-scanning)
* [Range updates using prefix sum](/Collections/range-updates-using-prefix-sum.md#range-updates-using-prefix-sum)
