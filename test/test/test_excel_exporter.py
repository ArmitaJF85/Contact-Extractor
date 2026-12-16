import unittest
import os
from openpyxl import load_workbook
from src.excel_exporter import export_to_excel


class TestExcelExporter(unittest.TestCase):

    def test_export_to_excel(self):
        emails = ["ali@gmail.com", "info@example.com"]
        phones = ["09123456789", "021-12345678"]

        result = export_to_excel(emails, phones)

        self.assertTrue(result)
        self.assertTrue(os.path.exists("output/contacts.xlsx"))

        workbook = load_workbook("output/contacts.xlsx")
        sheet = workbook.active

        self.assertEqual(sheet["A1"].value, "Type")
        self.assertEqual(sheet["B1"].value, "Value")
        self.assertEqual(sheet["A2"].value, "Email")
        self.assertEqual(sheet["B2"].value, "ali@gmail.com")

        workbook.close()


if __name__ == "main":
    unittest.main()