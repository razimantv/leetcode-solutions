# Traffic signal color

[Problem link](https://leetcode.com/problems/traffic-signal-color/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/traffic-signal-color/


class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif 30 < timer <= 90:
            return "Red"
        else:
            return "Invalid"
```
## Tags

* [Simple implementation](/Collections/simple-implementation.md#simple-implementation)
