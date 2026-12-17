"""Human-readable console report."""
def display_report(emails, phones):
    """Print contact counts and every extracted value."""
    print("\n========== Contact Report ==========")
    print(f"\nEmails found: {len(emails)}")
    for index, email in enumerate(emails, start=1):
        print(f"  {index}. {email}")
    print(f"\nPhone numbers found: {len(phones)}")
    for index, phone in enumerate(phones, start=1):
        print(f"  {index}. {phone}")
    print("\n====================================")
