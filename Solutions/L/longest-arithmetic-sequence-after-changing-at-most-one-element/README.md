# Longest arithmetic sequence after changing at most one element

[Problem link](https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/


class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        left, right = [1] + [2] * (n - 1), [2] * (n - 1) + [1]
        for i in range(2, n):
            if nums[i] + nums[i - 2] == 2 * nums[i - 1]:
                left[i] = left[i - 1] + 1

        ret = min(n, max(left) + 1)
        for i in range(n - 1, 1, -1):
            if i + 2 < n and nums[i] + nums[i + 2] == 2 * nums[i + 1]:
                right[i] = right[i + 1] + 1
            if right[i] >= 2:
                d = nums[i + 1] - nums[i]
                if nums[i] - 2 * d == nums[i - 2]:
                    ret = max(ret, right[i] + 2)
                    if i >= 3 and nums[i - 2] - nums[i - 3] == d:
                        ret = max(ret, right[i] + left[i - 2] + 1)
            if left[i - 2] >= 2:
                d = nums[i - 2] - nums[i - 3]
                if nums[i - 2] + 2 * d == nums[i]:
                    ret = max(ret, left[i - 2] + 2)
        return ret
```
## Tags

* [Dynamic programming](/Collections/dynamic-programming.md#dynamic-programming)
* [Array scanning](/Collections/array-scanning.md#array-scanning) > [From both ends of array](/Collections/array-scanning.md#from-both-ends-of-array) > [Element exclusion](/Collections/array-scanning.md#element-exclusion)
