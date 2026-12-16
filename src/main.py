
from src.file_handler import read_file
from src.extractor import extract_emails, extract_phones
from src.cleaner import remove_contacts
from src.report import display_report
from src.excel_exporter import export_to_excel


def main():
    file_path = input("Enter the path of your TXT file: ")

    text = read_file(file_path)

    if text is None:
        return

    emails = extract_emails(text)
    phones = extract_phones(text)

    display_report(emails, phones)

    success = export_to_excel(emails, phones)

    if success:
        cleaned_text = remove_contacts(text)

        try:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(cleaned_text)

            print("Original file cleaned successfully!")

        except OSError as error:
            print(f"Error cleaning file: {error}")


if __name__ == "__main__":
    main()
