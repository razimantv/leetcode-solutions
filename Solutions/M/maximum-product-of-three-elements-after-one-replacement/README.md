# Maximum product of three elements after one replacement

[Problem link](https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/


class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        a, b = sorted(map(abs, nums))[-2:]
        return a * b * 100000
```
## Tags

* [Greedy](/Collections/greedy.md#greedy)
