from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from src.database import initialize_database
from src.services import TransactionService


class TransactionServiceTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test.db"
        initialize_database(self.db_path)
        self.service = TransactionService(self.db_path)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_monthly_summary_calculates_balance_and_categories(self) -> None:
        self.service.add_transaction("receita", "Salario", "Renda", 3000, "2026-04-01")
        self.service.add_transaction("despesa", "Mercado", "Alimentacao", 450, "2026-04-02")
        self.service.add_transaction("despesa", "Aluguel", "Moradia", 1200, "2026-04-03")

        summary = self.service.monthly_summary("2026-04")

        self.assertEqual(summary["income"], 3000.0)
        self.assertEqual(summary["expenses"], 1650.0)
        self.assertEqual(summary["balance"], 1350.0)
        self.assertEqual(summary["top_categories"][0][0], "Moradia")

    def test_detect_unusual_expenses_flags_large_spike(self) -> None:
        self.service.add_transaction("despesa", "Mercado semana 1", "Alimentacao", 100, "2026-04-01")
        self.service.add_transaction("despesa", "Mercado semana 2", "Alimentacao", 110, "2026-04-08")
        self.service.add_transaction("despesa", "Mercado especial", "Alimentacao", 320, "2026-04-15")

        unusual = self.service.detect_unusual_expenses()

        self.assertEqual(len(unusual), 1)
        self.assertEqual(unusual[0]["transaction"].description, "Mercado especial")


if __name__ == "__main__":
    unittest.main()
