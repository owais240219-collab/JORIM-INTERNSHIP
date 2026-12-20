from abc import ABC, abstractmethod
from decimal import Decimal


# ---------- 1. Strategy: swap the rule, keep the code ----------
class DiscountStrategy(ABC):
    @abstractmethod
    def apply(self, amount: Decimal) -> Decimal: ...


class NoDiscount(DiscountStrategy):
    def apply(self, amount):
        return amount


class PercentDiscount(DiscountStrategy):
    def __init__(self, percent):
        self.percent = Decimal(percent)

    def apply(self, amount):
        return amount * (Decimal("100") - self.percent) / Decimal("100")


# ---------- 2. Factory: create the right object from a name ----------
def make_strategy(name):
    strategies = {
        "none": lambda: NoDiscount(),
        "festival": lambda: PercentDiscount(10),
        "student": lambda: PercentDiscount(5),
    }
    return strategies[name]()


# ---------- 3. Observer: tell interested parties when something happens ----------
class StockItem:
    def __init__(self, name, quantity, reorder_level):
        self.name = name
        self.quantity = quantity
        self.reorder_level = reorder_level
        self._observers = []

    def subscribe(self, observer):
        self._observers.append(observer)

    def remove_stock(self, amount):
        self.quantity -= amount
        if self.quantity <= self.reorder_level:
            for observer in self._observers:
                observer(self)          # notify everyone


def email_alert(item):
    print(f"EMAIL: {item.name} is low ({item.quantity} left)")


def log_alert(item):
    print(f"LOG: reorder {item.name}")


if __name__ == "__main__":
    bill = Decimal("1000")
    for name in ["none", "festival", "student"]:
        print(name, make_strategy(name).apply(bill))

    pen = StockItem("Pen", 12, 10)
    pen.subscribe(email_alert)
    pen.subscribe(log_alert)
    pen.remove_stock(1)    # 11 left: no alert
    pen.remove_stock(2)    # 9 left: both alerts fire