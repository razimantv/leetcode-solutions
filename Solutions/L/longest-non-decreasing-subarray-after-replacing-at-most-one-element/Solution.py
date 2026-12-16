# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/

class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        left, right = [1] * n, [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        ret = min(n, max(left) + 1)
        for i in range(n - 1, 1, -1):
            if i + 1 < n and nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1
            if nums[i] >= nums[i - 2]:
                ret = max(ret, left[i - 2] + right[i] + 1)
        return ret
