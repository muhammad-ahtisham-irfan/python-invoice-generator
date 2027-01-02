"""Unit tests for invoice_generator.py.

Run with:  python3 -m unittest test_invoice_generator -v
Standard library only.
"""
import tempfile
import unittest
from pathlib import Path

from invoice_generator import load_items, money, render_html, render_text, totals


def write_csv(text):
    f = tempfile.NamedTemporaryFile(
        "w", suffix=".csv", delete=False, encoding="utf-8")
    f.write(text)
    f.close()
    return f.name


class LoadItemsTests(unittest.TestCase):
    def test_loads_items_and_line_totals(self):
        path = write_csv(
            "item,quantity,unit_price\n"
            "Landing page (sample),1,15000\n"
            "Support hours (sample),10,800\n")
        items = load_items(path)
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0]["line_total"], 15000.0)
        self.assertEqual(items[1]["line_total"], 8000.0)

    def test_blank_item_rows_are_skipped(self):
        path = write_csv(
            "item,quantity,unit_price\n"
            ",2,100\n"
            "Real item,1,50\n")
        items = load_items(path)
        self.assertEqual([i["item"] for i in items], ["Real item"])

    def test_missing_columns_raise(self):
        path = write_csv("name,qty\nThing,1\n")
        with self.assertRaises(ValueError):
            load_items(path)

    def test_zero_quantity_raises(self):
        path = write_csv("item,quantity,unit_price\nThing,0,100\n")
        with self.assertRaises(ValueError):
            load_items(path)

    def test_negative_price_raises(self):
        path = write_csv("item,quantity,unit_price\nThing,1,-5\n")
        with self.assertRaises(ValueError):
            load_items(path)

    def test_empty_csv_raises(self):
        path = write_csv("item,quantity,unit_price\n")
        with self.assertRaises(ValueError):
            load_items(path)


class TotalsTests(unittest.TestCase):
    def test_totals_without_tax(self):
        items = [{"line_total": 15000.0}, {"line_total": 8000.0}]
        self.assertEqual(totals(items, 0), (23000.0, 0.0, 23000.0))

    def test_totals_with_tax(self):
        items = [{"line_total": 10000.0}]
        self.assertEqual(totals(items, 5), (10000.0, 500.0, 10500.0))

    def test_money_format(self):
        self.assertEqual(money(1234567.5), "Rs 1,234,567.50")


class RenderTests(unittest.TestCase):
    def setUp(self):
        self.items = [{"item": "Design <sample>", "quantity": 2.0,
                       "unit_price": 1000.0, "line_total": 2000.0}]

    def test_text_invoice_has_totals_and_client(self):
        out = render_text(self.items, 2000.0, 100.0, 2100.0, 5,
                          "Sample Client", "INV-009")
        self.assertIn("INV-009", out)
        self.assertIn("Sample Client", out)
        self.assertIn("GRAND TOTAL", out)
        self.assertIn("2,100.00", out)

    def test_html_invoice_escapes_item_names(self):
        out = render_html(self.items, 2000.0, 100.0, 2100.0, 5,
                          "Sample Client", "INV-009")
        self.assertIn("Design &lt;sample&gt;", out)
        self.assertNotIn("Design <sample>", out)
        self.assertIn("Rs 2,100.00", out)


if __name__ == "__main__":
    unittest.main()
