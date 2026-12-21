"""Стоимость одного заказа в рублях."""
from decimal import Decimal, ROUND_HALF_UP

VAT_RATE = Decimal("0.20")
CENT = Decimal("0.01")


def calculate_order_total(order: dict) -> float:
    subtotal = Decimal(0)
    for item in order.get("items", []):
        price = Decimal(str(item["price"]))
        if not price.is_finite() or price < 0:
            raise ValueError("Цена должна быть конечной и неотрицательной")
        subtotal += price * item["qty"]

    discount = subtotal * Decimal("0.10") if subtotal > 5000 else Decimal(0)
    if order.get("promo") == "PROMO2026" and subtotal >= 10000:
        discount += subtotal * Decimal("0.15")
    taxable = subtotal - discount
    total = taxable * (1 + VAT_RATE)
    return float(total.quantize(CENT, rounding=ROUND_HALF_UP))
