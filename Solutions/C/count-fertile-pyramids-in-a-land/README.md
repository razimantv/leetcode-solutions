# Count fertile pyramids in a land

[Problem link](https://leetcode.com/problems/count-fertile-pyramids-in-a-land/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/count-fertile-pyramids-in-a-land/

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def cnt(g):
            n, ret = len(g[0]), 0
            for i, row in enumerate(g):
                if not i:
                    continue
                for j in range(1, n - 1):
                    if row[j]:
                        row[j] = min(g[i - 1][j - 1:j + 2]) + 1
                        ret += row[j] - 1
            return ret

        return cnt([row[::-1] for row in grid[::-1]]) + cnt(grid)
```
## Tags

* [Dynamic programming](/Collections/dynamic-programming.md#dynamic-programming) > [Array reuse](/Collections/dynamic-programming.md#array-reuse)
* [Dynamic programming](/Collections/dynamic-programming.md#dynamic-programming) > [Grid](/Collections/dynamic-programming.md#grid)
* [Matrix](/Collections/matrix.md#matrix)
