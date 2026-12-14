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
