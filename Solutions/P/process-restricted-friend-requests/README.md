# Process restricted friend requests

[Problem link](https://leetcode.com/problems/process-restricted-friend-requests/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/process-restricted-friend-requests/


class Solution:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        par = list(range(n))

        def parent(u):
            if par[u] == u:
                return u
            par[u] = parent(par[u])
            return par[u]

        ret = []
        for u, v in requests:
            u, v = parent(u), parent(v)
            if u == v:
                ret.append(True)
                continue
            elif u > v:
                u, v = v, u

            for uu, vv in restrictions:
                uu, vv = parent(uu), parent(vv)
                if (u, v) in [(uu, vv), (vv, uu)]:
                    ret.append(False)
                    break
            else:
                ret.append(True)
                par[u] = v
        return ret
```
## Tags

* [Disjoint set union](/Collections/disjoint-set-union.md#disjoint-set-union)
