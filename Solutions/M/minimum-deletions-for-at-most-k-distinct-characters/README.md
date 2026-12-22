# Minimum deletions for at most k distinct characters

[Problem link](https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        return sum(sorted(list(Counter(s).values()), reverse=True)[k:])
```
## Tags

* [Hashmap](/Collections/hashmap.md#hashmap) > [Counter](/Collections/hashmap.md#counter)
