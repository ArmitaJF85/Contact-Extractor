
import re
from extractor import EMAIL_PATTERN, PHONE_PATTERN


def remove_contacts(text):
    """
    Remove valid email addresses and phone numbers
    while keeping the rest of the text unchanged.
    """

    combined_pattern = (
        rf'(?:{EMAIL_PATTERN})|(?:{PHONE_PATTERN})'
    )

    cleaned_text = re.sub(combined_pattern, '', text)

    return cleaned_text
