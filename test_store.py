"""Unit tests for the retail store system."""

import tempfile
import unittest
from datetime import date


from exceptions import (
    DuplicateRecordError, InsufficientStockError, ProductNotFoundError,
    SupplierNotFoundError)
from storage import DataStore
from store import Store


class StoreTests(unittest.TestCase):
    """Test the main behaviours of the Store class."""

    def setUp(self):
        """Create a store backed by a temporary folder."""
        self.tmp = tempfile.TemporaryDirectory()
        self.store = Store(DataStore(self.tmp.name))
        self.store.add_supplier("s1", "Acme", "a@acme.com", "123")
        self.store.add_product("p1", "Pen", 2.0, 10, "s1", 3)

    def tearDown(self):
        """Remove the temporary folder."""
        self.tmp.cleanup()

    def test_sale_reduces_stock_and_records_total(self):
        """Selling updates stock and calculates the gross total."""
        sale = self.store.sell("P1", 4, date(2026, 12, 16))
        self.assertEqual(self.store.find_product("p1").quantity, 6)
        self.assertEqual(sale.total(), 8.0)

    def test_insufficient_stock(self):
        """Selling more than available raises an error."""
        with self.assertRaises(InsufficientStockError):
            self.store.sell("p1", 99)

    def test_unknown_product(self):
        """Unknown SKU raises ProductNotFoundError."""
        with self.assertRaises(ProductNotFoundError):
            self.store.find_product("zzz")

    def test_unknown_supplier_on_add_product(self):
        """A product needs an existing supplier."""
        with self.assertRaises(SupplierNotFoundError):
            self.store.add_product("p2", "Ink", 5, 1, "nope")

    def test_duplicate_sku(self):
        """Duplicate SKUs are rejected."""
        with self.assertRaises(DuplicateRecordError):
            self.store.add_product("p1", "Pen2", 1, 1, "s1")

    def test_low_stock_and_restock(self):
        """Low stock is flagged and cleared after restocking."""
        self.store.sell("p1", 8)
        self.assertEqual(len(self.store.low_stock_items()), 1)
        self.store.restock("p1", 20)
        self.assertEqual(self.store.low_stock_items(), [])

    def test_invalid_inputs(self):
        """Negative values and bad e-mails raise ValueError."""
        with self.assertRaises(ValueError):
            self.store.sell("p1", 0)
        with self.assertRaises(ValueError):
            self.store.add_supplier("s2", "Bad", "not-an-email", "1")

    def test_save_and_reload(self):
        """Data survives a save/load cycle through CSV files."""
        self.store.sell("p1", 2, date(2026, 12, 16))
        self.store.save()
        reloaded = Store(DataStore(self.tmp.name))
        self.assertEqual(reloaded.find_product("p1").quantity, 8)
        self.assertEqual(len(reloaded.sales), 1)

    def test_report_and_value(self):
        """The report lists the sale; value matches stock x price."""
        self.store.sell("p1", 5, date(2026, 12, 16))
        report = self.store.sales_report(date(2026, 12, 16))
        self.assertIn("Transactions: 1", report)
        self.assertEqual(self.store.inventory_value(), 10.0)


    def test_vat_and_date_filter(self):
        self.store.add_product("P2", "Chair", 119, 3, "S1")
        day = date(2026, 12, 15)
        sale = self.store.sell("P2", 1, day)
        self.store.sell("P1", 2, date(2026, 12, 16))
        self.assertEqual(sale.vat_amount(), 19)
        self.assertIn("Revenue (gross): EUR 119.00", self.store.sales_report(day))
        self.assertIn("Transactions: 2", self.store.sales_report())

    def test_failed_sale_keeps_stock(self):
        with self.assertRaises(InsufficientStockError):
            self.store.sell("P1", 11)
        self.assertEqual(self.store.find_product("P1").quantity, 10)
        self.assertEqual(self.store.sales, [])

    def test_search_and_reorder_level(self):
        self.store.sell("P1", 7)
        self.assertEqual(self.store.search_products("PEN"), self.store.low_stock_items())
        self.assertEqual(self.store.low_stock_items()[0].quantity, 3)


if __name__ == "__main__":
    unittest.main()


