from extractor import extract_emails, extract_phones
from cleaner import remove_contacts


def main():
    text = """
    Contact us:
    Email: info@example.com
    Phone: 09123456789

    Founded in 2015.
    Meeting time: 8:00.
    """

    emails = extract_emails(text)
    phones = extract_phones(text)

    print("Emails:", emails)
    print("Phones:", phones)

    cleaned_text = remove_contacts(text)

    print("\nCleaned text:")
    print(cleaned_text)


if __name__ == "__main__":
    main()