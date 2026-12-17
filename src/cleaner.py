"""Remove extracted contact details while preserving all other text."""
import re
from src.extractor import EMAIL_PATTERN, PHONE_PATTERN

def remove_contacts(text):
    """Remove only email addresses and supported phone-number matches."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    combined_pattern = rf"(?:{EMAIL_PATTERN})|(?:{PHONE_PATTERN})"
    return re.sub(combined_pattern, "", text)
