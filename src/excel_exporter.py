import os
from openpyxl import Workbook


def export_to_excel(emails, phones):
    try:
        os.makedirs("output", exist_ok=True)

        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Contacts"

        sheet.append(["Type", "Value"])

        for email in emails:
            sheet.append(["Email", email])

        for phone in phones:
            sheet.append(["Phone", phone])

        workbook.save("output/contacts.xlsx")

        print("Contacts saved successfully!")
        return True

    except Exception as error:
        print(f"Error saving Excel file: {error}")
        return False