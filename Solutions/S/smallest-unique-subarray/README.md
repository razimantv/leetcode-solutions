# Smallest unique subarray

[Problem link](https://leetcode.com/problems/smallest-unique-subarray/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/smallest-unique-subarray/


class Solution:
    def smallestUniqueSubarray(self, nums: list[int]) -> int:
        def work(k):
            P = 10**5 + 3
            M = 10**15 + 37
            S = pow(P, k - 1, M)
            seen = defaultdict(int)
            cur = 0
            for i, x in enumerate(nums):
                cur = (cur * P + x) % M
                if i >= k - 1:
                    seen[cur] += 1
                    cur = (cur + M - (S * nums[i - k + 1]) % M) % M
            return 1 in seen.values()

        start, end = 0, len(nums)
        while end - start > 1:
            mid = (start + end) // 2
            if work(mid):
                end = mid
            else:
                start = mid
        return end
```
## Tags

* [Binary search](/Collections/binary-search.md#binary-search)
* [String](/Collections/string.md#string) > [Search](/Collections/string.md#search) > [Hashing](/Collections/string.md#hashing)
* [Sliding window](/Collections/sliding-window.md#sliding-window) > [String hashing](/Collections/sliding-window.md#string-hashing)
