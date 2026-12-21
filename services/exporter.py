"""Сводка по завершенным заказам."""
from decimal import Decimal, ROUND_HALF_UP

from services.calculator import CENT, calculate_order_total


def generate_revenue_report(orders: list) -> dict:
    revenue = Decimal(0)
    count = 0
    for order in orders:
        if order.get("status") != "completed" or not order.get("items"):
            continue
        try:
            amount = calculate_order_total(order)
        except ValueError:
            continue
        revenue += Decimal(str(amount))
        count += 1

    average = revenue / count if count else Decimal(0)
    return {
        "orders_processed": count,
        "total_revenue": float(revenue),
        "average_check": float(average.quantize(CENT, rounding=ROUND_HALF_UP)),
    }
