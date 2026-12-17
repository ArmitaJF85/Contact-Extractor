"""Application entry point for Contact Extractor."""
from src.cleaner import remove_contacts
from src.excel_exporter import export_to_excel
from src.extractor import extract_emails, extract_phones
from src.file_handler import read_file, write_file
from src.report import display_report

def main():
    """Read a TXT file, report contacts, export them, then clean the source."""
    try:
        file_path = input("Enter the path of your TXT file: ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nInput cancelled.")
        return
    if not file_path:
        print("Error: Please enter a file path.")
        return
    text = read_file(file_path)
    if text is None:
        return
    try:
        emails = extract_emails(text)
        phones = extract_phones(text)
        display_report(emails, phones)
        # Never modify the source file unless the Excel export succeeds.
        if not export_to_excel(emails, phones):
            print("The original text file was not changed.")
            return
        if write_file(file_path, remove_contacts(text)):
            print("Original file cleaned successfully!")
        else:
            print("Excel was saved, but the original file could not be cleaned.")
    except Exception as error:
        print(f"Unexpected application error: {error}")

if __name__ == "__main__":
    main()
