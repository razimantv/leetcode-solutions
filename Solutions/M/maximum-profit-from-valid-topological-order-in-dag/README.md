# Maximum profit from valid topological order in dag

[Problem link](https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/)

## Solutions


### Solution.py
```py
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
```
## Tags

* [Dynamic programming](/Collections/dynamic-programming.md#dynamic-programming) > [Topological sort](/Collections/dynamic-programming.md#topological-sort)
* [Graph theory](/Collections/graph-theory.md#graph-theory) > [Breadth first search](/Collections/graph-theory.md#breadth-first-search)
* [Graph theory](/Collections/graph-theory.md#graph-theory) > [Topological sort](/Collections/graph-theory.md#topological-sort) > [Dynamic Programming](/Collections/graph-theory.md#dynamic-programming)
* [Bitwise operation](/Collections/bitwise-operation.md#bitwise-operation) > [Subset enumeration](/Collections/bitwise-operation.md#subset-enumeration)
