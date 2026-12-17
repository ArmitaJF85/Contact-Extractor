"""Export extracted contacts to an Excel workbook."""
from pathlib import Path
from openpyxl import Workbook

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT_PATH = PROJECT_ROOT / "output" / "contacts.xlsx"

def export_to_excel(emails, phones, output_path=DEFAULT_OUTPUT_PATH):
    """Save contacts to Excel; return True only after a successful save."""
    workbook = None
    try:
        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Contacts"
        sheet.append(["Type", "Value"])
        for email in emails:
            sheet.append(["Email", email])
        for phone in phones:
            sheet.append(["Phone", phone])
        workbook.save(output_file)
        return True
    except Exception as error:
        print(f"Error saving Excel file: {error}")
        return False
    finally:
        if workbook is not None:
            try:
                workbook.close()
            except Exception:
                pass
