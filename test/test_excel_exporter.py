import tempfile
import unittest
from pathlib import Path
from openpyxl import load_workbook
from src.excel_exporter import export_to_excel

class TestExcelExporter(unittest.TestCase):
    def test_export_contacts_and_headers(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"output"/"contacts.xlsx"
            self.assertTrue(export_to_excel(["ali@gmail.com","info@example.com"],["09123456789","021-12345678"],p))
            self.assertTrue(p.exists())
            wb=load_workbook(p)
            try:
                self.assertEqual(list(wb.active.values),[("Type","Value"),("Email","ali@gmail.com"),("Email","info@example.com"),("Phone","09123456789"),("Phone","021-12345678")])
            finally: wb.close()
    def test_empty_export_still_creates_valid_workbook(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"empty.xlsx"; self.assertTrue(export_to_excel([],[],p))
            wb=load_workbook(p)
            try: self.assertEqual(list(wb.active.values),[("Type","Value")])
            finally: wb.close()

if __name__ == "__main__": unittest.main()
