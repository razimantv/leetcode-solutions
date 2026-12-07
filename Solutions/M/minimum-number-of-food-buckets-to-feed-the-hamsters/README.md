# Minimum number of food buckets to feed the hamsters

[Problem link](https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/


class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        add = set()
        for i, c in enumerate(hamsters):
            if c == "H":
                if i - 1 in add:
                    continue
                elif i + 1 < n and hamsters[i + 1] == ".":
                    add.add(i + 1)
                elif i and hamsters[i - 1] == ".":
                    add.add(i - 1)
                else:
                    return -1
        return len(add)
```
## Tags

* [Greedy](/Collections/greedy.md#greedy)
* [Array scanning](/Collections/array-scanning.md#array-scanning)
