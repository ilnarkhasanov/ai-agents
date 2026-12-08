from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from openpyxl import load_workbook
from pydantic import ValidationError

from excel_report import save_budget
from models import BudgetReport


class ExcelReportTests(unittest.TestCase):
    def test_round_trip_preserves_amounts_blanks_and_text(self):
        report = BudgetReport(
            period="Январь 2027",
            items=[
                {"category": "Еда", "name": "Продукты", "amount": "1234.56"},
                {"category": "Поездка", "name": "=1+1", "amount": None},
                {"category": "Книга", "name": "Подарочные экземпляры", "amount": 0},
            ],
        )
        with TemporaryDirectory() as directory:
            path = save_budget(report, Path(directory) / "budget.xlsx")
            workbook = load_workbook(path)
            sheet = workbook["Бюджет"]
            self.assertEqual(sheet["C5"].value, 1234.56)
            self.assertIsNone(sheet["C6"].value)
            self.assertEqual(sheet["C7"].value, 0)
            self.assertEqual(sheet["B6"].data_type, "s")
            self.assertEqual(sheet["B6"].value, "=1+1")
            self.assertEqual(sheet["C8"].value, "=SUM(C5:C7)")
            self.assertEqual(sheet["C9"].value, "=COUNTBLANK(C5:C7)")
            workbook.close()

    def test_rejects_negative_amount(self):
        with self.assertRaises(ValidationError):
            BudgetReport(
                period="Январь",
                items=[
                    {"category": "Еда", "name": "Продукты", "amount": -1},
                ],
            )

    def test_rejects_empty_report(self):
        with self.assertRaises(ValidationError):
            BudgetReport(period="Январь", items=[])


if __name__ == "__main__":
    unittest.main()
