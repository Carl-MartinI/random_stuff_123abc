#!/usr/bin/env python3
from typing import SupportsFloat


class CostItem:
    def __init__(self, price: float, n_share: float) -> None:
        self.price: float = price
        self.n_share: float = n_share

    def __float__(self) -> float:
        return self.price / self.n_share

    def __add__(self, other: SupportsFloat) -> float:
        return float(self) + float(other)

    def __radd__(self, other: SupportsFloat) -> float:
        return self + other


my_costs = {
        "amoras": CostItem(169, 1),
        "smoerdeg": CostItem(104, 1),
        "moserande": CostItem(608, 8),
        "hjort": CostItem(304, 1),
        "roett_vin": CostItem(1220, 6),
        "citron_sorbet": CostItem(89, 1),
}

print(sum(my_costs.values()))
