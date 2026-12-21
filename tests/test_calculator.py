import unittest

from services.calculator import calculate_order_total as total
from services.exporter import generate_revenue_report as report


def order(price, qty=1, status="completed", promo=None):
    return {"items": [{"price": price, "qty": qty}], "status": status, "promo": promo}


class OrderTests(unittest.TestCase):
    def test_empty_order(self):
        empty = {"items": [], "status": "completed"}
        self.assertEqual(total(empty), 0)
        self.assertEqual(report([empty])["orders_processed"], 0)

    def test_empty_list(self):
        self.assertEqual(report([]), dict(orders_processed=0, total_revenue=0, average_check=0))

    def test_status(self):
        for status in ("canceled", "pending", None):
            self.assertEqual(report([order(200, status=status)]), report([]))

    def test_limit(self):
        self.assertEqual(total(order(5000)), 6000)
        self.assertEqual(total(order(5000.01)), 5400.01)

    def test_discount_then_vat(self):
        self.assertEqual(total(order(3000, 2)), (6000 - 600) * 1.2)

    def test_negative(self):
        with self.assertRaises(ValueError):
            total(order(-1))

    def test_mixed(self):
        bad = order(900)
        bad["items"].append({"price": -1, "qty": 1})
        orders = [bad, order(300), order(0), order(700, status="canceled")]
        self.assertEqual(report(orders), dict(orders_processed=2, total_revenue=360, average_check=180))

    def test_rounding(self):
        self.assertEqual(total(order(1.23)), 1.48)

    def test_promo(self):
        self.assertEqual(total(order(10000, promo="PROMO2026")), 9000)
        self.assertEqual(total(order(9999, promo="PROMO2026")), 10798.92)
        self.assertEqual(total(order(10000, promo="BAD")), 10800)
