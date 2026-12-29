# https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/

import queue


class Solution:
    def maxProfit(
        self, n: int, edges: list[list[int]], score: list[int]
    ) -> int:
        if not edges:
            return sum((i + 1) * x for i, x in enumerate(sorted(score)))

        adj = [0] * n
        for u, v in edges:
            adj[v] |= 1 << u

        dp, level = [-1] * (1 << n), [0] * (1 << n)
        todo = queue.Queue()
        u0 = (1 << n) - 1
        todo.put(u0)
        dp[u0] = 0
        level[u0] = 0

        while not todo.empty():
            u = todo.get()
            for i in range(n):
                if (u & (1 << i)) and not (u & adj[i]):
                    v = u ^ (1 << i)
                    level[v] = level[u] + 1
                    if dp[v] == -1:
                        todo.put(v)
                    dp[v] = max(dp[v], dp[u] + level[v] * score[i])
        return dp[0]
