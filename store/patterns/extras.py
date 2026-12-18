"""Паттерн DECORATOR (структурный): дополнительные услуги к заказу.

Каждая услуга оборачивает цену заказа и добавляет свою стоимость,
не изменяя классы корзины и доставки.
"""
from abc import ABC, abstractmethod
from decimal import Decimal

from store.patterns.shipping import money


class PriceComponent(ABC):
    """Общий интерфейс для заказа и всех обёрток."""

    @abstractmethod
    def cost(self) -> Decimal:
        ...


class BaseOrder(PriceComponent):
    """Заказ без услуг: товары + налог + доставка."""

    def __init__(self, amount: Decimal) -> None:
        self.amount = amount

    def cost(self) -> Decimal:
        return self.amount


class ExtraDecorator(PriceComponent):
    """Базовый декоратор: хранит обёрнутый объект и добавляет свою цену."""

    code = ""
    label = ""

    def __init__(self, wrapped: PriceComponent, subtotal: Decimal) -> None:
        self.wrapped = wrapped
        self.subtotal = subtotal

    def price(self) -> Decimal:
        raise NotImplementedError

    def cost(self) -> Decimal:
        return money(self.wrapped.cost() + self.price())


class GiftWrap(ExtraDecorator):
    code = "gift"
    label = "Gift wrap"

    def price(self) -> Decimal:
        return Decimal("50.00")


class Insurance(ExtraDecorator):
    code = "insurance"
    label = "Insurance (2%)"

    def price(self) -> Decimal:
        return money(self.subtotal * Decimal("0.02"))


EXTRAS = {GiftWrap.code: GiftWrap, Insurance.code: Insurance}
