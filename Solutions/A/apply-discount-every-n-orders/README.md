# Apply discount every n orders

[Problem link](https://leetcode.com/problems/apply-discount-every-n-orders/)

## Solutions


### Solution.py
```py
# https://leetcode.com/problems/apply-discount-every-n-orders/


class Cashier:
    def __init__(
        self, n: int, discount: int, products: list[int], prices: list[int]
    ):
        self.n = n
        self.k = 0
        self.discount = discount
        self.prices = {k: v for k, v in zip(products, prices)}

    def getBill(self, product: list[int], amount: list[int]) -> float:
        ret = sum(self.prices[p] * a for p, a in zip(product, amount))
        self.k = (self.k + 1) % self.n
        if not self.k:
            ret *= 1 - self.discount / 100
        return ret
```
## Tags

* [Design data structure](/Collections/design-data-structure.md#design-data-structure)
