import re
from src.extractor import EMAIL_PATTERN, PHONE_PATTERN


def remove_contacts(text):
    combined_pattern = f"({EMAIL_PATTERN})|({PHONE_PATTERN})"
    cleaned_text = re.sub(combined_pattern, "", text)
    return cleaned_text
