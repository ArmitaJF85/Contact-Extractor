def display_report(emails, phones):
    print("\n========== Contact Extractor ==========")

    print(f"\nTotal Emails Found: {len(emails)}")
    for email in emails:
        print(email)

    print(f"\nTotal Phone Numbers Found: {len(phones)}")
    for phone in phones:
        print(phone)

    print("\n=======================================")