# https://leetcode.com/problems/maximum-number-of-items-from-sale-i/


class Solution:
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
        F = max(f for f, _ in items)
        cnt = [0] * (F + 1)
        for f, _ in items:
            cnt[f] += 1
        for i in range(1, F + 1):
            for j in range(2 * i, F + 1, i):
                cnt[i] += cnt[j]

        dp = [0] * (budget + 1)
        for f, p in items:
            for i in range(budget, p - 1, -1):
                dp[i] = max(dp[i - p] + cnt[f], dp[i])
            for i in range(p, budget + 1):
                dp[i] = max(dp[i - p] + 1, dp[i])
        return max(dp)
