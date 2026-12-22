# https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        return sum(sorted(list(Counter(s).values()), reverse=True)[k:])
