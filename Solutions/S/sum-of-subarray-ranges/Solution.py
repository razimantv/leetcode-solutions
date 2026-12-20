# https://leetcode.com/problems/sum-of-subarray-ranges/

class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n, ret = len(nums), 0
        for i, x in enumerate(nums):
            a, b = x, x
            for j in range(i, n):
                a, b = min(a, nums[j]), max(b, nums[j])
                ret += b - a
        return ret
