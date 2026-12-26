# https://leetcode.com/problems/toggle-light-bulbs/


class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        return sorted([k for k, v in Counter(bulbs).items() if v & 1])
